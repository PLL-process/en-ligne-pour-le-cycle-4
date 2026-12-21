(() => {
  'use strict';
  function installer() {
    document.querySelectorAll('input[type="number"][data-nombre-attendu]').forEach(champ => {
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
