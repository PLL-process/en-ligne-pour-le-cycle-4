/* Essai prédit v1 — prévoir, essayer, constater. Source unique : _outils/essai_predit/essai-predit.js (posé par poser.py).
   Né le 05/12/2026 de l'audit ChatGPT des animations (relu point par point) : « garder la prédiction de l'élève visible
   après l'essai ». Règles servies : n°374 (on prévoit avant d'essayer ; prévisions justes et essais se comptent à part),
   n°175 (rien ne se joue seul : l'élève lance chaque pas), n°176 (l'état final est l'image complète), n°177 (l'animation
   prépare la réponse écrite, elle ne la donne pas), n°119 et n°178 (une phrase dit toujours ce qui change), n°305 (aucun
   réseau), n°358 (on imprime ce qu'on vient de faire).

   LA PAGE FOURNIT                                         LE MOTEUR
   · <figure class="ep" id="…"> avec .ep-scene (le dessin,   · construit le panneau : réglage, prévision, ⏭ Un pas,
     dans son image complète), .ep-sansjs (ce qui se fait      ▶ Jouer l'essai, essai suivant, journal, compte ;
     sans script) et <input type="hidden" data-ep-memoire     · garde « Un pas » fermé tant que la prévision manque,
     id="ep-…"> (la sauvegarde de la page le ramasse ;
     un <textarea hidden> si elle ne ramasse que ceux-là) ;        puis la fige ;
   · EssaiPredit(figure, {depart, essais, appliquer,         · rejoue les états (chaque étape est un changement qui
     imprimer, pas}) ;                                         s'ajoute aux précédents) et appelle appliquer(etat) ;
   · chaque essai : titre, reglage, question, choix,        · écrit la phrase de chaque pas (aria-live) ;
     juste (rang, fonction ou null), etapes (liste ou        · garde la prévision visible après l'essai, à côté de
     fonction du choix), observe, constat, regarde ;          ce qui s'est passé ;
     ou jouer(ctx, fini) pour un essai en temps réel.        · mémorise les essais dans le champ caché ;
                                                             · un bouton fermé répond quand on le touche : il dit
                                                               pourquoi, et montre quoi faire (Pascal, 10/12/2026 :
                                                               « les boutons ne fonctionnent pas », sur un essai
                                                               terminé et repris d'une visite d'avant). */
