(() => {
  'use strict';
  function lireValeur(champ) {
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
        const faux = champs.filter(c => Number.isFinite(lireValeur(c)) && Math.abs(lireValeur(c) - Number(c.dataset.nombreAttendu)) > Number(c.dataset.nombreMarge || 0));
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
          retour.dataset.verdict='vide';
          retour.textContent='Saisis un nombre, puis vérifie.';
        } else if (Math.abs(v - attendu) <= marge) {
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
