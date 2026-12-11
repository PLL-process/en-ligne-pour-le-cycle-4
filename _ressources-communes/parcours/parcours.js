/* parcours.js — le parcours de révision personnalisé (audit Copilot du 11/12/2026, EPIC-04 : diagnostic,
 * recommandations, révisions ciblées). Écrit à la main ; la page `parcours-revision.html` est engendrée par
 * `_outils/catalogue/pages.py`, la banque de questions par `_outils/catalogue/banque_parcours.mjs`.
 *
 * Ce que fait la page, sans compte et sans rien envoyer (le site est public, choix du 08/11/2026) :
 *   ① l'élève choisit son niveau ;
 *   ② « où tu en es » : pour chaque compétence, ses réponses aux QCM du site faits SUR CET APPAREIL (chaque page de QCM
 *      garde ses réponses dans le navigateur, sous sa clé `KEY`) et à ses révisions précédentes, au premier essai ; et
 *      ce qu'il en dit lui-même, sur l'échelle du bulletin (quatre niveaux de maîtrise) ;
 *   ③ « ce que tu devrais revoir » : les compétences les plus fragiles d'abord, avec la synthèse, le QCM et la
 *      séquence à rouvrir ;
 *   ④ une révision ciblée de 7 questions au plus, tirées des QCM du site, avec leur correction complète. Le choix est
 *      fixe, sans hasard (décision du 23/10/2026) : d'abord les questions ratées, puis celles jamais faites ; un tour
 *      par compétence (règle n°371).
 * Tout reste dans ce navigateur (clé « parcours-revision:v1 ») ; « Effacer mon parcours » l'efface.
 * Données : window.CATALOGUE_CYCLE4 (catalogue de l'index) et window.PARCOURS_BANQUE[niveau] (chargée à la demande,
 * par un <script src> : la page marche en file:// et hors ligne, règle n°384).
 */
