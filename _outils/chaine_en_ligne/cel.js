/* Chaîne en ligne (règle d'or n°376, 03/12/2026) — source : _outils/chaine_en_ligne/cel.js, posée par poser.py.
   Ne pas la modifier dans une page.

   Pascal, 03/12/2026 : « adopter une seule convention, la chaîne d'énergie doit être horizontale : si on leur montre
   des chaînes horizontales, verticales, etc., à un moment ils ne sauront plus quoi faire ». Une chaîne se lit donc
   de gauche à droite partout, comme au brevet et dans les manuels, téléphone compris. Au téléphone, elle garde une
   taille lisible et son cadre défile de côté.

   Ce script prend chaque cadre `.cel` de la page (ou celui qu'un moteur lui confie) :
     · il le rend atteignable au clavier (tabindex 0, rôle « region », un nom) : on le fait défiler avec les flèches ;
     · il pose dessous une phrase, visible seulement quand la chaîne dépasse : « fais-la glisser, ou tourne ton
       téléphone » ;
     · il marque le côté où la chaîne continue (classes cel-g, cel-d : le bord s'estompe).
   API : ChaineEnLigne.suivre(cadre) ; ChaineEnLigne.montrer(cadre, x0, x1) amène la plage [x0, x1] (en px, dans le
   contenu du cadre) au milieu, en douceur sauf sous « mouvement réduit » ; ChaineEnLigne.tout(racine). */
(function(){
  "use strict";
  if (window.ChaineEnLigne) return;
  var INDICE = "⟷ La chaîne est plus large que ton écran : fais-la glisser de côté, ou tourne ton téléphone pour la voir en entier.";
  var calme = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : {matches: false};

  function suivre(f){
    if (!f || f._cel) return;
    f._cel = true;
    f.classList.add("cel");
    if (!f.hasAttribute("tabindex")) f.tabIndex = 0;
    if (!f.getAttribute("role")) f.setAttribute("role", "region");
    if (!f.getAttribute("aria-label") && !f.getAttribute("aria-labelledby"))
      f.setAttribute("aria-label", f.getAttribute("data-cel-nom") || "Le schéma des chaînes, qui défile de côté");
    var p = f.nextElementSibling;
    if (!p || !p.classList.contains("cel-indice")) {
      p = document.createElement("p"); p.className = "cel-indice"; p.textContent = INDICE;
      f.parentNode.insertBefore(p, f.nextSibling);
    }
    function maj(){
      var deborde = f.scrollWidth > f.clientWidth + 2;
      f.classList.toggle("cel-deborde", deborde);
      f.classList.toggle("cel-g", deborde && f.scrollLeft > 2);
      f.classList.toggle("cel-d", deborde && f.scrollLeft + f.clientWidth < f.scrollWidth - 2);
    }
    f.addEventListener("scroll", maj, {passive: true});
    if (window.ResizeObserver) { var ro = new ResizeObserver(maj); ro.observe(f); if (f.firstElementChild) ro.observe(f.firstElementChild); }
    else window.addEventListener("resize", maj);
    f._celMaj = maj;
    maj();
  }

  function montrer(f, x0, x1){
    if (!f || f.scrollWidth <= f.clientWidth + 2) return;
    var cible = Math.max(0, Math.min(f.scrollWidth - f.clientWidth, (x0 + x1) / 2 - f.clientWidth / 2));
    if (Math.abs(cible - f.scrollLeft) < 2) return;
    if (f.scrollTo) f.scrollTo({left: cible, behavior: calme.matches ? "auto" : "smooth"}); else f.scrollLeft = cible;
  }

  function tout(racine){ [].forEach.call((racine || document).querySelectorAll(".cel"), suivre); }

  window.ChaineEnLigne = {suivre: suivre, montrer: montrer, tout: tout, indice: INDICE};
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function(){ tout(); });
  else tout();
})();