(function () {
  "use strict";
  if (window.EssaiPredit) return;

  function el(nom, attrs, texte) {
    var e = document.createElement(nom);
    if (attrs) for (var k in attrs) if (attrs[k] !== undefined && attrs[k] !== null) e.setAttribute(k, attrs[k]);
    if (texte !== undefined) e.textContent = texte;
    return e;
  }
  function fusion(a, b) { var r = {}, k; for (k in a) r[k] = a[k]; if (b) for (k in b) r[k] = b[k]; return r; }
  function valeur(x, arg) { return typeof x === "function" ? x(arg) : x; }

  function EssaiPredit(racine, o) {
    if (typeof racine === "string") racine = document.getElementById(racine);
    if (!racine || racine.__ep) return null;
    racine.__ep = true;
    racine.classList.add("ep-actif");
    var memoire = racine.querySelector("[data-ep-memoire]");   // un champ caché : input (hidden ou texte) ou textarea, selon ce que la page sauvegarde
    var essais = o.essais, N = essais.length, PAS = o.pas || 1500;
    var etat = [], i = 0, k = -1, minuterie = null, enCours = false, touche = false, repris = false;
    essais.forEach(function () { etat.push({p: null, f: false}); });

    // ── le panneau ──
    var panneau = racine.querySelector(".ep-panneau") || racine.appendChild(el("div", {"class": "ep-panneau"}));
    panneau.innerHTML = "";
    var tete = panneau.appendChild(el("p", {"class": "ep-tete", tabindex: "-1"}));
    var num = tete.appendChild(el("span", {"class": "ep-num"}));
    var reglage = tete.appendChild(el("span", {"class": "ep-reglage"}));
    var prev = panneau.appendChild(el("div", {"class": "ep-prevision", role: "group"}));
    var qid = (racine.id || "ep") + "-q";
    var question = prev.appendChild(el("p", {"class": "ep-question", id: qid}));
    prev.setAttribute("aria-labelledby", qid);
    var choixBox = prev.appendChild(el("div", {"class": "ep-choix"}));
    var actions = panneau.appendChild(el("div", {"class": "ep-actions"}));
    var bPas = actions.appendChild(el("button", {type: "button", "class": "ep-btn ep-pas"}, "⏭ Un pas"));
    var bTout = actions.appendChild(el("button", {type: "button", "class": "ep-btn ep-tout"}, "▶ Jouer l'essai"));
    var bSuiv = actions.appendChild(el("button", {type: "button", "class": "ep-btn ep-suivant", hidden: ""}, "Essai suivant ›"));
    var bZero = actions.appendChild(el("button", {type: "button", "class": "ep-btn ep-zero"}, "↺ Tout recommencer"));
    var dit = panneau.appendChild(el("p", {"class": "ep-dit", role: "status", "aria-live": "polite"}));
    // un bouton fermé ne l'est jamais en silence : aria-disabled le garde touchable, et le toucher dit pourquoi
    function fermer(b, oui) { if (oui) b.setAttribute("aria-disabled", "true"); else b.removeAttribute("aria-disabled"); }
    function ferme(b) { return b.disabled || b.getAttribute("aria-disabled") === "true"; }
    var attireur = null;
    function attirer(cible) {
      [choixBox, bZero, bSuiv].forEach(function (c) { c.classList.remove("ep-attire"); });
      if (!cible || cible.hidden) return;
      void cible.offsetWidth; cible.classList.add("ep-attire");
      try { cible.scrollIntoView({block: "nearest"}); } catch (e) {}
      clearTimeout(attireur); attireur = setTimeout(function () { cible.classList.remove("ep-attire"); }, 1600);
    }
    function pourquoiFerme() {
      var e = essais[i], x = etat[i];
      if (enCours) return ["L'essai se joue : attends sa fin.", null];
      if (x.f && i < N - 1) return ["Cet essai est fait : ta prévision y reste, à côté de ce qui s'est passé. Continue avec « Essai suivant › ».", bSuiv];
      if (x.f) return ["Les essais sont faits : tes prévisions restent dans le journal. Pour tout rejouer, touche deux fois « ↺ Tout recommencer ».", bZero];
      if (e.question && x.p === null) return ["Choisis d'abord ta prévision, juste au-dessus : l'essai s'ouvre ensuite.", choixBox];
      if (k >= 0) return ["Ta prévision est figée depuis le premier pas : on la compare à ce qui se passe. Pour en changer, touche deux fois « ↺ Tout recommencer ».", bZero];
      return ["", null];
    }
    function expliquer() { var r = pourquoiFerme(); if (r[0]) dit.textContent = r[0]; attirer(r[1]); }
    var constat = panneau.appendChild(el("div", {"class": "ep-constat", hidden: ""}));
    var journal = panneau.appendChild(el("table", {"class": "ep-journal", hidden: ""}));
    journal.innerHTML = "<caption>Mes essais</caption><thead><tr><th scope=\"col\">Essai</th><th scope=\"col\">Ma prévision</th><th scope=\"col\">Ce qui s'est passé</th></tr></thead>";
    var corps = journal.appendChild(el("tbody"));
    var compte = panneau.appendChild(el("p", {"class": "ep-compte"}));
    var imprime = racine.appendChild(el("ol", {"class": "ep-imprime"}));

    // ── états ──
    function etapesDe(j) { var e = valeur(essais[j].etapes, etat[j].p); return e || []; }
    function etatJusque(j, kk) {
      var s = fusion(o.depart || {});
      for (var a = 0; a <= j; a++) {
        if (essais[a].depart) s = fusion(s, essais[a].depart);
        var et = etapesDe(a), fin = a < j ? et.length - 1 : kk;
        for (var b = 0; b <= fin && b < et.length; b++) s = fusion(s, et[b].etat);
        if (a < j && essais[a].final) s = fusion(s, essais[a].final);
      }
      if (kk >= etapesDe(j).length - 1 && etat[j].f && essais[j].final) s = fusion(s, essais[j].final);
      return s;
    }
    function rendre(s) { try { o.appliquer(s, ctx); } catch (e) { if (window.console) console.error(e); } }
    // au téléphone, une chaîne garde sa taille et son cadre .cel défile de côté (n°376) : le pas montre sa zone
    function voir(z) {
      var cadre = racine.querySelector(".ep-scene .cel"), svg = cadre && cadre.querySelector("svg");
      if (!z || !svg || !window.ChaineEnLigne || !svg.viewBox || !svg.viewBox.baseVal) return;
      var e = svg.getBoundingClientRect().width / (svg.viewBox.baseVal.width || 1);
      window.ChaineEnLigne.montrer(cadre, z[0] * e, z[1] * e);
    }
    function libelle(j, p) { return p === null || p === undefined ? "—" : essais[j].choix[p]; }
    function estJuste(j) {
      var J = essais[j].juste, p = etat[j].p;
      if (J === null || J === undefined || p === null) return null;
      return typeof J === "function" ? !!J(p) : p === J;
    }
    function observe(j) {
      var x = valeur(essais[j].observe, etat[j].p);
      if (x !== undefined && x !== null) return x;
      var J = essais[j].juste;
      return typeof J === "number" ? essais[j].choix[J] : "";
    }

    // ── mémoire (le champ caché, que la sauvegarde de la page ramasse) ──
    // une page qui ne ramasse pas ses champs (un TP) donne sa clé (o.cle, au préfixe que son « Effacer » efface) :
    // la trace et la réponse écrite y sont gardées aussi
    var ecrites = [].slice.call(document.querySelectorAll('.ep-question-ecrite[data-ep="' + racine.id + '"] textarea[id]'));
    function garderCle() {
      if (!o.cle) return;
      var d = {m: memoire ? memoire.value : "", r: {}};
      ecrites.forEach(function (t) { d.r[t.id] = t.value; });
      try { localStorage.setItem(o.cle, JSON.stringify(d)); } catch (e) {}
    }
    if (o.cle) {
      var lu = null; try { lu = JSON.parse(localStorage.getItem(o.cle) || "null"); } catch (e) {}
      if (lu) { if (memoire && lu.m && !memoire.value) memoire.value = lu.m; ecrites.forEach(function (t) { if (lu.r && lu.r[t.id] && !t.value) t.value = lu.r[t.id]; }); }
      ecrites.forEach(function (t) { t.addEventListener("input", garderCle); });
    }
    function ecrire() {
      if (!memoire) return;
      memoire.value = JSON.stringify({v: 1, e: etat.map(function (x) { return [x.p, x.f ? 1 : 0]; })});
      try { memoire.dispatchEvent(new Event("input", {bubbles: true})); memoire.dispatchEvent(new Event("change", {bubbles: true})); } catch (e) {}
      garderCle();
    }
    function lire() {
      if (!memoire || !memoire.value) return false;
      var m; try { m = JSON.parse(memoire.value); } catch (e) { return false; }
      if (!m || !m.e || m.e.length !== N) return false;
      m.e.forEach(function (x, j) { etat[j].p = x[0] === null || x[0] === undefined || x[0] >= essais[j].choix.length ? null : x[0]; etat[j].f = !!x[1]; });
      for (var j = 1; j < N; j++) if (etat[j].f && !etat[j - 1].f) etat[j].f = false;
      i = 0; while (i < N - 1 && etat[i].f) i++;
      k = etat[i].f ? etapesDe(i).length - 1 : -1;
      repris = etat.some(function (x) { return x.f || x.p !== null; });
      return true;
    }

    // ── affichage ──
    function majJournal() {
      corps.innerHTML = ""; imprime.innerHTML = "";
      var faits = 0, justes = 0, notees = 0;
      essais.forEach(function (e, j) {
        var x = etat[j], ok = estJuste(j);
        if (x.f) { faits++; if (ok !== null) { notees++; if (ok) justes++; } }
        var li = imprime.appendChild(el("li"));
        li.appendChild(el("b", null, (e.titre || "Essai " + (j + 1)) + " — "));
        li.appendChild(document.createTextNode((e.reglage || "") + " Ma prévision : " + (x.p === null ? "________" : libelle(j, x.p)) + ". Ce qui s'est passé : " + (x.f ? observe(j) : "________") + "."));
        if (x.p === null && !x.f) return;
        var tr = corps.appendChild(el("tr"));
        tr.appendChild(el("th", {scope: "row"}, String(j + 1)));
        tr.appendChild(el("td", null, libelle(j, x.p)));
        var td = tr.appendChild(el("td", null, x.f ? observe(j) : "pas encore essayé"));
        if (x.f && ok !== null) td.appendChild(el("span", {"class": "ep-marque " + (ok ? "ep-ok" : "ep-ko")}, ok ? " ✔ prévu juste" : " ✘ différent de ma prévision"));
      });
      journal.hidden = !corps.children.length;
      compte.textContent = "Essais faits : " + faits + " sur " + N + (notees ? " · Prévisions justes : " + justes + " sur " + notees : "")
        + (faits === N ? ". Une prévision juste ne remplace pas l'essai : c'est l'essai qui prouve." : ".");
      racine.classList.toggle("ep-termine", faits === N);
    }
    function majPanneau() {
      var e = essais[i], x = etat[i], et = etapesDe(i), demarre = k >= 0 || x.f;
      num.textContent = !e.titre || e.titre === "Essai " + (i + 1) ? "Essai " + (i + 1) + " / " + N : e.titre + " · " + (i + 1) + " / " + N;
      reglage.textContent = e.reglage || "";
      question.textContent = e.question ? "✍️ Ta prévision, avant d'essayer : " + e.question : "";
      prev.hidden = !e.question;
      choixBox.innerHTML = "";
      (e.choix || []).forEach(function (c, j) {
        var b = choixBox.appendChild(el("button", {type: "button", "class": "ep-c", "aria-pressed": x.p === j ? "true" : "false"}, c));
        fermer(b, demarre || enCours);
        b.addEventListener("click", function () { if (ferme(b) || k >= 0 || etat[i].f || enCours) { expliquer(); return; } touche = true; repris = false; etat[i].p = j; ecrire(); majPanneau(); majJournal(); });
      });
      var bloque = !!e.question && x.p === null;
      var fini = x.f;
      fermer(bPas, bloque || fini || enCours || !!e.jouer);
      bPas.hidden = !!e.jouer;
      fermer(bTout, bloque || fini || (enCours && !!e.jouer));
      if (!enCours) bTout.textContent = e.jouer ? (e.bouton || "▶ Lancer l'essai") : "▶ Jouer l'essai";
      bSuiv.hidden = !(fini && i < N - 1);
      if (bloque) dit.textContent = "Choisis d'abord ta prévision : l'essai s'ouvre ensuite.";
      else if (!demarre) dit.textContent = !e.question ? "Lance l'essai quand tu es prêt·e." : e.jouer ? "Ta prévision est notée. Lance l'essai." : "Ta prévision est notée. Avance d'un pas, ou joue l'essai en entier.";
      else if (k >= 0 && et[k] && !fini) dit.textContent = "Pas " + (k + 1) + " / " + et.length + " — " + et[k].texte;
      constat.hidden = !fini;
      if (fini) {
        constat.innerHTML = "";
        var ok = estJuste(i);
        if (e.question && x.p !== null) {
          var p1 = constat.appendChild(el("p", {"class": "ep-rappel"}));
          p1.appendChild(el("b", null, "Ta prévision : "));
          p1.appendChild(document.createTextNode("« " + libelle(i, x.p) + " »."));
          if (ok !== null) p1.appendChild(el("span", {"class": "ep-marque " + (ok ? "ep-ok" : "ep-ko")}, ok ? " ✔ C'est ce qui s'est passé." : " ✘ Ce n'est pas ce qui s'est passé."));
        }
        var ob = observe(i);
        if (ob) { var p2 = constat.appendChild(el("p")); p2.appendChild(el("b", null, "Ce qui s'est passé : ")); p2.appendChild(document.createTextNode(ob + ".")); }
        var c = valeur(e.constat, x.p);
        if (c) constat.appendChild(el("p", {"class": "ep-texte"}, c));
        var r = valeur(e.regarde, x.p);
        if (r && ok === false) constat.appendChild(el("p", {"class": "ep-regarde"}, "👀 " + r));
        if (i === N - 1) constat.appendChild(el("p", {"class": "ep-fin"}, o.fin || "Les essais sont faits. Réponds maintenant à la question écrite, sous le dessin."));
        if (!enCours) dit.textContent = (et.length && et[et.length - 1] ? "Pas " + et.length + " / " + et.length + " — " + et[et.length - 1].texte + " " : "") + "Essai " + (i + 1) + " terminé : lis le constat.";
      }
    }
    function tout() { rendre(etatJusque(i, k)); majPanneau(); majJournal(); annoncerReprise(); }
    // repris d'une visite d'avant : le dire, sinon un essai terminé ressemble à des boutons en panne
    function annoncerReprise() {
      if (!repris || touche || enCours) return;
      var faits = etat.filter(function (x) { return x.f; }).length;
      dit.textContent = "Tu reprends où tu t'étais arrêté·e : " + faits + " essai" + (faits > 1 ? "s" : "") + " fait" + (faits > 1 ? "s" : "") + " sur " + N + "."
        + (faits === N ? " Pour tout rejouer, touche deux fois « ↺ Tout recommencer »." : "");
    }

    // ── les gestes ──
    function arreter() { if (minuterie) { clearTimeout(minuterie); minuterie = null; } if (enCours && !essais[i].jouer) { enCours = false; } }
    function finir() { etat[i].f = true; enCours = false; ecrire(); tout(); }
    function unPas() {
      var et = etapesDe(i);
      if (etat[i].f || (essais[i].question && etat[i].p === null)) return;
      touche = true;
      k = Math.min(k + 1, et.length - 1);
      rendre(etatJusque(i, k));
      voir(et[k].voir);
      dit.textContent = "Pas " + (k + 1) + " / " + et.length + " — " + et[k].texte;
      if (k >= et.length - 1) finir(); else { majPanneau(); dit.textContent = "Pas " + (k + 1) + " / " + et.length + " — " + et[k].texte; }
    }
    function jouer() {
      var e = essais[i];
      if (etat[i].f) return;
      if (e.jouer) {
        if (enCours) return;
        enCours = true; touche = true; fermer(bTout, true); bTout.textContent = "… essai en cours";
        fermer(bZero, true); choixBox.querySelectorAll("button").forEach(function (b) { fermer(b, true); });
        e.jouer(ctx, function () { fermer(bZero, false); k = etapesDe(i).length - 1; finir(); });
        return;
      }
      if (enCours) { arreter(); bTout.textContent = "▶ Reprendre"; majPanneau(); return; }
      enCours = true; bTout.textContent = "⏸ Pause"; fermer(bPas, true);
      (function boucle() {
        unPas();
        if (etat[i].f) { enCours = false; tout(); return; }
        minuterie = setTimeout(boucle, PAS);
      })();
    }
    function suivant() {
      if (i >= N - 1 || !etat[i].f) return;
      i++; k = -1; tout(); tete.focus({preventScroll: false});
    }
    var arme = null;
    function zero() {
      if (!arme) { bZero.textContent = "↺ Sûr ? Touche encore"; arme = setTimeout(function () { arme = null; bZero.textContent = "↺ Tout recommencer"; }, 3000); return; }
      clearTimeout(arme); arme = null; bZero.textContent = "↺ Tout recommencer";
      arreter(); enCours = false;
      etat.forEach(function (x) { x.p = null; x.f = false; });
      i = 0; k = -1; repris = false; ecrire(); if (o.zero) o.zero(ctx); tout();
    }
    bPas.addEventListener("click", function () { if (ferme(bPas)) { expliquer(); return; } arreter(); unPas(); });
    bTout.addEventListener("click", function () { if (ferme(bTout) && !(enCours && !essais[i].jouer)) { expliquer(); return; } jouer(); });
    bSuiv.addEventListener("click", suivant);
    bZero.addEventListener("click", function () { if (ferme(bZero)) { expliquer(); return; } zero(); });

    var ctx = {
      racine: racine, scene: racine.querySelector(".ep-scene"),
      dire: function (t) { dit.textContent = t; },
      appliquer: function (delta) { rendre(fusion(etatJusque(i, k), delta)); },
      essai: function () { return i; }, prevision: function () { return etat[i].p; }
    };

    // ── impression : l'image complète (n°176) et ce que l'élève a fait (n°358) ──
    if (o.imprimer) {
      window.addEventListener("beforeprint", function () { rendre(fusion(etatJusque(i, k), o.imprimer)); });
      window.addEventListener("afterprint", function () { rendre(etatJusque(i, k)); });
    }

    var sj = racine.querySelector(".ep-sansjs"); if (sj) sj.hidden = true;
    lire(); tout();
    // la sauvegarde de la page peut remplir le champ caché après nous : on la relit tant que l'élève n'a rien touché
    window.addEventListener("load", function () { if (!touche && lire()) tout(); });
    return {ctx: ctx, etat: etat, rafraichir: tout};
  }
  window.EssaiPredit = EssaiPredit;
})();
