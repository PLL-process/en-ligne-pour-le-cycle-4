(() => {
  'use strict';
  const rep = {
    cdc: ['Relis l’exigence et repère la colonne où tu travailles.', 'Vérifie si ta proposition décrit ce qu’on observe, l’objectif à atteindre ou la marge négociable.'],
    bac: ['Lis la question de la bulle avant de choisir.', 'Distingue qui en bénéficie, ce sur quoi l’objet agit et le but recherché. Le but ne dit pas comment fabriquer l’objet.'],
    fast: ['Lis la branche de gauche à droite, du besoin vers les solutions.', 'Pose-toi la question « Comment ? ». Un verbe décrit ce qu’il faut faire ; un nom peut désigner ce qui le fait.'],
    pieuvre: ['Repère la frontière de l’objet au milieu du dessin.', 'Demande-toi si ton choix appartient à l’objet ou s’il vient de l’extérieur et interagit avec lui.'],
    cas: ['Repère d’abord ce qui se trouve dedans et ce qui reste dehors.', 'Un acteur peut demander ou recevoir quelque chose. Une action décrit un service rendu par le système.'],
    carte: ['Relis le titre de la branche qui contient la case.', 'Explique à voix basse ce que ton étiquette a en commun avec les autres éléments de cette branche.'],
    exigence: ['Repère le premier verbe de l’exigence et le service qu’il décrit.', 'Imagine comment vérifier cette exigence. Qu’observerais-tu ou mesurerais-tu sans décider à l’avance du montage ?'],
    organes: ['Suis le trajet de l’information. Qu’est-ce que cet organe fait au moment où il intervient ?', 'Le rôle de l’organe se distingue du rôle des autres éléments. Explique ce qui arrive avant et ce qui se passe après.'],
    donnees: ['Demande-toi d’où vient la valeur et à qui ou à quoi elle sert.', 'Compare une valeur lue par le programme, une valeur fixée pour le régler et un état qu’il donne à voir.']
  };
  const colonnes = {
    'critere': 'Imagine un essai : qu’observerais-tu ou mesurerais-tu, avant de parler de valeur minimale ou maximale ?',
    'niveau': 'Cherche une limite, une quantité ou une condition attendue. Si elle est chiffrée, vérifie aussi son unité.',
    'flexibilite': 'Imagine une valeur juste à côté de la cible. Est-ce permis, peu négociable ou impossible d’après l’exigence ?',
    'fonction': 'Exprime le service attendu par un verbe, sans choisir le composant qui le réalisera.',
    'designation': 'Nomme ce dont parle la ligne. Ne confonds pas son nom avec la mesure ou la limite imposée.'
  };
  const cibles = {
    organes: [
      'Quand le vent change, compare ce que fait cet organe avec ce que fait le programme de la carte. Lequel fournit une valeur et lequel l’exploite ?',
      'L’appui est-il un message pour un habitant ou un événement envoyé à la carte ? Qui est à l’origine du geste ?',
      'Entre la mesure du vent et l’ordre aux voyants, où sont comparées les valeurs aux seuils ?',
      'Si la carte modifie sa décision, que voit l’habitant ? Où cette modification lui devient-elle visible ?',
      'Qui reçoit le signal de ces éléments : la carte, ou les personnes qui doivent remarquer l’alerte ?',
      'Sans ce câble, même avec le bon programme, rien ne s’allume. Qu’est-ce qui manque au montage ?'
    ],
    donnees: [
      'Si un nuage passe, cette valeur change-t-elle sans toucher aux réglages ni à la lampe ?',
      'Quel événement se produit dans le parking avant que le programme puisse réagir ?',
      'La luminosité bouge à chaque mesure. Ce nombre sert-il à mesurer le réel ou à décider à partir de quelle valeur on change d’état ?',
      'Compare les secondes qu’il reste à attendre et la valeur de départ choisie pour chaque attente. De laquelle parle-t-on ici ?',
      'Après le calcul, qu’est-ce qu’une personne peut constater sur la lampe ?',
      'Le coffret affiche-t-il un état du système ou choisit-il les réglages qui seront utilisés ensuite ?'
    ]
  };
  const normaliser = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim().toLowerCase();
  const elt = (tag,classe,txt) => {
    const n = document.createElement(tag); if (classe) n.className=classe;
    if (txt) n.textContent=txt; return n;
  };
  function installer(root,type) {
    if (!root || !rep[type] || root.querySelector('.etq-aide-progressive')) return;
    const reserve=root.querySelector('.re-reserve,.sac-reserve,.station-assoc-reserve,.donnees-assoc-reserve');
    if (!reserve) return;
    const aide=elt('details','etq-aide-progressive');
    const niveau=elt('details','etq-aide-suite');
    const texte=elt('p','etq-aide-repere',rep[type][0]);
    const question=elt('p','etq-aide-question',rep[type][1]);
    aide.append(elt('summary','','Besoin d’un indice ?'),texte,niveau);
    niveau.append(elt('summary','','Un indice de plus'),question);
    reserve.after(aide);
    let cle='';
    function maj() {
      const cible=root.querySelector('.re-cible[aria-pressed="true"],.sac-case.vise,.station-assoc-case[aria-pressed="true"],.donnees-assoc-case[aria-pressed="true"]');
      const indice=cible?.closest('fieldset')?.id?.split('_').at(-1);
      const detail=type==='cdc' ? colonnes[normaliser(cible?.closest('td')?.dataset.col)]
        : cibles[type]?.[Number(indice)-1];
      const nom=cible?.getAttribute('aria-label')||'';
      // Toujours une méthode : l’aide ne lit ni la correction ni la valeur attendue.
      if (cle !== nom) niveau.open=false;
      cle=nom;
      question.textContent=detail || rep[type][1];
      if(aide.hidden !== reserve.hidden) aide.hidden=reserve.hidden;
    }
    const observer=new MutationObserver(maj);
    observer.observe(root,{subtree:true,attributes:true,attributeFilter:['aria-pressed','class','hidden']});
    aide.addEventListener('toggle',()=>{ if(!aide.open) niveau.open=false; });
    maj();
  }
  function lancer() {
    const cfg=document.getElementById('etq-aide-config');
    if (!cfg) return;
    const c=JSON.parse(cfg.textContent);
    function poser() { Object.entries(c).forEach(([id,type])=>installer(document.getElementById(id),type)); }
    poser();
    // Certains schémas sont montés quand leur onglet devient visible.
    window.addEventListener('load',poser,{once:true});
    document.addEventListener('click',()=>requestAnimationFrame(poser),{passive:true});
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',lancer,{once:true});else lancer();
})();
