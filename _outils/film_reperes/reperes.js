/* Les numéros d'un film se touchent — clé de voûte n°392 (Pascal, 20/12/2026 : « toucher les numéros du film et on a
   sa désignation »). Source unique : _outils/film_reperes/ (poser.py). Ne pas le modifier dans la page.

   Quand le film est arrêté sur une image qui montre ses pastilles numérotées — l'affiche, avant de lancer, ou la
   dernière image (n°176) —, chaque pastille devient un bouton : le toucher affiche son nom, lu dans la légende
   numérotée de la page (`ol.s3d-liste`, `ol.f3d-liste`, `ol.tpa-3d-liste`). Les positions viennent de
   `reperes.json`, par affiche (le nom du fichier de l'affiche) : un film dont l'affiche change (les trois freins, les
   trois appareils) suit son affiche. Pendant la lecture, rien ne recouvre le film.

   Les objets en 3D aussi (Pascal, 20/12/2026 : « Les numéros des objets en 3D aussi […] Partout ») : sur l'image fixe
   d'une <figure class="o3d"> (ses deux affiches, étroite et large, dans `reperes.json` avec leur `taille`), et dans la
   vue qu'on fait tourner, où les pastilles du moteur (`.o3d-pastille`) deviennent elles-mêmes des boutons. Le nom est
   lu dans la légende numérotée qui suit la figure (le texte en gras de chaque ligne, sinon la ligne entière). */
