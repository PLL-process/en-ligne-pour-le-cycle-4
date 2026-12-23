/* film3d.js — le lecteur des films « Comment ça marche ? » (voir LISEZMOI.md). Aucune dépendance, marche hors ligne (file://).
   La page porte déjà la vidéo, ses sous-titres et la bande d'images ; ce fichier ajoute :
   1. les mots de la voix, sous le film : celui qu'on entend s'éclaire (rien n'est gravé dans l'image) ;
   2. la bande d'images : toucher une image rejoue ce moment, puis le film s'arrête ;
   3. un arrêt, une seule fois, juste avant l'instant important : « Que va-t-il se passer ? » (une prévision, pas une note) ;
   4. « À toi de raconter » : le film se tait, l'élève parle, puis il compare avec la voix.
   Sans JavaScript : la vidéo, ses commandes et ses sous-titres suffisent. */
(function () {
  "use strict";
  var D = document;
  function el(n, c, t) { var e = D.createElement(n); if (c) e.className = c; if (t !== undefined) e.textContent = t; return e; }

  function monter(boite) {
    var v = boite.querySelector("video"), src = boite.querySelector("script.f3d-donnees"), sous = boite.querySelector(".f3d-sous");
    if (!v || !src || !sous || boite.getAttribute("data-f3d-pret")) return;
    var d; try { d = JSON.parse(src.textContent); } catch (e) { return; }
    boite.setAttribute("data-f3d-pret", "1"); sous.hidden = false;
    var texte = sous.querySelector(".f3d-texte"), images = [].slice.call(sous.querySelectorAll(".f3d-bande button")), q = d.question;
    var arret = null, raconte = false, posee = false, attente = false, choix = null, prec = 0, phrase = -2, tourne = false, moi = false;

    /* ── les sous-titres du lecteur : seulement en plein écran, sinon les mots sont sous le film ── */
    function plein() { return D.fullscreenElement === v || D.webkitFullscreenElement === v || !!v.webkitDisplayingFullscreen; }
    function sousTitres() { for (var i = 0; i < v.textTracks.length; i++) v.textTracks[i].mode = plein() && !raconte ? "showing" : "hidden"; }
    ["fullscreenchange", "webkitfullscreenchange"].forEach(function (n) { D.addEventListener(n, sousTitres); });
    ["webkitbeginfullscreen", "webkitendfullscreen", "loadedmetadata", "play"].forEach(function (n) { v.addEventListener(n, sousTitres); }); sousTitres();

    /* ── les mots ── */
    var ligne = el("span", "f3d-ligne"); texte.appendChild(ligne);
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
    function image(t) { images.forEach(function (b) { var ici = t >= +b.getAttribute("data-de") - 0.05 && t < +b.getAttribute("data-a") - 0.05 && (t > 0.05 || !v.paused); if (ici) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current"); }); }

    /* ── la boucle : précise (une fois par image affichée) tant que le film tourne ── */
    function pas() {
      var t = v.currentTime;
      if (arret !== null && t >= arret) { arret = null; v.pause(); }
      else if (q && !posee && arret === null && !raconte && !plein() && prec < q.t && t >= q.t && t - prec < 1.2) demander();
      if (choix !== null && t >= q.fin) repondre();
      prec = t; suivre(t); image(t);
      if (!v.paused && !v.ended) requestAnimationFrame(pas); else tourne = false;
    }
    function lancer() { if (!tourne) { tourne = true; requestAnimationFrame(pas); } }
    v.addEventListener("play", function () { if (attente) finAttente(); lancer(); });
    v.addEventListener("playing", lancer);
    v.addEventListener("seeking", function () { if (!moi) arret = null; });
    v.addEventListener("seeked", function () { moi = false; prec = v.currentTime; if (v.paused) { suivre(prec); image(prec); } });
    v.addEventListener("ended", function () { if (raconte) finRaconte(); image(-1); });

    function aller(t, fin) {
      function partir() { moi = true; arret = fin; v.currentTime = t; prec = t; var p = v.play(); if (p && p.catch) p.catch(function () {}); }
      if (attente) finAttente();
      if (v.scrollIntoView) (v.closest(".f3d-ecran") || v).scrollIntoView({ block: "nearest" });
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
    function demander() { posee = attente = true; v.pause(); boite.classList.add("f3d-attend"); texte.hidden = true; zone.hidden = false; zone.focus({ preventScroll: true }); if (zone.scrollIntoView) zone.scrollIntoView({ block: "nearest" }); }
    function finAttente() { attente = false; boite.classList.remove("f3d-attend"); zone.hidden = true; texte.hidden = false; }
    function reprendre() { finAttente(); if (choix !== null) { bilan.textContent = "Ta prévision : « " + q.c[choix] + " ». Regarde…"; bilan.className = "f3d-bilan"; bilan.hidden = false; } var p = v.play(); if (p && p.catch) p.catch(function () {}); }
    function repondre() { var juste = choix === q.bon; bilan.className = "f3d-bilan " + (juste ? "f3d-juste" : "f3d-autre"); bilan.textContent = (juste ? "✅ Bien prévu ! " : "👀 Tu avais prévu : « " + q.c[choix] + " ». ") + q.dit; choix = null; }

    /* ── « À toi de raconter » ── */
    var bouton = sous.querySelector(".f3d-raconte");
    function finRaconte() { raconte = false; v.muted = false; phrase = -2; bouton.textContent = "🔊 Réécouter avec la voix, et comparer"; bouton.setAttribute("data-comparer", "1"); ligne.textContent = ""; ligne.appendChild(el("span", "f3d-consigne", "Tu as tout dit ? Réécoute, et compare.")); phrase = -3; sousTitres(); }
    if (bouton) bouton.addEventListener("click", function () {
      if (raconte) { v.pause(); finRaconte(); return; }
      if (bouton.getAttribute("data-comparer")) { bouton.removeAttribute("data-comparer"); bouton.textContent = "🎤 À toi de raconter"; aller(0, null); return; }
      raconte = true; v.muted = true; phrase = -2; bouton.textContent = "⏹ J'ai fini de raconter"; sousTitres(); aller(0, null); ecrire(-1);
    });
    ecrire(-1);
  }

  function tout() { [].forEach.call(D.querySelectorAll(".f3d"), monter); }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", tout); else tout();
  window.film3d = { monter: monter };
})();
