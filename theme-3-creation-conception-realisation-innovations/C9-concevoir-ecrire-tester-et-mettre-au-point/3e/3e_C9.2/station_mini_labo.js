(() => {
  'use strict';
  const root = document.getElementById('mini-labo-algorigramme');
  if (!root) return;
  const one = n => root.querySelector('[data-lab-' + n + ']');
  const all = n => [...root.querySelectorAll('[data-lab-' + n + ']')];
  const order = all('order'), presets = all('preset');
  const wind = one('speed'), prediction = one('prediction');
  const launch = one('launch'), step = one('step'), play = one('play');
  const status = one('live'), history = one('history');
  const light = one('indicator'), level = one('level'), output = one('outputs');
  const edges = new Map(all('edge').map(el => [el.dataset.labEdge, el]));
  const blocks = new Map(all('node').map(el => [el.dataset.labNode, el]));
  const testLabels = all('test-label'), commandLabels = all('action-label');
  const model = {
    veille: {nom:'Veille', sortie:'Écran vert · D6 fixe · buzzer muet.'},
    tempete: {nom:'Tempête tropicale', sortie:'Écran jaune · D7 pulse · buzzer muet.'},
    ouragan: {nom:'Ouragan', sortie:'Écran orange · D3 pulse · buzzer muet.'},
    majeur: {nom:'Ouragan majeur', sortie:'Écran rouge · D4 pulse · buzzer actif.'}
  };
  const seuils = {63:'tempete', 118:'ouragan', 178:'majeur'};
  const initial = [63,118,178];
  let seuilsChoisis = initial.slice();
  let restart = true, occupied = false, lecture = null, timer = null, numero = 0;
  let currentEdge = '', currentBlock = '';
  const followed = new Set();

  function dessin(fleche, bloc) {
    if (fleche) followed.add(fleche);
    currentEdge = fleche || '';
    currentBlock = bloc || '';
    const sens = { 'sens-bas': 'retour', 'sens-gauche': 'retour', 'sens-haut': 'retour' };
    edges.forEach((element, key) => {
      const repere = sens[key] || key;
      element.classList.toggle('is-followed', followed.has(repere));
      element.classList.toggle('is-current', key === currentEdge);
    });
    blocks.forEach((element, key) => element.classList.toggle('is-current', key === currentBlock));
  }
  function changeAffichage(key) {
    const sortie = model[key];
    light.dataset.level = key || 'attente';
    light.toggleAttribute('data-pulse', Boolean(key && key !== 'veille'));
    level.textContent = sortie ? sortie.nom : 'En attente';
    output.textContent = sortie ? sortie.sortie : 'Aucun ordre émis.';
  }
  function labels() {
    seuilsChoisis.forEach((v, i) => {
      order[i].value = String(v);
      testLabels[i].textContent = '≥ ' + v + ' km/h ?';
      commandLabels[i].textContent = model[seuils[v]].nom;
    });
  }
  function vitesseValide() {
    const v = wind.valueAsNumber;
    return Number.isInteger(v) && v >= 0 && v <= 250;
  }
  function commandes() {
    [wind, prediction, ...order, ...presets].forEach(e => { e.disabled = occupied; });
    launch.disabled = occupied || !vitesseValide() || !Object.hasOwn(model, prediction.value);
    launch.textContent = !restart && numero ? 'Nouvelle mesure' : 'Lancer la mesure';
    step.disabled = !occupied || timer !== null;
    play.disabled = !occupied;
    play.textContent = timer === null ? 'Jouer le tour' : 'Mettre en pause';
  }
  function dire(texte) { status.textContent = texte; }

  order.forEach((select, i) => select.addEventListener('change', () => {
    if (occupied) return;
    const j = seuilsChoisis.indexOf(Number(select.value));
    if (j === -1) return labels();
    [seuilsChoisis[i], seuilsChoisis[j]] = [seuilsChoisis[j], seuilsChoisis[i]];
    restart = true;
    labels();
    followed.clear();
    dessin('', '');
    changeAffichage('');
    prediction.value = '';
    dire('Nouvel ordre : ' + seuilsChoisis.join(', puis ') + ' km/h. Fais ton pari avant de relancer le programme.');
    commandes();
  }));
  function changerVitesse() {
    prediction.value = '';
    if (vitesseValide()) {
      dire('Pari à faire pour ' + wind.valueAsNumber + ' km/h. ' + (restart ? 'Le programme partira de Début.' : 'La boucle reprendra à la lecture A1.'));
    } else {
      dire('Saisis une vitesse entière entre 0 et 250 km/h.');
    }
    commandes();
  }
  wind.addEventListener('input', changerVitesse);
  prediction.addEventListener('change', commandes);
  presets.forEach(button => button.addEventListener('click', () => {
    wind.value = button.dataset.labPreset;
    changerVitesse();
  }));
  function arreterLecture() {
    if (timer !== null) clearInterval(timer);
    timer = null;
  }
  function lire(depuis) {
    lecture.phase = 'conversion';
    dessin(depuis, 'lecture');
    dire('Lire sur A1 : ' + lecture.brut + ' sur 1023.' + (depuis === 'retour' ? ' La boucle arrive directement à la lecture, sans repasser par Début.' : ' La carte acquiert une valeur brute.'));
  }
  launch.addEventListener('click', () => {
    if (launch.disabled) return;
    const brut = Math.round(wind.valueAsNumber * 1023 / 250);
    lecture = {
      brut,
      v: Math.round(brut * 250 / 1023),
      ordre: seuilsChoisis.slice(),
      pari: prediction.value,
      i:0,
      phase:'lecture',
      key:'',
      teste:[]
    };
    numero++;
    occupied = true;
    followed.clear();
    if (restart) {
      changeAffichage('');
      dessin('debut','debut');
      dire('Début : le programme démarre. Au pas suivant, il lira l’entrée A1.');
    } else {
      lire('retour');
    }
    restart = false;
    commandes();
  });
  function juger(fleche) {
    const i = lecture.i, limite = lecture.ordre[i], oui = lecture.v >= limite;
    lecture.teste.push(oui ? 'Oui' : 'Non');
    dessin(fleche, 'test-' + i);
    if (oui) {
      lecture.key = seuils[limite];
      lecture.phase = 'commande';
    } else if (i === 2) {
      lecture.key = 'veille';
      lecture.phase = 'commande';
    } else {
      lecture.i++;
      lecture.phase = 'decider';
    }
    dire(lecture.v + ' ≥ ' + limite + ' km/h ? ' + (oui ? 'Oui.' : 'Non.') +
      (oui ? ' La flèche de droite mène à la commande. Les tests suivants ne sont pas exécutés.' :
        i === 2 ? ' Aucun seuil n’est atteint.' : ' On descend au test suivant.'));
  }
  function ajouterHistorique() {
    const li = document.createElement('li');
    const exact = lecture.key === lecture.pari;
    li.textContent = 'Mesure ' + numero + ' · ' + lecture.v + ' km/h · ordre ' + lecture.ordre.join(' → ') +
      ' · ' + lecture.teste.join(' → ') + ' · ' + model[lecture.key].nom +
      (exact ? ' (ton pari)' : ' (prévision : ' + model[lecture.pari].nom.toLowerCase() + ')');
    history.prepend(li);
    if (history.children.length > 4) history.lastElementChild.remove();
  }
  function avancer() {
    if (!occupied || !lecture) return;
    switch (lecture.phase) {
      case 'lecture':
        lire('lecture');
        break;
      case 'conversion':
        dessin('conversion','conversion');
        dire('Convertir : ' + lecture.brut + ' sur 1023 donne ' + lecture.v + ' km/h après arrondi.');
        lecture.phase = 'decider';
        break;
      case 'decider':
        juger(lecture.i === 0 ? 'test-0' : 'non-' + (lecture.i - 1));
        break;
      case 'commande': {
        const veille = lecture.key === 'veille';
        dessin(veille ? 'non-2' : 'oui-' + lecture.i, veille ? 'cmd-veille' : 'cmd-' + lecture.i);
        changeAffichage(lecture.key);
        dire('Commander : ' + model[lecture.key].nom + '. ' + model[lecture.key].sortie);
        lecture.phase = 'sortie';
        break;
      }
      case 'sortie':
        dessin(lecture.key === 'veille' ? 'sortie-veille' : 'sortie-' + lecture.i, '');
        dire('Tu avais prévu ' + model[lecture.pari].nom.toLowerCase() + ' ; la station affiche ' +
          model[lecture.key].nom.toLowerCase() + '. ' +
          (lecture.key === lecture.pari ? 'Ta prévision correspond au trajet.' : 'Retrouve le premier seuil accepté dans l’ordre choisi.'));
        lecture.phase = 'retour';
        break;
      case 'retour':
        dessin('retour', 'lecture');
        dire('Retour vers A1. Les sorties gardent la dernière commande jusqu’à la prochaine décision. Choisis la vitesse suivante sans toucher à l’ordre pour continuer la boucle.');
        ajouterHistorique();
        occupied = false;
        prediction.value = '';
        arreterLecture();
        break;
    }
    commandes();
  }
  step.addEventListener('click', avancer);
  play.addEventListener('click', () => {
    if (timer !== null) {
      arreterLecture();
      commandes();
      return;
    }
    if (!occupied) return;
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
      // Un tour contient au plus huit pas après le lancement.
      for (let i=0; i<10 && occupied; i++) avancer();
    } else {
      timer = setInterval(() => {
        if (!panel.open || !root.getClientRects().length) {
          arreterLecture();
          commandes();
          return;
        }
        avancer();
      }, 650);
      commandes();
    }
  });
  one('reset').addEventListener('click', () => {
    arreterLecture();
    lecture = null;
    occupied = false;
    restart = true;
    numero = 0;
    seuilsChoisis = initial.slice();
    prediction.value = '';
    wind.value = 200;
    history.replaceChildren();
    followed.clear();
    dessin('', '');
    changeAffichage('');
    labels();
    dire('Banc remis à zéro. Fais ton pari pour 200 km/h.');
    commandes();
  });
  const panel = one('panel');
  panel.addEventListener('toggle', () => {
    if (!panel.open && timer !== null) {
      arreterLecture();
      commandes();
    }
  });
  const lien = () => {
    if (location.hash === '#mini-labo-algorigramme') panel.open = true;
  };
  window.addEventListener('hashchange', lien);
  lien();
  labels();
  commandes();
})();
