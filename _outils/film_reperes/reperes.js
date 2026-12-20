/* Les numéros d'un film se touchent — clé de voûte n°392 (Pascal, 20/12/2026 : « toucher les numéros du film et on a
   sa désignation »). Source unique : _outils/film_reperes/ (poser.py). Ne pas le modifier dans la page.

   Quand le film est arrêté sur une image qui montre ses pastilles numérotées — l'affiche, avant de lancer, ou la
   dernière image (n°176) —, chaque pastille devient un bouton : le toucher affiche son nom, lu dans la légende
   numérotée de la page (`ol.s3d-liste`, `ol.f3d-liste`, `ol.tpa-3d-liste`). Les positions viennent de
   `reperes.json`, par affiche (le nom du fichier de l'affiche) : un film dont l'affiche change (les trois freins, les
   trois appareils) suit son affiche. Pendant la lecture, rien ne recouvre le film. */
(function () {
  "use strict";
  var D = document, DONNEES = null;
  try { DONNEES = JSON.parse(D.getElementById("film-reperes-donnees").textContent); } catch (e) { return; }
  var LISTES = ["ol.s3d-liste", "ol.f3d-liste", "ol.tpa-3d-liste"];
  function nomFichier(u) { return String(u || "").split("#")[0].split("?")[0].split("/").pop(); }
  function legende(v) {
    for (var p = v.parentNode; p && p !== D.documentElement; p = p.parentNode) {
      for (var i = 0; i < LISTES.length; i++) { var o = p.querySelector(LISTES[i]); if (o) return o; }
    }
    return null;
  }
  function nom(v, n) {
    var o = legende(v); if (!o) return "";
    var lis = [].slice.call(o.children).filter(function (x) { return x.tagName === "LI"; }), rang = 0;
    for (var i = 0; i < lis.length; i++) {
      var a = lis[i].getAttribute("value"); rang = a ? parseInt(a, 10) : rang + 1;
      if (rang === n) return lis[i].textContent.replace(/\s+/g, " ").trim();
    }
    return "";
  }
  function equiper(v) {
    var cadre = v.parentNode; if (!cadre || cadre.querySelector(":scope > .fr-reperes")) return;
    cadre.classList.add("fr-cadre");
    var couche = D.createElement("div"); couche.className = "fr-reperes"; couche.setAttribute("aria-label", "Les numéros de l'image");
    var bulle = D.createElement("p"); bulle.className = "fr-bulle"; bulle.setAttribute("role", "status"); bulle.hidden = true;
    var aide = D.createElement("p"); aide.className = "fr-aide"; aide.hidden = true;
    aide.textContent = "👆 Film arrêté : touche un numéro de l'image, son nom s'affiche.";
    cadre.appendChild(couche); cadre.parentNode.insertBefore(aide, cadre.nextSibling);
    var ouvert = null;
    function fermer() { if (ouvert) ouvert.setAttribute("aria-expanded", "false"); ouvert = null; bulle.hidden = true; }
    function construire() {
      fermer(); couche.innerHTML = ""; couche.appendChild(bulle);
      var e = DONNEES[nomFichier(v.getAttribute("poster"))];
      var reperes = (e && e.reperes) || [];
      aide.hidden = !reperes.length;
      reperes.forEach(function (r) {
        var b = D.createElement("button"); b.type = "button"; b.className = "fr-rep";
        b.style.left = (r[1] / 960 * 100).toFixed(2) + "%"; b.style.top = (r[2] / 676 * 100).toFixed(2) + "%";
        b.setAttribute("data-n", r[0]); b.setAttribute("aria-expanded", "false");
        b.setAttribute("aria-label", "Repère " + r[0] + (nom(v, r[0]) ? " : " + nom(v, r[0]) : ""));
        b.addEventListener("click", function (ev) {
          ev.stopPropagation(); ev.preventDefault();
          if (ouvert === b) { fermer(); return; }
          fermer(); ouvert = b; b.setAttribute("aria-expanded", "true");
          var t = nom(v, r[0]); bulle.textContent = r[0] + (t ? " — " + t : "");
          bulle.hidden = false;
          /* la bulle reste dans l'image : sous le numéro, ou au-dessus quand il est en bas */
          var W = cadre.clientWidth, H = cadre.clientHeight, cx = b.offsetLeft, cy = b.offsetTop, rr = b.offsetWidth / 2;
          var w = bulle.offsetWidth, h = bulle.offsetHeight;
          bulle.style.left = Math.max(4, Math.min(W - w - 4, cx - w / 2)) + "px";
          bulle.style.top = (cy + rr + 6 + h < H ? cy + rr + 6 : Math.max(4, cy - rr - 6 - h)) + "px";
        });
        couche.appendChild(b);
      });
      etat();
    }
    function etat() {
      var d = v.duration || 0, t = v.currentTime || 0;
      var montre = v.paused && (t < 0.05 || v.ended || (d > 0 && t >= d - 1.5));
      cadre.classList.toggle("fr-arret", !!montre);
      if (!montre) fermer();
    }
    ["play", "playing", "pause", "ended", "seeked", "loadedmetadata", "emptied"].forEach(function (ev) { v.addEventListener(ev, etat); });
    if (window.MutationObserver) new MutationObserver(construire).observe(v, { attributes: true, attributeFilter: ["poster"] });
    D.addEventListener("click", function (ev) { if (ouvert && !(ev.target.closest && ev.target.closest(".fr-rep"))) fermer(); });
    D.addEventListener("keydown", function (ev) { if (ev.key === "Escape") fermer(); });
    construire();
  }
  function tout() { [].slice.call(D.querySelectorAll("video")).forEach(equiper); }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", tout); else tout();
})();
