/* Animations « par scènes » — moteur commun. Source unique : _outils/animation_scenes/moteur.js, posé dans chaque
   page par _outils/animation_scenes/poser.py — ne pas le modifier dans une page.
   Le lecteur pas à pas commun (_outils/lecteur_pas_a_pas/) fait les étapes, la voix, « Regarder », le mouvement
   réduit, l'impression et le lien direct. Ce moteur lit la fiche de l'animation (JSON posé dans le bloc) et ajoute :
   · les trajets : une enveloppe qui suit une ligne brisée pendant une étape, une seule fois (pas de boucle) ;
   · les textes qui changent pendant une étape (l'adresse écrite sur l'enveloppe, un compteur) ;
   · la prédiction : l'élève choisit avant de voir ; « Regarder » s'y arrête, « Suivant » passe (banc du lecteur) ;
   · la tâche finale, montrée à la dernière étape.
   Rien ne bouge sans un geste de l'élève ; sous « moins de mouvement », chaque étape montre son image fixe. */
(function(){
  "use strict";
  if (window.AnimationScenes) return;

  function longueurs(points){
    var L = [0], i, dx, dy;
    for (i = 1; i < points.length; i++) {
      dx = points[i][0] - points[i - 1][0]; dy = points[i][1] - points[i - 1][1];
      L.push(L[i - 1] + Math.sqrt(dx * dx + dy * dy));
    }
    return L;
  }
  function point(points, L, k){
    var total = L[L.length - 1], d = Math.max(0, Math.min(1, k)) * total, i = 1, a, b, f;
    while (i < L.length - 1 && L[i] < d) i++;
    a = points[i - 1]; b = points[i];
    f = L[i] === L[i - 1] ? 0 : (d - L[i - 1]) / (L[i] - L[i - 1]);
    return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f];
  }
  function doux(k){ return k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; }   // part et arrive sans à-coup

  function AnimationScenes(bloc){
    if (!bloc || typeof LecteurPasAPas !== "function") return null;
    var fiche = bloc.querySelector('script[data-asc="fiche"]');
    if (!fiche) return null;
    var F = JSON.parse(fiche.textContent), S = F.scenes, N = S.length, lpp = null;
    function q(nom){ return bloc.querySelector('[data-asc="' + nom + '"]'); }
    var pred = q("prediction"), retour = q("retour"), tache = q("tache");
    var P = F.prediction || null, reponse = null, attente = false;

    var trajets = (F.trajets || []).map(function(t){
      var el = bloc.querySelector(t.el);
      return el ? {t: t, el: el, L: longueurs(t.points)} : null;
    }).filter(Boolean);
    var textes = (F.textes || []).map(function(t){
      var el = bloc.querySelector(t.el);
      return el ? {t: t, el: el} : null;
    }).filter(Boolean);

    // L'image d'une étape à l'instant t (secondes depuis l'entrée dans l'étape) ; fixe : l'image sans mouvement.
    function placer(n, t, fixe){
      trajets.forEach(function(tr){
        var d = tr.t, k, p, vu;
        if (d.etape !== n) return;
        if (fixe) { k = d.fixe == null ? 1 : d.fixe; vu = true; }
        else {
          k = (t - (d.depart || 0)) / (d.duree || 2);
          vu = !(d.cacheAvant && k < 0) && !(d.cacheApres && k >= 1);
          k = doux(Math.max(0, Math.min(1, k)));
        }
        p = point(d.points, tr.L, k);
        tr.el.setAttribute("transform", "translate(" + p[0].toFixed(1) + " " + p[1].toFixed(1) + ")");
        tr.el.style.opacity = vu ? "" : "0";
      });
      textes.forEach(function(tx){
        var d = tx.t, v = null, i, k;
        if (d.etape !== n) return;
        if (d.compte) {                                   // un nombre qui monte : {de, a, suffixe}, sur depart + duree
          k = fixe ? 1 : Math.max(0, Math.min(1, (t - (d.depart || 0)) / (d.duree || 2)));
          tx.el.textContent = String(Math.round(d.compte.de + (d.compte.a - d.compte.de) * k)) + (d.compte.suffixe || "");
          return;
        }
        for (i = 0; i < d.valeurs.length; i++) if (fixe || t >= d.valeurs[i][0]) v = d.valeurs[i];
        if (!v) return;
        tx.el.textContent = v[1];
        if (v[2] != null) tx.el.setAttribute("class", v[2]);
      });
    }

    function entrer(n, ancienne, auto){
      if (!auto) attente = false;
      if (n === 1) reponse = null;                        // on recommence : on prédit de nouveau
      if (pred) pred.hidden = !P || n !== P.etape;
      if (retour) {
        var r = P && n === P.etape + 1 && reponse ? P.choix[reponse] : null;
        retour.hidden = !r;
        if (r) {
          retour.className = "asc-retour " + (r.juste ? "juste" : "faux");
          retour.innerHTML = (r.juste ? "✔ " : "✘ ") + r.retour;
        }
      }
      if (tache) tache.hidden = n !== N;
    }
    if (pred) pred.querySelectorAll("[data-choix]").forEach(function(b){
      b.addEventListener("click", function(){
        reponse = b.getAttribute("data-choix");
        var reprendre = attente;
        lpp.arreter(); lpp.montrer(P.etape + 1);
        if (reprendre) lpp.regarder();
        else { var s = bloc.querySelector('[data-lpp="suiv"]'); if (s) s.focus(); }
      });
    });

    lpp = LecteurPasAPas(bloc, {
      scenes: S, voix: F.voix || undefined, onglet: F.onglet || undefined,
      avant: function(ancienne, cible, auto){
        if (P && auto && ancienne === P.etape && !reponse) {   // « Regarder » attend la prédiction
          attente = true;
          setTimeout(function(){ var b = pred && pred.querySelector("[data-choix]"); if (b) b.focus(); }, 0);
          return false;
        }
      },
      entrer: entrer,
      maj: function(dt, n, t){ placer(n, t, false); },
      fixe: function(n){ placer(n, 0, true); }
    });
    return lpp;
  }

  window.AnimationScenes = AnimationScenes;
})();
