/* film3d.js — le lecteur des films « Comment ça marche ? » (voir LISEZMOI.md). Aucune dépendance, marche hors ligne (file://).
   La page porte déjà la vidéo, ses sous-titres et la bande d'images ; ce fichier ajoute :
   1. les mots de la voix, sous le film : celui qu'on entend s'éclaire (rien n'est gravé dans l'image) ; un bouton les cache à qui n'en a pas besoin ;
   2. la bande d'images : toucher une image rejoue ce moment, puis le film s'arrête ;
   3. un arrêt, une seule fois, juste avant l'instant important : « Que va-t-il se passer ? » (une prévision, pas une note) ;
   4. « À toi de raconter » : le film se tait, l'élève parle, puis il compare avec la voix ;
   5. facultatif, un schéma qui se construit avec le film : chaque morceau (`data-id`) paraît quand la voix en parle ; le toucher rejoue ce moment.
   Sans JavaScript : la vidéo, ses commandes et ses sous-titres suffisent. */
(function () {
  "use strict";
  var D = document;
  function el(n, c, t) { var e = D.createElement(n); if (c) e.className = c; if (t !== undefined) e.textContent = t; return e; }

  /* ce que les barres fixes de la page cachent, en haut et en bas de l'écran (navigation, mode mission) */
  function barres() {
    var x = innerWidth / 2, haut = 0, bas = 0, y;
    function fixe(e) { while (e && e !== D.body) { var p = getComputedStyle(e).position; if (p === "fixed" || p === "sticky") return e.getBoundingClientRect(); e = e.parentElement; } return null; }
    for (y = 2; y < 240; y += 8) { var h = fixe(D.elementFromPoint(x, y)); if (h) haut = Math.max(haut, h.bottom); }
    for (y = innerHeight - 2; y > innerHeight - 160; y -= 8) { var b = fixe(D.elementFromPoint(x, y)); if (b) bas = Math.max(bas, innerHeight - b.top); }
    return [Math.min(haut, 240), Math.min(bas, 160)];
  }
  function montrer(e) { var m = barres(); e.style.scrollMargin = Math.max(76, Math.round(m[0]) + 8) + "px 0 " + Math.max(12, Math.round(m[1]) + 8) + "px"; if (e.scrollIntoView) e.scrollIntoView({ block: "nearest" }); }

  function monter(boite) {
    var v = boite.querySelector("video"), src = boite.querySelector("script.f3d-donnees"), sous = boite.querySelector(".f3d-sous");
    if (!v || !src || !sous || boite.getAttribute("data-f3d-pret")) return;
    var d; try { d = JSON.parse(src.textContent); } catch (e) { return; }
    boite.setAttribute("data-f3d-pret", "1"); sous.hidden = false;
    var texte = sous.querySelector(".f3d-texte"), images = [].slice.call(sous.querySelectorAll(".f3d-bande button")), q = d.question;
    var arret = null, raconte = false, posee = false, attente = false, choix = null, prec = 0, phrase = -2, tourne = false, moi = false, sansMots = false;

    /* ── les sous-titres du lecteur : seulement en plein écran, sinon les mots sont sous le film ── */
    function plein() { return D.fullscreenElement === v || D.webkitFullscreenElement === v || !!v.webkitDisplayingFullscreen; }
    function sousTitres() { for (var i = 0; i < v.textTracks.length; i++) v.textTracks[i].mode = plein() && !raconte ? "showing" : "hidden"; }
    ["fullscreenchange", "webkitfullscreenchange"].forEach(function (n) { D.addEventListener(n, sousTitres); });
    ["webkitbeginfullscreen", "webkitendfullscreen", "loadedmetadata", "play"].forEach(function (n) { v.addEventListener(n, sousTitres); }); sousTitres();

    /* ── les mots ── */
    var ligne = el("span", "f3d-ligne"); texte.appendChild(ligne);
    function panneau() { texte.hidden = attente || (sansMots && !raconte); }
    function ecrire(i) {
      if (i === phrase) return; phrase = i; ligne.textContent = "";
      if (raconte) { ligne.appendChild(el("span", "f3d-consigne", "🎤 À toi : raconte à voix haute ce que tu vois.")); return; }
      if (i < 0) { ligne.appendChild(el("span", "f3d-consigne", "▶ Lance le film, ou touche une image.")); return; }
      d.voix[i][2].forEach(function (m, k) { var x = /^([«\s]*)(.*?)([\s\u00a0,;:.!?…»]*)$/.exec(m[0]); ligne.appendChild(D.createTextNode((k ? " " : "") + x[1])); ligne.appendChild(el("span", "f3d-mot", x[2])); ligne.appendChild(D.createTextNode(x[3])); });
    }
    function suivre(t) {
      var i = -1, n = d.voix.length; while (i + 1 < n && d.voix[i + 1][0] - 0.12 <= t) i++;
      ecrire(i); if (raconte || i < 0) return;
      var mots = d.voix[i][2], k = -1; while (k + 1 < mots.length && mots[k + 1][1] <= t + 0.04) k++; if (t > d.voix[i][1] + 0.1) k = -1;
      var s = texte.querySelectorAll(".f3d-mot"); for (var j = 0; j < s.length; j++) s[j].classList.toggle("f3d-dit", j === k);
    }
    /* ── le schéma qui se construit avec le film ── */
    var fig = boite.querySelector(".f3d-chaine"), scenes = d.chaine || [], morceaux = {}, scene = -2, complet = !fig;
    function schema(t) {
      if (!fig) return;
      var k = -1, vus = {}, ici = {}, i; while (k + 1 < scenes.length && scenes[k + 1][0] <= t + 0.02) k++;
      if (k === scenes.length - 1 && !complet) { complet = true; scene = -2; }
      if (k === scene) return; scene = k;
      scenes.slice(0, k + 1).forEach(function (s) { s[1].forEach(function (n) { vus[n] = 1; }); }); if (k >= 0) scenes[k][1].forEach(function (n) { ici[n] = 1; });
      for (i in morceaux) { morceaux[i].classList.toggle("f3d-pas-encore", !complet && !vus[i]); morceaux[i].classList.toggle("f3d-ici", !!ici[i]); }
      fig.classList.toggle("f3d-suit", k >= 0 && k < scenes.length - 1); fig.classList.toggle("f3d-vide", !complet && k < 0); fig.classList.toggle("f3d-complet", complet);
      var cadre = fig.querySelector(".cel"), g = Infinity, dr = -Infinity;                        // au téléphone, le cadre défile de côté : il amène le morceau dont on parle
      if (cadre && window.ChaineEnLigne) { var o = cadre.getBoundingClientRect().left - cadre.scrollLeft; for (i in ici) if (morceaux[i]) { var r = morceaux[i].getBoundingClientRect(); g = Math.min(g, r.left - o); dr = Math.max(dr, r.right - o); } if (dr > g) window.ChaineEnLigne.montrer(cadre, g, dr); }
    }
    if (fig) {
      [].forEach.call(fig.querySelectorAll("[data-id]"), function (m) { morceaux[m.getAttribute("data-id")] = m; });
      var tout_ = el("button", "f3d-btn f3d-toutvoir", "Voir le schéma complet"); tout_.type = "button"; tout_.addEventListener("click", function () { complet = true; scene = -2; schema(v.currentTime); });
      var attend = el("p", "f3d-consigne f3d-attend-film", "▶ Lance le film : le schéma se construit avec lui. "); attend.appendChild(tout_); fig.insertBefore(attend, fig.firstChild);
      fig.addEventListener("click", function (e) { var m = e.target.closest ? e.target.closest("[data-id]") : null, n = m && m.getAttribute("data-id"), k = -1; if (!n || m.classList.contains("f3d-pas-encore")) return;
        scenes.some(function (s, i) { if (s[1].indexOf(n) >= 0) { k = i; return true; } return false; }); if (k >= 0) aller(Math.max(0, scenes[k][0] - 0.2), scenes[k + 1] ? scenes[k + 1][0] - 0.05 : null); });
    }
    function image(t) { images.forEach(function (b) { var ici = t >= +b.getAttribute("data-de") - 0.05 && t < +b.getAttribute("data-a") - 0.05 && (t > 0.05 || !v.paused); if (ici) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current"); }); }

    /* ── la boucle : précise (une fois par image affichée) tant que le film tourne ── */
    function pas() {
      var t = v.currentTime;
      if (arret !== null && t >= arret) { arret = null; v.pause(); }
      else if (q && !posee && arret === null && !raconte && !plein() && prec < q.t && t >= q.t && t - prec < 1.2) demander();
      if (choix !== null && t >= q.fin) repondre();
      prec = t; suivre(t); image(t); schema(t);
      if (!v.paused && !v.ended) requestAnimationFrame(pas); else tourne = false;
    }
    function lancer() { if (!tourne) { tourne = true; requestAnimationFrame(pas); } }
    v.addEventListener("play", function () { if (attente) finAttente(); lancer(); });
    v.addEventListener("playing", lancer);
    v.addEventListener("seeking", function () { if (!moi) arret = null; });
    v.addEventListener("seeked", function () { moi = false; prec = v.currentTime; if (v.paused) { suivre(prec); image(prec); schema(prec); } });
    v.addEventListener("ended", function () { if (raconte) finRaconte(); image(-1); schema(1e9); });

    function aller(t, fin) {
      function partir() { moi = true; arret = fin; v.currentTime = t; prec = t; var p = v.play(); if (p && p.catch) p.catch(function () {}); }
      if (attente) finAttente();
      montrer(v.closest(".f3d-ecran") || v);
      if (v.readyState >= 1) partir(); else { v.addEventListener("loadedmetadata", partir, { once: true }); v.load(); }
    }
    images.forEach(function (b) { b.addEventListener("click", function () { aller(+b.getAttribute("data-de"), +b.getAttribute("data-a")); }); });

    /* ── « Que va-t-il se passer ? » ── */
    var zone = el("div", "f3d-question"), bilan = el("p", "f3d-bilan"); zone.hidden = bilan.hidden = true; zone.tabIndex = -1; zone.setAttribute("role", "group"); bilan.setAttribute("role", "status");
    texte.parentNode.insertBefore(zone, texte.nextSibling); texte.parentNode.insertBefore(bilan, zone.nextSibling);
    if (q) {
      var titre = el("p", "f3d-demande"); titre.id = (v.id || "film") + "-question"; titre.appendChild(el("b", "", "⏸ " + (q.titre || "Que va-t-il se passer ?"))); titre.appendChild(D.createTextNode(" " + q.q)); zone.setAttribute("aria-labelledby", titre.id); zone.appendChild(titre);
      var rang = el("div", "f3d-choix"); zone.appendChild(rang);
      q.c.forEach(function (c, i) { var b = el("button", "f3d-btn", c); b.type = "button"; b.addEventListener("click", function () { choix = i; reprendre(); }); rang.appendChild(b); });
      var suite = el("button", "f3d-suite", "▶ Voir la suite"); suite.type = "button"; suite.addEventListener("click", reprendre); zone.appendChild(suite);
    }
    function demander() { posee = attente = true; v.pause(); boite.classList.add("f3d-attend"); panneau(); zone.hidden = false; zone.focus({ preventScroll: true }); montrer(zone); }
    function finAttente() { attente = false; boite.classList.remove("f3d-attend"); zone.hidden = true; panneau(); }
    function reprendre() { finAttente(); if (choix !== null) { bilan.textContent = "Ta prévision : « " + q.c[choix] + " ». Regarde…"; bilan.className = "f3d-bilan"; bilan.hidden = false; } var p = v.play(); if (p && p.catch) p.catch(function () {}); }
    function repondre() { var juste = choix === q.bon; bilan.className = "f3d-bilan " + (juste ? "f3d-juste" : "f3d-autre"); bilan.textContent = (juste ? "✅ Bien prévu ! " : "👀 Tu avais prévu : « " + q.c[choix] + " ». ") + q.dit; choix = null; }

    /* ── « À toi de raconter » ── */
    var bouton = sous.querySelector(".f3d-raconte");
    function finRaconte() { raconte = false; v.muted = false; phrase = -2; bouton.textContent = "🔊 Réécouter avec la voix, et comparer"; bouton.setAttribute("data-comparer", "1"); ligne.textContent = ""; ligne.appendChild(el("span", "f3d-consigne", "Tu as tout dit ? Réécoute, et compare.")); phrase = -3; sousTitres(); panneau(); }
    if (bouton) bouton.addEventListener("click", function () {
      if (raconte) { v.pause(); finRaconte(); return; }
      if (bouton.getAttribute("data-comparer")) { bouton.removeAttribute("data-comparer"); bouton.textContent = "🎤 À toi de raconter"; aller(0, null); return; }
      raconte = true; v.muted = true; phrase = -2; bouton.textContent = "⏹ J'ai fini de raconter"; sousTitres(); panneau(); aller(0, null); ecrire(-1);
    });

    /* ── cacher les mots : ils aident qui lit mal ; un bon lecteur peut préférer ne regarder que l'image ── */
    if (bouton) { var mots = el("button", "f3d-mots", "💬 Cacher les mots"); mots.type = "button"; bouton.parentNode.insertBefore(mots, bouton.nextSibling);
      mots.addEventListener("click", function () { sansMots = !sansMots; mots.textContent = sansMots ? "💬 Montrer les mots" : "💬 Cacher les mots"; panneau(); }); }
    ecrire(-1); schema(-1);

    /* ── un lien direct vers le film l'ouvre (n°359) ── */
    var volet = boite.closest("details");
    function parLien() { if (volet && location.hash === "#" + volet.id && !volet.open) { volet.open = true; volet.scrollIntoView({ block: "start" }); } }
    /* le mode mission affiche son premier écran et remonte la page : une fois la page posée, on revient au film. La marge de
       défilement de la mission l'arrête sous sa barre. (Avant le 24/12/2026, on reculait de la hauteur de la barre ; quand le
       film est avant elle, dans la situation, on revenait tout en haut.) */
    function auFilm() {
      var but = location.hash.length > 1 && D.getElementById(location.hash.slice(1)); if (but && (but === volet || but.contains(boite))) but.scrollIntoView({ block: "start" });
    }
    function plusTard() { [80, 600].forEach(function (ms) { setTimeout(auFilm, ms); }); }
    if (D.readyState === "complete") plusTard(); else window.addEventListener("load", plusTard);
    parLien(); window.addEventListener("hashchange", function () { parLien(); plusTard(); });
  }

  function tout() { [].forEach.call(D.querySelectorAll(".f3d"), monter); }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", tout); else tout();
  window.film3d = { monter: monter };
})();
