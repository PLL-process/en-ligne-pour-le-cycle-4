/* ==========================================================================
   etiquettes.js — composant « étiquettes à glisser dans des creux »
   Cycle 4 — technologie.  JavaScript natif, zéro dépendance, zéro réseau.
   Licence : CC BY-NC-SA 4.0
   --------------------------------------------------------------------------
   DÉCLARATION 100 % HTML (aucun JS à écrire pour un exercice) :

   <section class="etq-exercice" data-etq-exercice id="velo-chaine"
            data-etq-regle="On nomme un bloc par ce qu'il FAIT."
            data-etq-piege="Écrire « moteur » dans le bloc C.">
     <div class="etq-reserve" data-etq-reserve>
       <button class="etq-etiquette" data-etq-id="alimenter">ALIMENTER</button>
       <button class="etq-etiquette" data-etq-id="moteur"
               data-etq-pourquoi-pas="« moteur » est un composant, pas une fonction.">moteur</button>
     </div>
     <ul class="etq-lignes">
       <li class="etq-ligne">
         <span class="etq-ligne-nom">Bloc A</span>
         <div class="etq-creux"
              data-etq-creux="A"
              data-etq-reponse="alimenter"
              data-etq-contexte="Bloc A, batterie"
              data-etq-justification="La batterie fournit l'énergie de départ."
              data-etq-exclus="moteur: ce n'est pas un verbe."></div>
       </li>
     </ul>
   </section>

   Attributs reconnus
   ------------------
   data-etq-exercice        (obligatoire) marque le conteneur. Donne-lui un id.
   data-etq-reserve         (obligatoire) le bac d'étiquettes de départ.
   data-etq-id              (obligatoire) identifiant court de l'étiquette.
   data-etq-creux           (obligatoire) identifiant court du creux.
   data-etq-reponse         (obligatoire) le data-etq-id attendu dans ce creux.
   data-etq-contexte        texte lu par le lecteur d'écran (« Bloc C, moteur »).
                            À défaut : le texte de .etq-ligne-nom.
   data-etq-justification   POURQUOI cette étiquette-là (correction exhaustive).
   data-etq-exclus          POURQUOI PAS les autres, pour CE creux.
                            Format : "id: raison | id: raison".
                            Absent → la correction le déduit toute seule.
   data-etq-pourquoi-pas    sur une étiquette intruse (qui n'a aucun creux) :
                            pourquoi elle ne va nulle part.
   data-etq-regle           sur l'exercice : la règle générale, en tête de
                            correction.
   data-etq-piege           sur l'exercice : le piège fréquent, en fin de
                            correction.
   data-etq-aide="non"      masque le petit mode d'emploi des trois gestes.
   data-etq-memoire="non"   désactive la sauvegarde localStorage.

   Les trois gestes (glisser / toucher-puis-toucher / clavier) passent tous
   par la SEULE fonction placer().
   ========================================================================== */

