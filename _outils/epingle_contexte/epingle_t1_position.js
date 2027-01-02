  /* L'épinglé est utile au point de réponse, pas au-dessus de la correction.
     Le réserver à la série active. Une banque de choix locale garde sa place. */
  var positionT1EnAttente = false;
  function positionT1(){
    poses.forEach(function(p){
      var qs = p.g.filter(question), der = qs[qs.length - 1];
      if (!der || p.d.hidden || !der.getClientRects().length) return;
      var entete = p.d.querySelector("summary");
      var limite = hauteur + 4 + (entete ? entete.getBoundingClientRect().height : 0);
      var fin = der.getBoundingClientRect().bottom <= limite;
      var reserve = [].some.call(p.C.querySelectorAll(".re-reserve"), function(r){
        var b = r.getBoundingClientRect();
        return r.innerText.trim() && getComputedStyle(r).position === "sticky" && b.top <= hauteur + 12 && b.bottom > hauteur;
      });
      p.d.classList.toggle("epingle-fin-t1", fin || reserve);
    });
  }
  function demanderPositionT1(){
    if (positionT1EnAttente) return;
    positionT1EnAttente = true;
    W.requestAnimationFrame(function(){
      positionT1EnAttente = false;
      positionT1();
    });
  }