(function () {
  "use strict";
  var CLE = "parcours-revision:v1";
  var MAX = 7;                 // « 7 questions au plus », annoncé (préférence de Pascal pour les révisions)
  var SEUIL_PREUVE = 4;        // en dessous de 4 réponses, les QCM ne suffisent pas à juger une compétence
  var ECHELLE = ["", "à reprendre", "fragile", "bien", "très bien"];
  var ECHELLE_BULLETIN = ["", "maîtrise insuffisante", "maîtrise fragile", "maîtrise satisfaisante", "très bonne maîtrise"];
  var LETTRES = ["A", "B", "C", "D", "E", "F"];
  var racine = (document.body.getAttribute("data-racine") || "./");

  /* ───────── état, gardé dans ce navigateur ───────── */
  function lireEtat() {
    var e = null;
    try { e = JSON.parse(localStorage.getItem(CLE) || "null"); } catch (x) { e = null; }
    if (!e || typeof e !== "object") e = {};
    e.auto = e.auto || {}; e.revisions = e.revisions || {};
    return e;
  }
  var etat = lireEtat();
  function sauver() { try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch (x) { /* navigation privée : la page marche quand même */ } }

  /* ───────── petits outils ───────── */
  function $(s, d) { return (d || document).querySelector(s); }
  function $$(s, d) { return [].slice.call((d || document).querySelectorAll(s)); }
  function el(tag, cls, html) { var n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n; }
  function esc(s) { return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  /* Le texte des QCM porte quelques balises de mise en forme (b, em, code, br, sup…) : on les garde, tout le reste
     s'affiche tel quel (« temps <1 ms » ne devient pas une balise). */
  function riche(s) {
    return esc(s).replace(/&lt;(\/?)(b|strong|em|i|code|br|sup|sub|wbr)\s*\/?&gt;/gi, "<$1$2>");
  }
  function competenceDe(code) { var m = /_(C\d+)\./.exec(code || ""); return m ? m[1] : ""; }
  function idQ(banque, q) { return banque.qcm[q.i].k + "#" + q.j; }
  function codesQ(banque, q) { return q.c ? [q.c] : (banque.qcm[q.i].c || []); }
  function compsQ(banque, q) {
    var out = [];
    codesQ(banque, q).forEach(function (c) { var k = competenceDe(c); if (k && out.indexOf(k) < 0) out.push(k); });
    return out;
  }

  /* ───────── ① le niveau ───────── */
  var niveau = "";
  var banques = window.PARCOURS_BANQUE = window.PARCOURS_BANQUE || {};
  function chargerBanque(n, suite) {
    if (banques[n]) { suite(); return; }
    var s = document.createElement("script");
    s.src = racine + "_ressources-communes/parcours/banque_" + n + ".js";
    s.onload = function () { suite(); };
    s.onerror = function () { $("#pr-statut").textContent = "La banque de questions de " + n + " n'a pas pu se charger."; };
    document.head.appendChild(s);
  }
  function choisirNiveau(n, defiler) {
    niveau = n;
    etat.niveau = n; sauver();
    $$(".pr-niveaux button").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-niveau") === n ? "true" : "false"); });
    $$(".pr-comp-liste").forEach(function (l) { l.hidden = l.getAttribute("data-niveau") !== n; });
    $$("#pr-point, #pr-conseils, #pr-revision").forEach(function (s) { s.hidden = false; });
    $("#pr-quiz").innerHTML = ""; $("#pr-commencer").hidden = false;
    $("#pr-statut").textContent = "Chargement des questions de " + n + "…";
    // l'auto-positionnement déjà donné revient dans les boutons
    var auto = etat.auto[n] || {};
    $$('.pr-comp-liste[data-niveau="' + n + '"] input[type=radio]').forEach(function (r) {
      r.checked = String(auto[r.getAttribute("data-comp")] || "") === r.value;
    });
    chargerBanque(n, function () {
      $("#pr-statut").textContent = "";
      calculer();
      if (defiler) { var h = $("#pr-point h2"); if (h) { h.setAttribute("tabindex", "-1"); h.focus(); } }
    });
  }

  /* ───────── ② le diagnostic ───────── */
  /* Les réponses que les pages de QCM ont gardées dans ce navigateur : au premier essai quand la page le note
     (`premiers`), sinon la réponse validée. Une question validée sans réponse (-1) compte comme ratée. */
  function reponsesQCM(banque) {
    var lus = {};
    banque.qcm.forEach(function (Q, i) {
      var st = null;
      try { st = JSON.parse(localStorage.getItem(Q.k) || "null"); } catch (x) { st = null; }
      if (!st || typeof st !== "object") return;
      lus[i] = st;
    });
    return lus;
  }
  function reponseDe(st, j) {
    if (!st) return null;
    if (Array.isArray(st.premiers) && st.premiers[j] != null) return st.premiers[j];
    if (Array.isArray(st.validees) && st.validees[j] && Array.isArray(st.reponses)) return st.reponses[j] == null ? -1 : st.reponses[j];
    return null;
  }
  var diag = null;
  function calculer() {
    var banque = banques[niveau]; if (!banque) return;
    var lus = reponsesQCM(banque), rev = etat.revisions[niveau] || {};
    var parComp = {}, parQ = {};
    function compte(comp) { return parComp[comp] || (parComp[comp] = { juste: 0, total: 0, qcm: 0, codes: {} }); }
    banque.q.forEach(function (q) {
      var id = idQ(banque, q), r = null, source = "";
      if (rev[id]) { r = rev[id].ok; source = "revision"; }
      else { var rep = reponseDe(lus[q.i], q.j); if (rep != null) { r = rep === q.r; source = "qcm"; } }
      parQ[id] = r;
      if (r == null) return;
      compsQ(banque, q).forEach(function (k) {
        var c = compte(k); c.total++; if (r) c.juste++; if (source === "qcm") c.qcm++;
        codesQ(banque, q).forEach(function (code) {
          if (competenceDe(code) !== k) return;
          var x = c.codes[code] || (c.codes[code] = { juste: 0, total: 0 }); x.total++; if (r) x.juste++;
        });
      });
    });
    var auto = etat.auto[niveau] || {};
    var comps = $$('.pr-comp-liste[data-niveau="' + niveau + '"] .pr-comp').map(function (f) { return f.getAttribute("data-comp"); });
    var liste = comps.map(function (k) {
      var c = parComp[k] || { juste: 0, total: 0, qcm: 0, codes: {} };
      var estimation = 0, source = "";
      if (c.total >= SEUIL_PREUVE) {
        var t = c.juste / c.total;
        estimation = t < 0.5 ? 1 : t < 0.7 ? 2 : t < 0.9 ? 3 : 4; source = "reponses";
      } else if (auto[k]) { estimation = +auto[k]; source = "auto"; }
      return { comp: k, juste: c.juste, total: c.total, codes: c.codes, auto: +auto[k] || 0, estimation: estimation, source: source };
    });
    diag = { liste: liste, parQ: parQ };
    // les preuves, sous chaque compétence
    liste.forEach(function (d) {
      var p = $('.pr-comp-liste[data-niveau="' + niveau + '"] .pr-comp[data-comp="' + d.comp + '"] .pr-preuve');
      if (!p) return;
      var txt;
      if (!d.total) txt = "Pas encore de réponse à une question de " + d.comp + " sur cet appareil.";
      else txt = "Tes réponses (QCM du site et révisions, au premier essai) : <b>" + d.juste + " juste" + (d.juste > 1 ? "s" : "") + " sur " + d.total + "</b>"
        + (d.total >= SEUIL_PREUVE ? " — " + ECHELLE[d.estimation] + "." : " — pas encore assez pour juger (il en faut " + SEUIL_PREUVE + ").");
      p.innerHTML = txt;
    });
    conseils();
  }

  /* ───────── ③ les recommandations ───────── */
  var CAT = window.CATALOGUE_CYCLE4 || { r: [], types: [], comp: {}, codes: {} };
  function ressources(code, comp, types) {
    var tid = types.map(function (t) { return CAT.types.indexOf(t); });
    var trouve = function (filtre) {
      return CAT.r.filter(function (r) { return r.n === niveau && tid.indexOf(r.y) >= 0 && (r.c || []).some(filtre); });
    };
    var a = code ? trouve(function (c) { return c === code; }) : [];
    return a.length ? a : trouve(function (c) { return c.indexOf(niveau + "_" + comp + ".") === 0; });
  }
  function lienRes(r, libelle) {
    return '<a href="' + esc(racine + r.u) + '">' + esc(r.e || "📄") + " " + esc(libelle) + "</a> <span class=\"pr-discret\">" + esc(r.t) + "</span>";
  }
  function aRevoir() {
    if (!diag) return [];
    return diag.liste.filter(function (d) { return d.estimation && d.estimation <= 2; })
      .sort(function (a, b) { return a.estimation - b.estimation || (a.total ? a.juste / a.total : 1) - (b.total ? b.juste / b.total : 1) || (a.comp < b.comp ? -1 : 1); });
  }
  function conseils() {
    var zone = $("#pr-conseils-liste"); zone.innerHTML = "";
    var revoir = aRevoir(), connus = diag.liste.filter(function (d) { return d.estimation; });
    if (!connus.length) {
      zone.appendChild(el("p", "pr-vide", "Dis d'abord où tu en es (②), ou fais un QCM (questionnaire à choix multiples) du site sur cet appareil : la page te dira quoi revoir. Tu peux aussi lancer une révision tout de suite (④) : elle passe sur toutes les compétences de " + niveau + "."));
      return;
    }
    if (!revoir.length) {
      zone.appendChild(el("p", "pr-vide", "👏 Aucune compétence « à reprendre » ou « fragile » d'après ce que tu as fait et dit. La révision (④) t'entraîne sur ce que tu n'as pas encore fait."));
    }
    revoir.slice(0, 3).forEach(function (d) {
      var carte = el("article", "pr-carte");
      var pourquoi = d.source === "reponses"
        ? "Tes réponses : " + d.juste + " juste" + (d.juste > 1 ? "s" : "") + " sur " + d.total + " → " + ECHELLE[d.estimation] + "."
        : "Tu as dit : " + ECHELLE_BULLETIN[d.estimation] + ".";
      // le repère le plus fragile de la compétence, quand les réponses le disent
      var pire = "", pireT = 2;
      Object.keys(d.codes).sort().forEach(function (c) { var x = d.codes[c]; if (x.total >= 2 && x.juste / x.total < pireT) { pireT = x.juste / x.total; pire = c; } });
      var html = '<h3><span class="pr-cc">' + esc(d.comp) + "</span> " + esc(CAT.comp[d.comp] || "") + "</h3>"
        + '<p class="pr-pourquoi">' + esc(pourquoi) + "</p>";
      if (pire) html += '<p class="pr-pire">Le repère le plus fragile : <b>' + esc(pire) + "</b> — " + esc(CAT.codes[pire] || "") + "</p>";
      var liens = [];
      var syn = ressources(pire, d.comp, ["Synthèse élève"])[0];
      var qcm = ressources(pire, d.comp, ["QCM"])[0];
      var seq = ressources(pire, d.comp, ["Séquence", "Séquence mutualisée"])[0];
      if (syn) liens.push("<li>" + lienRes(syn, "Relis la synthèse") + "</li>");
      if (qcm) liens.push("<li>" + lienRes(qcm, "Refais le QCM (mode « Mes erreurs » s'il t'en reste)") + "</li>");
      if (seq) liens.push("<li>" + lienRes(seq, "Rouvre la séquence") + "</li>");
      if (liens.length) html += '<ul class="pr-liens">' + liens.join("") + "</ul>";
      carte.innerHTML = html;
      zone.appendChild(carte);
    });
    var bien = diag.liste.filter(function (d) { return d.estimation >= 3; }).map(function (d) { return d.comp + " (" + ECHELLE[d.estimation] + ")"; });
    if (bien.length) zone.appendChild(el("p", "pr-bien", "✅ Ce qui va déjà : " + esc(bien.join(", ")) + "."));
  }

  /* ───────── ④ la révision ciblée ───────── */
  /* Fixe, sans hasard : les compétences à revoir (au plus 3, les plus fragiles d'abord ; à défaut toutes), puis, dans
     chacune et dans l'ordre de la banque, les questions ratées au premier essai, puis celles jamais faites — jamais une
     question déjà réussie. Un tour par compétence (n°371), jusqu'à 7. */
  function selection() {
    var banque = banques[niveau];
    var cibles = aRevoir().slice(0, 3).map(function (d) { return d.comp; });
    if (!cibles.length) cibles = diag.liste.map(function (d) { return d.comp; });
    var files = {};
    cibles.forEach(function (k) { files[k] = { ratees: [], neuves: [] }; });
    banque.q.forEach(function (q, n) {
      var k = compsQ(banque, q).filter(function (x) { return files[x]; })[0];
      if (!k) return;
      var r = diag.parQ[idQ(banque, q)];
      if (r === false) files[k].ratees.push(n); else if (r == null) files[k].neuves.push(n);
    });
    var suite = [], reste = true;
    cibles.forEach(function (k) { files[k].tout = files[k].ratees.concat(files[k].neuves); });
    while (reste && suite.length < MAX) {
      reste = false;
      for (var c = 0; c < cibles.length && suite.length < MAX; c++) {
        var f = files[cibles[c]].tout;
        if (f.length) { suite.push(f.shift()); reste = true; }
      }
    }
    return suite;
  }

  var tour = null;   // { liste: [indices], pos, choix, verifiee, resultats: [] }
  function commencer(liste) {
    if (!diag) return;
    var l = liste || selection();
    var zone = $("#pr-quiz"); zone.innerHTML = "";
    if (!l.length) {
      zone.appendChild(el("p", "pr-vide", "Tu as déjà réussi toutes les questions de ces compétences. Choisis « Très bien » ou « Bien » là où c'est vrai (②), ou rouvre une séquence pour aller plus loin."));
      return;
    }
    tour = { liste: l, pos: 0, resultats: [] };
    $("#pr-commencer").hidden = true;
    afficher();
  }
  function afficher() {
    var banque = banques[niveau], n = tour.liste[tour.pos], q = banque.q[n], Q = banque.qcm[q.i];
    tour.choix = null; tour.verifiee = false;
    var zone = $("#pr-quiz"); zone.innerHTML = "";
    var codes = codesQ(banque, q);
    var carte = el("div", "pr-question");
    var html = '<p class="pr-q-meta">Question <b>' + (tour.pos + 1) + " sur " + tour.liste.length + "</b> · "
      + esc(codes.join(", ")) + (q.n ? " · " + esc(q.n) : "") + "</p>"
      + '<h3 class="pr-q-texte" tabindex="-1" id="pr-q-texte">' + riche(q.q) + "</h3>";
    if (q.img) html += '<figure class="pr-q-img"><img src="' + esc(racine + q.img.src) + '" alt="' + esc(q.img.alt) + '" loading="lazy"></figure>';
    html += '<fieldset class="pr-options"><legend class="sr">Choisis une réponse</legend>';
    q.o.forEach(function (o, k) {
      html += '<label class="pr-option"><input type="radio" name="pr-o" value="' + k + '"><span class="pr-lettre">' + LETTRES[k] + "</span><span>" + riche(o) + "</span></label>";
    });
    html += "</fieldset>"
      + '<p class="pr-actions"><button type="button" class="pr-btn" id="pr-verifier" disabled>Vérifier</button></p>'
      + '<div class="pr-retour" id="pr-retour" role="status" aria-live="polite"></div>'
      + '<p class="pr-source">Tirée de : <a href="' + esc(racine + Q.u) + '">' + esc(Q.t) + "</a></p>";
    carte.innerHTML = html;
    zone.appendChild(carte);
    $$('input[name="pr-o"]', carte).forEach(function (r) {
      r.addEventListener("change", function () { tour.choix = +r.value; $("#pr-verifier").disabled = false; });
    });
    $("#pr-verifier").addEventListener("click", verifier);
    var h = $("#pr-q-texte"); if (h && tour.pos > 0) h.focus();
  }
  function verifier() {
    if (tour.verifiee || tour.choix == null) return;
    tour.verifiee = true;
    var banque = banques[niveau], q = banque.q[tour.liste[tour.pos]], ok = tour.choix === q.r;
    tour.resultats.push({ n: tour.liste[tour.pos], ok: ok });
    // le premier essai seulement est gardé (une question réussie ne revient plus ; ratée, elle revient en tête)
    var rev = etat.revisions[niveau] || (etat.revisions[niveau] = {});
    var id = idQ(banque, q);
    if (!rev[id] || !rev[id].ok) rev[id] = { ok: ok, rep: tour.choix };
    sauver();
    $$('input[name="pr-o"]').forEach(function (r) {
      r.disabled = true;
      var lab = r.closest(".pr-option"), k = +r.value;
      if (k === q.r) lab.classList.add("pr-juste");
      else if (k === tour.choix) lab.classList.add("pr-faux");
    });
    $("#pr-verifier").hidden = true;
    var d = Array.isArray(q.d) ? q.d : [];
    var c = '<p class="pr-verdict ' + (ok ? "ok" : "ko") + '">' + (ok ? "✅ Juste !" : "❌ Pas tout à fait.") + "</p>"
      + '<div class="pr-correction"><p><b>La bonne réponse : ' + LETTRES[q.r] + "</b> — " + riche(q.o[q.r]) + "</p>";
    if (!ok) c += '<p><b>Ta réponse (' + LETTRES[tour.choix] + ") :</b> " + (d[tour.choix] ? riche(d[tour.choix]) : "elle ne convient pas ici.") + "</p>";
    if (q.expl) c += "<p><b>Pourquoi :</b> " + riche(q.expl) + "</p>";
    if (q.ex) c += "<p><b>Un exemple :</b> " + riche(q.ex) + "</p>";
    if (q.err) c += "<p><b>L'erreur fréquente :</b> " + riche(q.err) + "</p>";
    if (q.nuance) c += "<p><b>Une nuance :</b> " + riche(q.nuance) + "</p>";
    // les autres propositions, une par une : la correction est complète, pas seulement la bonne réponse
    var autres = q.o.map(function (o, k) { return k !== q.r && k !== tour.choix && d[k] ? "<li><b>" + LETTRES[k] + "</b> — " + riche(d[k]) + "</li>" : ""; }).join("");
    if (autres) c += '<details class="pr-autres"><summary>Pourquoi pas les autres propositions</summary><ul>' + autres + "</ul></details>";
    if (q.ret) c += '<p class="pr-retenir"><b>📌 À retenir :</b> ' + riche(q.ret) + "</p>";
    c += "</div>";
    var dernier = tour.pos === tour.liste.length - 1;
    c += '<p class="pr-actions"><button type="button" class="pr-btn" id="pr-suivant">' + (dernier ? "Voir mon bilan" : "Question suivante") + "</button></p>";
    $("#pr-retour").innerHTML = c;
    $("#pr-suivant").addEventListener("click", function () {
      if (dernier) bilan(); else { tour.pos++; afficher(); }
    });
  }
  function bilan() {
    var banque = banques[niveau];
    var justes = tour.resultats.filter(function (r) { return r.ok; }).length;
    var parComp = {};
    tour.resultats.forEach(function (r) {
      compsQ(banque, banque.q[r.n]).forEach(function (k) { var x = parComp[k] || (parComp[k] = [0, 0]); x[1]++; if (r.ok) x[0]++; });
    });
    var zone = $("#pr-quiz"); zone.innerHTML = "";
    var b = el("div", "pr-bilan");
    var html = '<h3 tabindex="-1" id="pr-bilan-titre">Ton bilan : ' + justes + " juste" + (justes > 1 ? "s" : "") + " sur " + tour.resultats.length + "</h3><ul>"
      + Object.keys(parComp).sort().map(function (k) { return "<li><b>" + esc(k) + "</b> — " + parComp[k][0] + " sur " + parComp[k][1] + "</li>"; }).join("")
      + "</ul><p>Ce que tu viens de réussir ne reviendra plus ; ce que tu as raté revient en tête de la prochaine révision. « Où tu en es » (②) et « Ce que tu devrais revoir » (③) sont à jour.</p>"
      + '<p class="pr-actions">';
    var ratees = tour.resultats.filter(function (r) { return !r.ok; }).map(function (r) { return r.n; });
    if (ratees.length) html += '<button type="button" class="pr-btn" id="pr-erreurs">Refaire mes ' + ratees.length + " erreur" + (ratees.length > 1 ? "s" : "") + "</button> ";
    html += '<button type="button" class="pr-btn pr-btn2" id="pr-encore">Une nouvelle révision (7 questions au plus)</button></p>';
    b.innerHTML = html; zone.appendChild(b);
    calculer();
    if (ratees.length) $("#pr-erreurs").addEventListener("click", function () { commencer(ratees); });
    $("#pr-encore").addEventListener("click", function () { commencer(); });
    $("#pr-bilan-titre").focus();
  }

  /* ───────── branchements ───────── */
  $$(".pr-niveaux button").forEach(function (b) {
    b.addEventListener("click", function () { choisirNiveau(b.getAttribute("data-niveau"), true); });
  });
  document.addEventListener("change", function (ev) {
    var r = ev.target;
    if (!r.matches || !r.matches(".pr-comp input[type=radio]")) return;
    var a = etat.auto[niveau] || (etat.auto[niveau] = {});
    a[r.getAttribute("data-comp")] = +r.value; sauver(); calculer();
  });
  $("#pr-commencer").addEventListener("click", function () { commencer(); });
  $("#pr-effacer").addEventListener("click", function () {
    try { localStorage.removeItem(CLE); } catch (x) { /* rien à effacer */ }
    etat = lireEtat(); niveau = ""; diag = null; tour = null;
    $$(".pr-niveaux button").forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
    $$("#pr-point, #pr-conseils, #pr-revision").forEach(function (s) { s.hidden = true; });
    $$(".pr-comp input[type=radio]").forEach(function (r) { r.checked = false; });
    $("#pr-quiz").innerHTML = "";
    $("#pr-efface").textContent = "C'est effacé : ton niveau, ce que tu as dit et tes révisions. (Les QCM gardent leurs propres réponses, chacun sur sa page.)";
  });
  document.documentElement.classList.add("js");
  window.PARCOURS = { riche: riche };   // pour le banc (banc_parcours.py, N9)
  var demande = (/[?&]niveau=([345]e)\b/.exec(location.search) || [])[1];
  if (demande || etat.niveau) choisirNiveau(demande || etat.niveau, false);
})();
