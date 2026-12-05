/* Voix des consignes — règle d'or n°379 (en essai, 05/12/2026). Source unique : _outils/voix_consignes/ (poser.py).
   Un bouton « 🔊 Écouter » par consigne lit son fichier (voix/<id>.ogg, sinon .mp3) ; le texte reste affiché ; rien ne
   se lit au chargement ; un fichier absent cache son bouton ; « 🐢 Plus lent » (×0,85) est gardé dans ce navigateur. */
(function () {
  "use strict";
  var D = document, courant = null, lent = false, annonce = null;
  try { lent = localStorage.getItem("voix-consignes-lent") === "1"; } catch (e) { lent = false; }
  function dire(t) {
    if (!annonce) { annonce = D.createElement("p"); annonce.className = "vc-annonce"; annonce.setAttribute("aria-live", "polite"); D.body.appendChild(annonce); }
    annonce.textContent = t;
  }
  function etat(b, joue) {
    b.setAttribute("aria-pressed", joue ? "true" : "false");
    var t = b.querySelector(".vc-txt"); if (t) t.textContent = joue ? "Pause" : "Écouter";
  }
  function arreter() { if (courant) { courant.a.pause(); etat(courant.b, false); courant = null; } }
  function jouer(b) {
    if (courant && courant.b === b) {
      if (courant.a.paused) { courant.a.play(); etat(b, true); dire("Lecture de la consigne"); }
      else { courant.a.pause(); etat(b, false); dire("Pause"); }
      return;
    }
    arreter();
    var base = b.getAttribute("data-voix"), a = new Audio(), opus = a.canPlayType('audio/ogg; codecs="opus"');
    var repli = !opus;
    a.src = base + (opus ? ".ogg" : ".mp3");
    a.playbackRate = lent ? 0.85 : 1;
    a.addEventListener("ended", function () { arreter(); dire("Fin de la consigne"); });
    a.addEventListener("error", function () {
      if (!repli) { repli = true; a.src = base + ".mp3"; a.playbackRate = lent ? 0.85 : 1; a.play().catch(function () {}); }
      else { b.hidden = true; if (courant && courant.b === b) courant = null; }
    });
    courant = { a: a, b: b };
    etat(b, true); dire("Lecture de la consigne");
    var p = a.play(); if (p && p.catch) p.catch(function () {});
  }
  function majLent() {
    var t = D.querySelectorAll(".voix-lent");
    for (var i = 0; i < t.length; i++) t[i].setAttribute("aria-pressed", lent ? "true" : "false");
    if (courant) courant.a.playbackRate = lent ? 0.85 : 1;
  }
  D.addEventListener("click", function (e) {
    var c = e.target && e.target.closest ? e.target : null;
    if (!c) return;
    var b = c.closest(".voix-consigne");
    if (b) { e.preventDefault(); jouer(b); return; }
    var l = c.closest(".voix-lent");
    if (l) { e.preventDefault(); lent = !lent; try { localStorage.setItem("voix-consignes-lent", lent ? "1" : "0"); } catch (x) {} majLent(); dire(lent ? "Voix plus lente" : "Voix normale"); }
  });
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", majLent); else majLent();
})();