(function () {
  "use strict";
  var D = document, DONNEES = null;
  try { DONNEES = JSON.parse(D.getElementById("film-reperes-donnees").textContent); } catch (e) { return; }
  var LISTES = ["ol.s3d-liste", "ol.f3d-liste", "ol.tpa-3d-liste"];
  function nomFichier(u) { return String(u || "").split("#")[0].split("?")[0].split("/").pop(); }
  function legendeO3d(fig) {
    for (var x = fig; x && x !== D.body; x = x.parentNode) {
      for (var y = x.nextElementSibling; y; y = y.nextElementSibling) {
        if (y.tagName === "OL") return y;
        var o = y.querySelector && y.querySelector("ol"); if (o) return o;
        if (/^(SECTION|H2|H3)$/.test(y.tagName)) return null;
      }
      if (x.tagName === "DETAILS" || x.tagName === "SECTION") return null;
    }
    return null;
  }
  function legende(v) {
    var f = v.closest && v.closest("figure.o3d"); if (f) return legendeO3d(f);
    var fp = v.closest && v.closest("details.o3d-film");            /* le film « pièce par pièce » d'un objet 3D */
    if (fp && fp.parentNode.querySelector("figure.o3d")) return legendeO3d(fp.parentNode.querySelector("figure.o3d"));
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
      if (rang === n) {
        var g = lis[i].querySelector(":scope > b, :scope > strong");
        return (g || lis[i]).textContent.replace(/\s+/g, " ").trim().replace(/[.:\u00a0 ]+$/, "");
      }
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
    function suivre() {
      ["play", "playing", "pause", "ended", "seeked", "loadedmetadata", "emptied"].forEach(function (ev) { v.addEventListener(ev, etat); });
      if (window.MutationObserver) new MutationObserver(construire).observe(v, { attributes: true, attributeFilter: ["poster"] });
    }
    suivre();
    /* une page qui remplace son lecteur par un neuf (les trois freins : un lecteur par frein choisi) : on suit le neuf */
    if (window.MutationObserver) new MutationObserver(function () {
      var n = cadre.querySelector(":scope > video");
      if (n && n !== v) { v = n; suivre(); construire(); }
    }).observe(cadre, { childList: true });
    D.addEventListener("click", function (ev) { if (ouvert && !(ev.target.closest && ev.target.closest(".fr-rep"))) fermer(); });
    D.addEventListener("keydown", function (ev) { if (ev.key === "Escape") fermer(); });
    construire();
  }
  /* La bulle reste dans le cadre : sous le numéro, ou au-dessus quand il est en bas. */
  function placer(bulle, cadre, cx, cy, rr) {
    var W = cadre.clientWidth, H = cadre.clientHeight, w = bulle.offsetWidth, h = bulle.offsetHeight;
    bulle.style.left = Math.max(4, Math.min(W - w - 4, cx - w / 2)) + "px";
    bulle.style.top = (cy + rr + 6 + h < H ? cy + rr + 6 : Math.max(4, cy - rr - 6 - h)) + "px";
  }
  /* L'image fixe d'un objet 3D : la couche se pose sur la partie de la figure où l'image est dessinée (object-fit). */
  function equiperO3d(fig) {
    var img = fig.querySelector("img"); if (!img || fig.querySelector(":scope > .fr-reperes")) return;
    fig.classList.add("fr-cadre");
    var couche = D.createElement("div"); couche.className = "fr-reperes"; couche.setAttribute("aria-label", "Les numéros de l'image");
    var bulle = D.createElement("p"); bulle.className = "fr-bulle"; bulle.setAttribute("role", "status"); bulle.hidden = true;
    fig.appendChild(couche); fig.appendChild(bulle);
    var aide = D.createElement("p"); aide.className = "fr-aide"; aide.hidden = true;
    aide.textContent = "👆 Touche un numéro de l'image, son nom s'affiche.";
    var apres = D.getElementById(fig.getAttribute("data-o3d-aide") || "") || fig;
    apres.parentNode.insertBefore(aide, apres.nextSibling);
    var ouvert = null, cle = "";
    function fermer() { if (ouvert) ouvert.setAttribute("aria-expanded", "false"); ouvert = null; if (!bulle.hidden) bulle.hidden = true; }
    function montrer(el, n) {
      if (ouvert === el) { fermer(); return; }
      fermer(); ouvert = el; el.setAttribute("aria-expanded", "true");
      var t = nom(fig, n); bulle.textContent = n + (t ? " — " + t : ""); bulle.hidden = false;
      var F = fig.getBoundingClientRect(), R = el.getBoundingClientRect();
      placer(bulle, fig, R.left + R.width / 2 - F.left, R.top + R.height / 2 - F.top, R.width / 2);
    }
    function caler() {
      var e = DONNEES[nomFichier(img.currentSrc || img.getAttribute("src"))], t = (e && e.taille) || [960, 676];
      var W = fig.clientWidth, H = fig.clientHeight, k = Math.min(W / t[0], H / t[1]);
      couche.style.width = (t[0] * k) + "px"; couche.style.height = (t[1] * k) + "px";
      couche.style.left = ((W - t[0] * k) / 2) + "px"; couche.style.top = ((H - t[1] * k) / 2) + "px";
      couche.style.right = couche.style.bottom = "auto";
    }
    function construire() {
      var k = nomFichier(img.currentSrc || img.getAttribute("src"));
      if (k === cle && couche.childNodes.length) { caler(); return; }
      cle = k; fermer(); couche.innerHTML = "";
      var e = DONNEES[k], t = (e && e.taille) || [960, 676];
      ((e && e.reperes) || []).forEach(function (r) {
        var b = D.createElement("button"); b.type = "button"; b.className = "fr-rep";
        b.style.left = (r[1] / t[0] * 100).toFixed(2) + "%"; b.style.top = (r[2] / t[1] * 100).toFixed(2) + "%";
        b.setAttribute("aria-expanded", "false");
        b.setAttribute("aria-label", "Repère " + r[0] + (nom(fig, r[0]) ? " : " + nom(fig, r[0]) : ""));
        b.addEventListener("click", function (ev) { ev.stopPropagation(); ev.preventDefault(); montrer(b, r[0]); });
        couche.appendChild(b);
      });
      caler(); etat();
    }
    /* la vue qu'on fait tourner : ses pastilles deviennent des boutons */
    function vivantes() {
      [].slice.call(fig.querySelectorAll(".o3d-pastille:not([data-fr])")).forEach(function (p) {
        var n = parseInt(p.textContent, 10); p.setAttribute("data-fr", "1");
        p.removeAttribute("aria-hidden"); p.setAttribute("role", "button"); p.tabIndex = 0; p.setAttribute("aria-expanded", "false");
        p.setAttribute("aria-label", "Repère " + n + (nom(fig, n) ? " : " + nom(fig, n) : ""));
        p.addEventListener("keydown", function (ev) { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); ev.stopPropagation(); montrer(p, n); } });
      });
    }
    function etat() {
      var fixe = !img.hidden; fig.classList.toggle("fr-arret", fixe);
      aide.hidden = !(fixe ? couche.childNodes.length : fig.querySelector(".o3d-pastille"));
      if (!fixe) fermer();
      vivantes();
    }
    img.addEventListener("load", construire);
    /* l'image cachée = la vue 3D ouverte ; des pastilles nouvelles = la vue vient de se monter (la bulle, elle, n'est
       pas regardée : la regarder relancerait l'état à chaque nom affiché) */
    if (window.MutationObserver) {
      new MutationObserver(etat).observe(img, { attributes: true, attributeFilter: ["hidden"] });
      new MutationObserver(function (ms) {
        for (var i = 0; i < ms.length; i++) for (var j = 0; j < ms[i].addedNodes.length; j++) {
          var a = ms[i].addedNodes[j];
          if (a.nodeType === 1 && (a.classList.contains("o3d-pastille") || (a.querySelector && a.querySelector(".o3d-pastille")))) { etat(); return; }
        }
      }).observe(fig, { childList: true, subtree: true });
    }
    /* Dans la vue qu'on tourne, les pastilles laissent passer le doigt (un glisser qui part d'un numéro tourne
       l'objet) : un toucher sans glisser, lui, se lit ici, sur la pastille sous le doigt. */
    var depart = null;
    fig.addEventListener("pointerdown", function (ev) { depart = [ev.clientX, ev.clientY]; });
    fig.addEventListener("click", function (ev) {
      if (!img.hidden || (ev.target.closest && ev.target.closest(".fr-rep"))) return;
      if (!depart || Math.abs(ev.clientX - depart[0]) + Math.abs(ev.clientY - depart[1]) > 8) { fermer(); return; }
      var vu = null, best = 1e9;   /* la pastille la plus proche du doigt (deux peuvent se chevaucher) */
      [].slice.call(fig.querySelectorAll(".o3d-pastille[data-fr]")).forEach(function (p) {
        var R = p.getBoundingClientRect(), dx = ev.clientX - (R.left + R.width / 2), dy = ev.clientY - (R.top + R.height / 2);
        var d = dx * dx + dy * dy, r = R.width / 2 + 8;
        if (R.width && d < r * r && d < best) { best = d; vu = p; }
      });
      if (vu) { ev.stopPropagation(); montrer(vu, parseInt(vu.textContent, 10)); } else fermer();
    });
    D.addEventListener("click", function (ev) { if (ouvert && !fig.contains(ev.target)) fermer(); });
    D.addEventListener("keydown", function (ev) { if (ev.key === "Escape") fermer(); });
    window.addEventListener("resize", construire);
    construire();
  }
  function tout() {
    [].slice.call(D.querySelectorAll("video")).forEach(equiper);
    [].slice.call(D.querySelectorAll("figure.o3d")).forEach(equiperO3d);
  }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", tout); else tout();
})();
