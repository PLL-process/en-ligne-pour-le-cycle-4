/* Règle d'or n°375 (28/11/2026) : le dépliant « 📌 Revoir le cas et le document » de chaque exercice (moteur.epingle)
   colle en haut de l'écran pendant les questions, sous la navigation du site (#navharm), dont la hauteur se mesure :
   son `top` collé plus sa hauteur, au chargement, quand la fenêtre change et quand la mission s'allume ou s'éteint
   (en mission, la navigation tient sur une ligne ; l'épinglé, lui, s'efface : chaque écran montre la ressource). */
(function(){
  var D = document, R = D.documentElement;
  if (!D.querySelector("details.epingle")) return;
  function caler(){
    var bas = 0;
    ["#navharm"].forEach(function(sel){
      var el = D.querySelector(sel); if (!el || !el.getClientRects().length) return;
      var s = getComputedStyle(el); if (s.position !== "sticky" && s.position !== "fixed") return;
      bas = Math.max(bas, (parseFloat(s.top) || 0) + el.getBoundingClientRect().height);
    });
    R.style.setProperty("--haut-epingle", Math.ceil(bas + 4) + "px");
  }
  caler();
  window.addEventListener("resize", caler);
  window.addEventListener("load", caler);
  if (typeof MutationObserver === "function") new MutationObserver(caler).observe(D.body, { attributes: true, attributeFilter: ["class"] });
  if (typeof ResizeObserver === "function") ["#navharm"].forEach(function(sel){ var el = D.querySelector(sel); if (el) new ResizeObserver(caler).observe(el); });
})();
