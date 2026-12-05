// ---------------------------------------------------------------------------
// Modèle du labo « La pince qui écrase » (4e_C9.1, Bonus, défi 4) — fonctions pures, sans dessin.
// Données :
//   · capteur de force FSR 402 (Interlink Electronics) : il lit de 0,2 N à 20 N (fiche du fabricant) ; au-delà,
//     il répond le haut de sa plage, quoi qu'il arrive (supposé : sa lecture plafonne, elle ne redescend pas) ;
//   · œuf de poule : il casse à 37,4 N en moyenne, de 22,6 à 51,8 N selon l'œuf (120 œufs mesurés : « Prediction
//     of Eggshell Ultrastructure via Some Non-destructive and Destructive Measurements in Fayoumi Breed »,
//     Asian-Australasian Journal of Animal Sciences, 2015, 28(7), p. 993-998).
// Supposé (dit dans la note) : à 5 N, la mousse des mâchoires tient l'œuf sans qu'il glisse ; l'œuf de l'essai est
//   un œuf moyen, qui casse à 37 N.
// Vérification à la main : CONSIGNE = 25, force réelle 28 N → lue 20 N ; 20 < 25 est vrai : la pince serre encore.
// ---------------------------------------------------------------------------
const PINCE = { LU_MIN: 0.2, LU_MAX: 20, CASSE_MOY: 37, CASSE_MIN: 23, CASSE_MAX: 52, D_OEUF: 43 };
const forceLue = (F) => (F < PINCE.LU_MIN ? 0 : Math.min(F, PINCE.LU_MAX));
const decision = (F, consigne) => (forceLue(F) < consigne ? 'serre' : 'stop');
const casse = (F) => F >= PINCE.CASSE_MOY;
const fmtN = (v) => (Math.round(v * 10) / 10).toString().replace('.', ',');
