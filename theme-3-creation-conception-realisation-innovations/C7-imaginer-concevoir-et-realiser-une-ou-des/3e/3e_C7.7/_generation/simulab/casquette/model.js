// ---------------------------------------------------------------------------
// Modèle du labo « La casquette tiendra-t-elle ? » (3e_C7.7, séance 3) — fonctions pures, sans dessin.
// Données du lot (moyens.py, imprimante à dépôt de fil) : couche de 0,2 mm, surplomb tenu sans support : 45°.
// Donnée (Prusa Research, « Modeling with 3D printing in mind ») : une buse de 0,4 mm dépose un cordon d'environ
//   0,45 mm de large ; une couche doit être posée sur une autre, l'imprimante n'imprime pas dans le vide.
// Supposé (dit dans la note) : un cordon tient s'il repose au moins à moitié sur la couche du dessous. Le calcul donne
//   alors 48° ; le lot retient 45° par prudence. Avec un très bon refroidissement, certaines machines tiennent un peu
//   plus (Prusa : de 45 à 60° selon la buse et les réglages).
// Vérification à la main : à 45°, décalage = 0,2 × tan 45° = 0,20 mm ; posé = (0,45 − 0,20) / 0,45 = 56 % : tient.
//   À 70°, décalage = 0,2 × tan 70° = 0,55 mm, plus large que le cordon (0,45 mm) : 0 % posé, il tombe.
// ---------------------------------------------------------------------------
const IMP = { COUCHE: 0.2, CORDON: 0.45, SURPLOMB_MAX: 45, MUR: 4, CASQ: 6 };
const decalageMm = (angle) => IMP.COUCHE * Math.tan(angle * Math.PI / 180);          // mm, à chaque couche
const partPosee = (angle) => clamp((IMP.CORDON - decalageMm(angle)) / IMP.CORDON);    // 0 à 1
const tient = (angle) => partPosee(angle) >= 0.5;
const angleLimite = () => Math.atan((IMP.CORDON / 2) / IMP.COUCHE) * 180 / Math.PI;   // 48,4°
const fmtMm = (v) => v.toFixed(2).replace('.', ',');