(function () {
  'use strict';

  var SEUIL = 6;              /* px : au-delà, c'est un glisser, pas un tap */
  var annonceur = null;       /* région aria-live unique pour la page       */
  var main = null;            /* étiquette « en main » (clavier ou toucher) */
  var glisse = null;          /* état du glisser en cours                   */
  var clicIgnore = false;     /* le clic qui suit un vrai glisser est ignoré */

  /* ---------------------------------------------------------------- outils */

  function texte(el) { return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; }

  function exerciceDe(el) { return el ? el.closest('[data-etq-exercice]') : null; }

  function reserveDe(el) {
    var ex = exerciceDe(el);
    return ex ? ex.querySelector('[data-etq-reserve]') : null;
  }

  function etiquettesDe(ex) {
    return Array.prototype.slice.call(ex.querySelectorAll('[data-etq-id]'));
  }

  function creuxDe(ex) {
    return Array.prototype.slice.call(ex.querySelectorAll('[data-etq-creux]'));
  }

  function etiquetteParId(ex, id) {
    return ex.querySelector('[data-etq-id="' + id + '"]');
  }

  function dire(txt) {
    if (!annonceur) return;
    /* on vide d'abord : deux annonces identiques doivent être relues */
    annonceur.textContent = '';
    window.setTimeout(function () { annonceur.textContent = txt; }, 20);
  }

  function nomCreux(creux) {
    return creux.getAttribute('data-etq-contexte') ||
           texte(creux.parentElement && creux.parentElement.querySelector('.etq-ligne-nom')) ||
           ('emplacement ' + creux.getAttribute('data-etq-creux'));
  }

  /* ------------------------------------------------------- étiquette : état */

  function majEtiquette(etiq) {
    var dansCreux = !!etiq.closest('[data-etq-creux]');
    /* Une étiquette posée n'est plus un point d'arrêt du clavier : c'est le
       creux qui porte l'information et l'action (pas de bouton imbriqué dans
       un élément role="button"). */
    if (dansCreux) {
      etiq.setAttribute('tabindex', '-1');
      etiq.setAttribute('aria-hidden', 'true');
    } else {
      etiq.removeAttribute('tabindex');
      etiq.removeAttribute('aria-hidden');
    }
  }

  function majCreux(creux) {
    var etiq = creux.querySelector('[data-etq-id]');
    var vide = creux.querySelector('.etq-creux-vide');
    if (!etiq && !vide) {
      vide = document.createElement('span');
      vide.className = 'etq-creux-vide';
      vide.setAttribute('aria-hidden', 'true');
      vide.textContent = '…';
      creux.appendChild(vide);
    } else if (etiq && vide) {
      vide.parentNode.removeChild(vide);
    }
    creux.setAttribute('aria-label',
      nomCreux(creux) + '. ' +
      (etiq ? 'Contient : ' + texte(etiq) + '.' : 'Emplacement vide.') +
      (creux.getAttribute('data-etq-verdict') || ''));
  }

  function majReserve(ex) {
    var r = ex.querySelector('[data-etq-reserve]');
    if (!r) return;
    r.setAttribute('data-etq-vide', r.querySelector('[data-etq-id]') ? 'false' : 'true');
  }

  /* --------------------------------------------- POINT DE PASSAGE UNIQUE */
  /* placer(etiq, creux) : creux === null  →  retour à la réserve.
     Les trois gestes n'appellent que cette fonction.                      */

  function placer(etiq, creux, options) {
    if (!etiq) return;
    options = options || {};
    var ex = exerciceDe(etiq) || exerciceDe(creux);
    if (!ex) return;

    var ancien = etiq.closest('[data-etq-creux]');
    var message;

    if (creux) {
      /* un creux ne contient qu'une étiquette : l'occupant rentre au bac */
      var occupant = creux.querySelector('[data-etq-id]');
      if (occupant && occupant !== etiq) {
        reserveDe(ex).appendChild(occupant);
        majEtiquette(occupant);
      }
      creux.appendChild(etiq);
      message = texte(etiq) + ' placé dans ' + nomCreux(creux) + '.';
    } else {
      reserveDe(ex).appendChild(etiq);
      message = texte(etiq) + ' est revenu dans la réserve.';
    }

    majEtiquette(etiq);
    if (ancien && ancien !== creux) majCreux(ancien);
    if (creux) majCreux(creux);
    majReserve(ex);
    effacerVerdicts(ex);
    lacher();
    enregistrer(ex);

    if (options.focus) (creux || etiq).focus({ preventScroll: true });
    if (options.silence !== true) dire(message);
  }

  /* --------------------------------------------------- prendre / relâcher */

  function prendre(etiq) {
    lacher();
    main = etiq;
    etiq.setAttribute('data-etq-main', 'true');
    creuxDe(exerciceDe(etiq)).forEach(function (c) {
      c.setAttribute('data-etq-cible', 'true');
    });
    dire(texte(etiq) + ' en main. Touche un emplacement pour le poser, ou Échap pour abandonner.');
  }

  function lacher() {
    if (main) main.removeAttribute('data-etq-main');
    main = null;
    Array.prototype.forEach.call(
      document.querySelectorAll('[data-etq-cible],[data-etq-survol]'),
      function (c) {
        c.removeAttribute('data-etq-cible');
        c.removeAttribute('data-etq-survol');
      });
  }

  /* ------------------------------------------------------- 1. LE GLISSER */

  document.addEventListener('pointerdown', function (e) {
    var etiq = e.target.closest ? e.target.closest('[data-etq-id]') : null;
    if (!etiq || !exerciceDe(etiq) || (e.button && e.button > 0)) return;
    var r = etiq.getBoundingClientRect();
    glisse = {
      etiq: etiq,
      x0: e.clientX, y0: e.clientY,
      dx: e.clientX - r.left, dy: e.clientY - r.top,
      w: r.width, h: r.height,
      bouge: false
    };
    if (etiq.setPointerCapture) {
      try { etiq.setPointerCapture(e.pointerId); } catch (err) { /* ignoré */ }
    }
  });

  document.addEventListener('pointermove', function (e) {
    if (!glisse) return;
    var etiq = glisse.etiq;

    if (!glisse.bouge) {
      if (Math.abs(e.clientX - glisse.x0) < SEUIL &&
          Math.abs(e.clientY - glisse.y0) < SEUIL) return;   /* encore un tap */
      glisse.bouge = true;
      if (main && main !== etiq) lacher();
      etiq.classList.add('etq-vole');
      etiq.style.width = glisse.w + 'px';
      etiq.style.height = glisse.h + 'px';
      creuxDe(exerciceDe(etiq)).forEach(function (c) {
        c.setAttribute('data-etq-cible', 'true');
      });
    }

    etiq.style.left = (e.clientX - glisse.dx) + 'px';
    etiq.style.top = (e.clientY - glisse.dy) + 'px';

    var sous = document.elementFromPoint(e.clientX, e.clientY);
    var cible = sous && sous.closest ? sous.closest('[data-etq-creux]') : null;
    Array.prototype.forEach.call(document.querySelectorAll('[data-etq-survol]'),
      function (c) { if (c !== cible) c.removeAttribute('data-etq-survol'); });
    if (cible) cible.setAttribute('data-etq-survol', 'true');
  });

  function finGlisser(e, annule) {
    if (!glisse) return;
    var etiq = glisse.etiq, bouge = glisse.bouge;
    glisse = null;
    etiq.classList.remove('etq-vole');
    etiq.style.cssText = '';

    if (!bouge) {                       /* c'était un tap → geste n°2 */
      tapSur(etiq);
      return;
    }
    /* un vrai glisser produit aussi un clic : il ne doit pas être rejoué */
    clicIgnore = true;
    window.setTimeout(function () { clicIgnore = false; }, 350);
    if (annule) { lacher(); return; }
    var sous = document.elementFromPoint(e.clientX, e.clientY);
    var cible = sous && sous.closest ? sous.closest('[data-etq-creux]') : null;
    if (cible && exerciceDe(cible) === exerciceDe(etiq)) placer(etiq, cible);
    else { lacher(); dire(texte(etiq) + ' relâché hors d\'un emplacement.'); }
  }

  document.addEventListener('pointerup', function (e) { finGlisser(e, false); });
  document.addEventListener('pointercancel', function (e) { finGlisser(e, true); });

  /* --------------------------------- 2. TOUCHER-PUIS-TOUCHER (WCAG 2.5.7) */
  /* Ce n'est pas un mode dégradé : c'est une façon de faire à part entière. */

  function tapSur(etiq) {
    var creux = etiq.closest('[data-etq-creux]');
    if (main === etiq) { lacher(); dire(texte(etiq) + ' relâché.'); return; }
    if (main && creux) { placer(main, creux); return; }   /* échange */
    if (creux) {                                          /* reprise */
      placer(etiq, null, { silence: true });
      prendre(etiq);
      return;
    }
    prendre(etiq);
  }

  document.addEventListener('click', function (e) {
    if (!e.target.closest) return;
    if (clicIgnore) { clicIgnore = false; return; }
    var creux = e.target.closest('[data-etq-creux]');

    if (creux && exerciceDe(creux)) {
      if (main) { placer(main, creux); return; }
      var dedans = creux.querySelector('[data-etq-id]');
      if (dedans) {                                       /* reprise au doigt */
        placer(dedans, null, { silence: true });
        prendre(dedans);
      } else {
        dire('Emplacement vide. Touche d\'abord une étiquette.');
      }
      return;
    }
    /* un clic dans le vide relâche : on ne piège jamais l'élève */
    if (main && !e.target.closest('[data-etq-id]')) {
      lacher();
      dire('Étiquette relâchée.');
    }
  });

  /* ------------------------------------------------------- 3. LE CLAVIER */

  document.addEventListener('keydown', function (e) {
    if (!e.target.closest) return;
    var etiq = e.target.closest('[data-etq-id]');
    var creux = e.target.closest('[data-etq-creux]');

    if (e.key === 'Escape' && main) {
      e.preventDefault();
      var m = main;
      lacher();
      dire(texte(m) + ' libéré. Rien n\'a été placé.');
      return;
    }

    var valide = (e.key === 'Enter' || e.key === ' ' || e.key === 'Spacebar');
    if (!valide) return;

    if (creux && exerciceDe(creux)) {
      e.preventDefault();
      if (main) { placer(main, creux, { focus: true }); return; }
      var dedans = creux.querySelector('[data-etq-id]');
      if (dedans) {
        placer(dedans, null, { silence: true });
        prendre(dedans);
        dedans.focus({ preventScroll: true });
      } else {
        dire('Emplacement vide. Choisis d\'abord une étiquette avec Entrée.');
      }
      return;
    }
    if (etiq && exerciceDe(etiq) && !creux) {
      e.preventDefault();
      if (main === etiq) { lacher(); dire(texte(etiq) + ' relâché.'); }
      else prendre(etiq);
    }
  });

  /* =================================================== MÉMOIRE (hors réseau) */

  function cle(ex) {
    var page = (location.pathname || 'page').split('/').pop() || 'page';
    return 'etq:' + page + ':' + (ex.id || ex.getAttribute('data-etq-exercice') || 'ex');
  }

  function enregistrer(ex) {
    if (ex.getAttribute('data-etq-memoire') === 'non') return;
    try {
      var etat = {};
      creuxDe(ex).forEach(function (c) {
        var et = c.querySelector('[data-etq-id]');
        if (et) etat[c.getAttribute('data-etq-creux')] = et.getAttribute('data-etq-id');
      });
      window.localStorage.setItem(cle(ex), JSON.stringify(etat));
    } catch (err) { /* navigation privée, quota : on continue sans mémoire */ }
  }

  function restaurer(ex) {
    if (ex.getAttribute('data-etq-memoire') === 'non') return;
    var etat;
    try { etat = JSON.parse(window.localStorage.getItem(cle(ex)) || '{}'); }
    catch (err) { return; }
    creuxDe(ex).forEach(function (c) {
      var id = etat[c.getAttribute('data-etq-creux')];
      if (!id) return;
      var et = etiquetteParId(ex, id);
      if (et) placer(et, c, { silence: true });
    });
  }

  function oublier(ex) {
    try { window.localStorage.removeItem(cle(ex)); } catch (err) { /* rien */ }
  }

  /* ======================================================== CORRECTION */

  function effacerVerdicts(ex) {
    Array.prototype.forEach.call(ex.querySelectorAll('.etq-ligne'), function (l) {
      l.removeAttribute('data-etq-etat');
      var v = l.querySelector('.etq-verdict');
      if (v) v.textContent = '';
    });
    creuxDe(ex).forEach(function (c) { c.removeAttribute('data-etq-verdict'); });
  }

  function verdicts(ex) {
    var bons = 0, total = 0;
    creuxDe(ex).forEach(function (c) {
      total++;
      var ligne = c.closest('.etq-ligne');
      var pose = c.querySelector('[data-etq-id]');
      var id = pose ? pose.getAttribute('data-etq-id') : null;
      var ok = id && id === c.getAttribute('data-etq-reponse');
      if (ok) bons++;
      if (ligne) {
        ligne.setAttribute('data-etq-etat', !id ? 'vide' : (ok ? 'ok' : 'ko'));
        var v = ligne.querySelector('.etq-verdict');
        if (v) v.textContent = !id ? '' : (ok ? '✔' : '✘');
      }
      c.setAttribute('data-etq-verdict',
        !id ? ' Réponse manquante.' : (ok ? ' Réponse juste.' : ' Réponse fausse.'));
      majCreux(c);
    });
    return { bons: bons, total: total };
  }

  /* « pourquoi pas les autres » : lu dans data-etq-exclus, sinon déduit */
  function exclusions(ex, creux) {
    var brut = creux.getAttribute('data-etq-exclus');
    var liste = [];
    if (brut) {
      brut.split('|').forEach(function (morceau) {
        var i = morceau.indexOf(':');
        if (i < 0) return;
        var id = morceau.slice(0, i).trim();
        var et = etiquetteParId(ex, id);
        liste.push({ nom: et ? texte(et) : id, raison: morceau.slice(i + 1).trim() });
      });
      return liste;
    }
    /* déduction automatique : chaque autre étiquette appartient ailleurs */
    var bonne = creux.getAttribute('data-etq-reponse');
    etiquettesDe(ex).forEach(function (et) {
      var id = et.getAttribute('data-etq-id');
      if (id === bonne) return;
      var sien = ex.querySelector('[data-etq-reponse="' + id + '"]');
      if (sien) {
        liste.push({ nom: texte(et), raison: 'sa place est ' + nomCreux(sien) + '.' });
      } else {
        liste.push({
          nom: texte(et),
          raison: et.getAttribute('data-etq-pourquoi-pas') ||
                  'cette étiquette ne convient à aucun emplacement.'
        });
      }
    });
    return liste;
  }

  function construireCorrection(ex) {
    var det = document.createElement('details');
    det.className = 'etq-correction';
    det.setAttribute('data-etq-correction', '');

    var sum = document.createElement('summary');
    sum.textContent = 'Correction détaillée';
    det.appendChild(sum);

    var corps = document.createElement('div');
    corps.className = 'etq-corps';
    det.appendChild(corps);

    var regle = ex.getAttribute('data-etq-regle');
    if (regle) {
      var p = document.createElement('p');
      p.innerHTML = '<strong>La règle :</strong> ' + regle;
      corps.appendChild(p);
    }

    var modele = ex.querySelector('[data-etq-note]');
    if (modele) {
      var bloc = document.createElement('div');
      bloc.innerHTML = modele.innerHTML;
      corps.appendChild(bloc);
      modele.parentNode.removeChild(modele);
    }

    var dl = document.createElement('dl');
    creuxDe(ex).forEach(function (c) {
      var bonne = etiquetteParId(ex, c.getAttribute('data-etq-reponse'));
      var dt = document.createElement('dt');
      dt.textContent = nomCreux(c) + ' → ' + (bonne ? texte(bonne) : c.getAttribute('data-etq-reponse'));
      dl.appendChild(dt);

      var dd = document.createElement('dd');
      dd.innerHTML = '<strong>Pourquoi celle-là :</strong> ' +
        (c.getAttribute('data-etq-justification') || 'c\'est la réponse attendue.');
      dl.appendChild(dd);

      var autres = exclusions(ex, c);
      if (autres.length) {
        var dd2 = document.createElement('dd');
        dd2.className = 'etq-exclus';
        var html = '<strong>Pourquoi pas les autres :</strong><ul>';
        autres.forEach(function (a) {
          html += '<li><em>' + a.nom + '</em> : ' + a.raison + '</li>';
        });
        dd2.innerHTML = html + '</ul>';
        dl.appendChild(dd2);
      }
    });
    corps.appendChild(dl);

    var piege = ex.getAttribute('data-etq-piege');
    if (piege) {
      var pp = document.createElement('p');
      pp.className = 'etq-piege';
      pp.innerHTML = '<strong>Piège fréquent :</strong> ' + piege;
      corps.appendChild(pp);
    }
    return det;
  }

  /* ==================================================== LISTE D'IMPRESSION */

  function construireListeImpression(ex) {
    var bloc = document.createElement('div');
    bloc.className = 'etq-liste-impression';
    bloc.setAttribute('aria-hidden', 'true');
    var html = '<p>Étiquettes à recopier dans les bonnes lignes :</p><ul>';
    etiquettesDe(ex).forEach(function (et) {
      html += '<li>' + texte(et) + '</li>';
    });
    bloc.innerHTML = html + '</ul>';
    return bloc;
  }

  /* ============================================================ DÉMARRAGE */

  function aide() {
    var p = document.createElement('p');
    p.className = 'etq-aide';
    p.innerHTML =
      'Trois façons de faire, au choix :<br>' +
      '• <strong>glisser</strong> l\'étiquette jusqu\'au trait ;<br>' +
      '• <strong>toucher l\'étiquette, puis toucher le trait</strong> ;<br>' +
      '• au clavier : <strong>Tab</strong> pour circuler, <strong>Entrée</strong> pour prendre puis poser, <strong>Échap</strong> pour libérer.';
    return p;
  }

  function initialiser(ex, n) {
    if (ex.getAttribute('data-etq-pret') === 'true') return;
    ex.setAttribute('data-etq-pret', 'true');
    if (!ex.id) ex.id = 'etq-exercice-' + (n + 1);

    etiquettesDe(ex).forEach(function (et) {
      if (et.tagName === 'BUTTON' && !et.getAttribute('type')) et.setAttribute('type', 'button');
      et.classList.add('etq-etiquette');
      majEtiquette(et);
    });

    creuxDe(ex).forEach(function (c) {
      c.classList.add('etq-creux');
      c.setAttribute('role', 'button');
      if (!c.hasAttribute('tabindex')) c.setAttribute('tabindex', '0');
      var ligne = c.closest('.etq-ligne');
      if (ligne && !ligne.querySelector('.etq-verdict')) {
        var v = document.createElement('span');
        v.className = 'etq-verdict';
        v.setAttribute('aria-hidden', 'true');
        ligne.appendChild(v);
      }
      majCreux(c);
    });

    var reserve = ex.querySelector('[data-etq-reserve]');
    if (reserve) {
      reserve.classList.add('etq-reserve');
      if (!reserve.getAttribute('role')) reserve.setAttribute('role', 'group');
      if (!reserve.getAttribute('aria-label')) reserve.setAttribute('aria-label', 'Étiquettes à placer');
      if (ex.getAttribute('data-etq-aide') !== 'non') {
        reserve.parentNode.insertBefore(aide(), reserve);
      }
      reserve.parentNode.insertBefore(construireListeImpression(ex), reserve);
    }
    majReserve(ex);

    /* barre d'actions : un bouton de correction PAR exercice */
    var actions = ex.querySelector('[data-etq-actions]') || document.createElement('div');
    actions.classList.add('etq-actions');
    if (!actions.parentNode) ex.appendChild(actions);

    var correction = construireCorrection(ex);
    ex.appendChild(correction);

    var bCorr = document.createElement('button');
    bCorr.type = 'button';
    bCorr.className = 'etq-btn etq-btn--plein';
    bCorr.textContent = 'Voir la correction';
    bCorr.setAttribute('data-etq-bouton', 'correction');
    bCorr.setAttribute('aria-expanded', 'false');
    bCorr.addEventListener('click', function () {
      var r = verdicts(ex);
      correction.open = true;
      bCorr.setAttribute('aria-expanded', 'true');
      dire(r.bons + ' réponse' + (r.bons > 1 ? 's' : '') + ' juste' + (r.bons > 1 ? 's' : '') +
           ' sur ' + r.total + '. La correction détaillée est ouverte.');
      correction.querySelector('summary').focus({ preventScroll: true });
    });
    actions.appendChild(bCorr);

    var bRaz = document.createElement('button');
    bRaz.type = 'button';
    bRaz.className = 'etq-btn';
    bRaz.textContent = 'Tout effacer';
    bRaz.setAttribute('data-etq-bouton', 'effacer');
    bRaz.addEventListener('click', function () {
      creuxDe(ex).forEach(function (c) {
        var et = c.querySelector('[data-etq-id]');
        if (et) placer(et, null, { silence: true });
      });
      effacerVerdicts(ex);
      creuxDe(ex).forEach(majCreux);
      correction.open = false;
      bCorr.setAttribute('aria-expanded', 'false');
      oublier(ex);
      lacher();
      dire('Exercice remis à zéro. Toutes les étiquettes sont revenues dans la réserve.');
    });
    actions.appendChild(bRaz);

    correction.querySelector('summary').setAttribute('tabindex', '0');
    restaurer(ex);
    effacerVerdicts(ex);
    creuxDe(ex).forEach(majCreux);
  }

  function demarrer() {
    if (!annonceur) {
      annonceur = document.getElementById('etq-annonce');
      if (!annonceur) {
        annonceur = document.createElement('p');
        annonceur.id = 'etq-annonce';
        annonceur.className = 'etq-sr';
        annonceur.setAttribute('aria-live', 'polite');
        annonceur.setAttribute('role', 'status');
        document.body.appendChild(annonceur);
      }
    }
    Array.prototype.forEach.call(
      document.querySelectorAll('[data-etq-exercice]'), initialiser);
  }

  /* les <details> fermés restent repliés à l'impression : on les ouvre */
  var memo = null;
  function avantImpression() {
    if (memo) return;
    var l = Array.prototype.slice.call(document.querySelectorAll('[data-etq-correction]'));
    memo = l.map(function (d) { return d.open; });
    l.forEach(function (d) { d.open = true; });
  }
  function apresImpression() {
    if (!memo) return;
    Array.prototype.forEach.call(document.querySelectorAll('[data-etq-correction]'),
      function (d, i) { d.open = memo[i]; });
    memo = null;
  }
  window.addEventListener('beforeprint', avantImpression);
  window.addEventListener('afterprint', apresImpression);
  if (window.matchMedia) {
    var mm = window.matchMedia('print');
    if (mm.addEventListener) {
      mm.addEventListener('change', function (ev) {
        ev.matches ? avantImpression() : apresImpression();
      });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', demarrer);
  } else {
    demarrer();
  }

  /* une séquence qui injecte des exercices après coup peut rappeler ceci */
  window.Etiquettes = { demarrer: demarrer };
}());
