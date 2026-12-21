(() => {
  'use strict';
  function installer() {
    document.querySelectorAll('[data-nombre-groupe]').forEach(groupe => {
      const champs = [...groupe.querySelectorAll('input[type="number"][data-nombre-attendu]')];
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
      zone.append(bouton,retour); groupe.append(zone);
      bouton.addEventListener('click', () => {
        const vides = champs.filter(c => !Number.isFinite(c.valueAsNumber));
        const faux = champs.filter(c => Number.isFinite(c.valueAsNumber) && Math.abs(c.valueAsNumber - Number(c.dataset.nombreAttendu)) > Number(c.dataset.nombreMarge || 0));
        if (vides.length) {
          retour.dataset.verdict='vide';
          retour.textContent='Il reste '+vides.length+' seuil'+(vides.length>1?'s':'')+' à renseigner.';
        } else if (faux.length) {
          retour.dataset.verdict='revoir';
          retour.textContent='À revoir : '+faux.map(c=>c.dataset.nombreNom).filter(Boolean).join(', ')+'. Relis le cahier des charges et conserve l’ordre des tests.';
        } else {
          retour.dataset.verdict='juste';
          retour.textContent='✓ Les trois seuils sont justes.';
        }
      });
    });
    document.querySelectorAll('input[type="number"][data-nombre-attendu]').forEach(champ => {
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
        if (champ.value.trim() === '' || !Number.isFinite(champ.valueAsNumber)) {
          retour.dataset.verdict='vide';
          retour.textContent='Saisis un nombre, puis vérifie.';
        } else if (Math.abs(champ.valueAsNumber - attendu) <= marge) {
          retour.dataset.verdict='juste';
          const n = new Intl.NumberFormat('fr-FR',{maximumFractionDigits:12}).format(champ.valueAsNumber);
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
