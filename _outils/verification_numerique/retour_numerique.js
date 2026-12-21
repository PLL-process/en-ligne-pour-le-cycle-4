(() => {
  'use strict';
  // Construire les bornes en décimal avant de comparer. 0,16 est bien
  // dans 0,15 ± 0,01, même si sa soustraction binaire dépasse 0,01.
  function reponseNumeriqueDansMarge(v, attendu, marge) {
    if (!Number.isFinite(v) || !Number.isFinite(attendu) || !Number.isFinite(marge) || marge < 0) return false;
    if (marge === 0) return v === attendu;
    const chiffres = n => {
      const [m, e = '0'] = String(n).split('e');
      return Math.max(0, (m.split('.')[1] || '').length - Number(e));
    };
    const unite = 10 ** Math.max(chiffres(attendu), chiffres(marge));
    const a = Math.round(attendu * unite), b = Math.round(marge * unite);
    if (!Number.isSafeInteger(a - b) || !Number.isSafeInteger(a + b)) {
      return Math.abs(v - attendu) <= marge;
    }
    return v >= (a - b) / unite && v <= (a + b) / unite;
  }
  window.reponseNumeriqueDansMarge = reponseNumeriqueDansMarge;

  // Le champ natif number peut supprimer la virgule selon le navigateur.
  // Pour les réponses décimales opt-in : texte, clavier décimal, lecture entière.
  function lireReponseDecimale(texte) {
    const s = texte.trim();
    if (!/^[+-]?(?:\d+(?:[.,]\d+)?|[.,]\d+)$/.test(s)) return NaN;
    const valeur = Number(s.replace(',', '.'));
    return Number.isFinite(valeur) ? valeur : NaN;
  }
  window.lireReponseDecimale = lireReponseDecimale;
  function lireValeur(champ) {
    if (champ.hasAttribute('data-nombre-decimal')) return lireReponseDecimale(champ.value);
    // Même lecture que nb() des séquences : virgule ou point, unité finale facultative.
    return champ.type === 'number' ? champ.valueAsNumber : parseFloat(champ.value.replace(',', '.'));
  }
  function installer() {
    document.querySelectorAll('input[data-nombre-groupe-auto]').forEach(champ => {
      const t=champ.closest('table');
      if(t && !t.dataset.nombreGroupe){
        t.dataset.nombreGroupe=champ.dataset.nombreGroupeAuto;
        t.dataset.nombreGroupeTitre='Vérifier mes valeurs';
      }
    });
    document.querySelectorAll('[data-nombre-groupe]').forEach(groupe => {
      const champs = [...groupe.querySelectorAll('input[data-nombre-attendu]')];
      if (!champs.length || groupe.closest('[data-evaluation-sommative]')) return;
      const zone = document.createElement('span');
      zone.className = 'verif-nombre-locale';
      const bouton = document.createElement('button');
      bouton.type = 'button';
      bouton.textContent = groupe.dataset.nombreGroupeTitre || 'Vérifier mes réponses';
      const retour = document.createElement('span');
      retour.setAttribute('role','status');
      retour.id = groupe.dataset.nombreGroupe + '-verdict-local';
      bouton.setAttribute('aria-controls', retour.id);
      champs.forEach(c => {
        c.setAttribute('aria-describedby', [c.getAttribute('aria-describedby'),retour.id].filter(Boolean).join(' '));
        c.addEventListener('input', () => { retour.textContent=''; retour.removeAttribute('data-verdict'); });
      });
      zone.append(bouton,retour);
      if (groupe.tagName === 'TABLE') {
        const ligne=(groupe.tFoot || groupe.createTFoot()).insertRow();
        ligne.className='verif-nombre-ligne';
        const cellule=ligne.insertCell();
        cellule.colSpan=Math.max(1,...[...groupe.rows].filter(r=>r!==ligne).map(r=>[...r.cells].reduce((n,c)=>n+c.colSpan,0)));
        cellule.append(zone);
      } else groupe.append(zone);
      bouton.addEventListener('click', () => {
        const seuils=groupe.dataset.nombreGroupe==='seuils-cyclone';
        const vides = champs.filter(c => !Number.isFinite(lireValeur(c)));
        const faux = champs.filter(c => Number.isFinite(lireValeur(c)) && !reponseNumeriqueDansMarge(lireValeur(c), Number(c.dataset.nombreAttendu), Number(c.dataset.nombreMarge || 0)));
        if (vides.length) {
          retour.dataset.verdict='vide';
          retour.textContent='Il reste '+vides.length+(seuils?' seuil':' valeur')+(vides.length>1?'s':'')+' à renseigner.';
        } else if (faux.length) {
          retour.dataset.verdict='revoir';
          retour.textContent='À revoir : '+faux.map(c=>c.dataset.nombreNom).filter(Boolean).join(', ')+(seuils?'. Relis le cahier des charges et conserve l’ordre des tests.':'. Compare ces valeurs à ta lecture du document ou du banc, puis réessaie.');
        } else {
          retour.dataset.verdict='juste';
          retour.textContent=seuils?'✓ Les trois seuils sont justes.':'✓ Toutes les valeurs sont justes.';
        }
      });
    });
    document.querySelectorAll('input[data-nombre-attendu]').forEach(champ => {
      if (champ.closest('[data-nombre-groupe]')) return;
      const brut = champ.getAttribute('data-nombre-attendu');
      const attendu = Number(brut);
      const marge = Number(champ.getAttribute('data-nombre-marge') || 0);
      if (!brut?.trim() || !Number.isFinite(attendu) || !Number.isFinite(marge) || marge < 0 ||
          champ.closest('[data-evaluation-sommative]')) return;
      const unite = champ.getAttribute('data-nombre-unite') || '';
      const zone = document.createElement('div');
      zone.className = 'verif-nombre-locale';
      const bouton = document.createElement('button');
      bouton.type = 'button';
      bouton.textContent = 'Vérifier ma réponse';
      const retour = document.createElement('p');
      retour.setAttribute('role','status');
      retour.id = champ.id + '-verdict-local';
      bouton.setAttribute('aria-controls', retour.id);
      const desc = champ.getAttribute('aria-describedby');
      champ.setAttribute('aria-describedby',[desc, retour.id].filter(Boolean).join(' '));
      zone.append(bouton,retour);
      (champ.closest('label') || champ).after(zone);
      champ.addEventListener('input', () => { retour.textContent=''; retour.removeAttribute('data-verdict'); });
      bouton.addEventListener('click', () => {
        const v=lireValeur(champ);
        if (champ.value.trim() === '' || !Number.isFinite(v)) {
          const format = champ.hasAttribute('data-nombre-decimal') && !!champ.value.trim();
          retour.dataset.verdict = format ? 'format' : 'vide';
          retour.textContent = format
            ? 'Saisis un seul nombre, avec une virgule ou un point si besoin. L’unité est déjà indiquée.'
            : 'Saisis un nombre, puis vérifie.';
        } else if (reponseNumeriqueDansMarge(v, attendu, marge)) {
          retour.dataset.verdict='juste';
          const n = new Intl.NumberFormat('fr-FR',{maximumFractionDigits:12}).format(v);
          retour.textContent='✓ Correct : ' + n + (unite ? ' ' + unite : '') + '.';
        } else {
          retour.dataset.verdict='revoir';
          retour.textContent='À revoir. ' + (champ.getAttribute('data-nombre-indice') || 'Relis la donnée ou le calcul demandé, puis réessaie.');
        }
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded',installer,{once:true}); else installer();
})();
