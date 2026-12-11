/* Infobulle des compétences — source unique : _outils/infobulle_competences/infobulle.js (posée par poser.py).
   Règle d'or n°388 : une étiquette de compétence (5e_C4.1…) se lit en toutes lettres au survol (souris), au focus
   (clavier) et au toucher — l'attribut `title` seul ne s'affiche ni au doigt ni sur Chrome de tablette. */
(function(){
  "use strict";
  if (window.__infobulleComp) return;
  window.__infobulleComp = true;
  var src = document.getElementById("infobulle-comp-donnees");
  var DONNEES = {};
  try { DONNEES = JSON.parse(src ? src.textContent : "{}"); } catch (e) { DONNEES = {}; }
  var CODE = /^([345]e_C\d\.\d+)(?: \([^()]*\))?$/;   // « 3e_C4.2 (appui) » : la précision suit le code (n°390)
  var pop = null, ouvert = null, epingle = null, delai = null;

  function el(tag, cls, txt){ var n = document.createElement(tag); if (cls) n.className = cls; if (txt != null) n.textContent = txt; return n; }
  function ligne(etq, txt){ var p = el("p", "ib-ligne"); p.appendChild(el("span", "ib-etq", etq)); p.appendChild(document.createTextNode(txt)); return p; }

  function fabriquer(){
    pop = el("div"); pop.id = "infobulle-comp"; pop.setAttribute("role", "tooltip");
    pop.addEventListener("mouseenter", function(){ clearTimeout(delai); });
    pop.addEventListener("mouseleave", function(){ if (!epingle) cacher(); });
    document.body.appendChild(pop);
  }
  function remplir(code, d, texte){
    pop.textContent = "";
    pop.appendChild(el("p", "ib-tete", code + " · niveau " + d.n + " · thème " + d.th));
    pop.appendChild(el("p", "ib-comp", texte));
    pop.appendChild(ligne("Elle fait partie de " + d.p, d.pt));
    if (d.s && d.s.length) pop.appendChild(ligne("Domaines du socle commun", d.s.map(function(x){ return x[0] + " " + x[1]; }).join(" · ")));
    if (d.k && d.k.c && d.k.c.length) {
      var q = el("div", "ib-ligne");
      q.appendChild(el("span", "ib-etq", (d.k.l === "Connaissances" ? "Connaissances associées" : d.k.l) + " · " + d.k.e));
      var ul = el("ul", "ib-liste");
      d.k.c.forEach(function(x){ ul.appendChild(el("li", null, x.replace(/\s*;$/, ""))); });
      q.appendChild(ul); pop.appendChild(q);
    }
    pop.appendChild(el("p", "ib-aide", "Échap pour fermer."));
  }
  function placer(b){
    var r = b.getBoundingClientRect(), vw = document.documentElement.clientWidth, vh = window.innerHeight;
    pop.style.maxHeight = "none";
    var w = pop.offsetWidth, h = pop.offsetHeight;
    var x = Math.max(12, Math.min(r.left, vw - w - 12));
    var dessous = vh - r.bottom - 16, dessus = r.top - 16, y;
    // jamais par-dessus l'étiquette (le survol se perdrait) : dessous si la bulle y tient, sinon dessus, sinon le côté le plus grand, avec défilement
    if (h <= dessous) { y = r.bottom + 8; }
    else if (h <= dessus) { y = r.top - 8 - h; }
    else if (dessous >= dessus) { pop.style.maxHeight = Math.max(120, dessous) + "px"; y = r.bottom + 8; }
    else { pop.style.maxHeight = Math.max(120, dessus) + "px"; y = r.top - 8 - pop.offsetHeight; }
    pop.style.left = x + "px"; pop.style.top = Math.max(8, y) + "px";
  }
  function montrer(b){
    if (!pop) fabriquer();
    var code = b.getAttribute("data-comp"), d = DONNEES[code];
    if (!d) return;
    remplir(code, d, b.getAttribute("data-comp-texte") || d.t);
    pop.classList.add("ib-ouverte");
    ouvert = b; b.setAttribute("aria-expanded", "true"); b.setAttribute("aria-describedby", "infobulle-comp");
    placer(b);
  }
  function cacher(){
    if (!pop || !ouvert) return;
    pop.classList.remove("ib-ouverte");
    ouvert.setAttribute("aria-expanded", "false"); ouvert.removeAttribute("aria-describedby");
    ouvert = null; epingle = null;
  }

  function brancher(b){
    var mc = CODE.exec((b.textContent || "").replace(/\s+/g, " ").trim()), code = mc && mc[1];
    if (!code || !DONNEES[code] || b.hasAttribute("data-comp")) return;
    var titre = b.getAttribute("title") || "", m = /^Programme 2024 — \S+ : (.+)$/.exec(titre);
    b.setAttribute("data-comp", code);
    if (m) b.setAttribute("data-comp-texte", m[1]);
    if (!b.hasAttribute("aria-label")) b.setAttribute("aria-label", code + " : " + (m ? m[1] : DONNEES[code].t));
    b.removeAttribute("title");              // sinon deux bulles : la nôtre et celle du navigateur
    b.setAttribute("tabindex", "0"); b.setAttribute("role", "button"); b.setAttribute("aria-expanded", "false");
    b.addEventListener("mouseenter", function(){ clearTimeout(delai); if (!epingle) montrer(b); });
    b.addEventListener("mouseleave", function(){ if (!epingle) { clearTimeout(delai); delai = setTimeout(cacher, 250); } });
    b.addEventListener("focus", function(){ if (!epingle) montrer(b); });
    b.addEventListener("blur", function(){ if (!epingle) cacher(); });
    b.addEventListener("click", function(e){
      e.stopPropagation();
      if (epingle === b) { cacher(); return; }
      cacher(); montrer(b); epingle = b;
    });
    b.addEventListener("keydown", function(e){
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); b.click(); }
    });
  }
  function init(){
    [].slice.call(document.querySelectorAll(".badge.code")).forEach(brancher);
    document.addEventListener("click", function(e){ if (ouvert && !(pop && pop.contains(e.target))) cacher(); });
    document.addEventListener("keydown", function(e){ if (e.key === "Escape") cacher(); });
    window.addEventListener("scroll", function(){ if (ouvert) { if (epingle) placer(ouvert); else cacher(); } }, {passive: true});
    window.addEventListener("resize", function(){ if (ouvert) placer(ouvert); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
