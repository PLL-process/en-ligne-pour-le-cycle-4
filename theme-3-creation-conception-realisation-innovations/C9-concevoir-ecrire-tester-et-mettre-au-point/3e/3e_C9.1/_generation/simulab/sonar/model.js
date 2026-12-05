// ---------------------------------------------------------------------------
// Modèle du labo « D'où vient le nombre d ? » (3e_C9.1, TP mBot2) — fonctions pures, sans dessin.
// Tout ce qui s'affiche (dessin, bulles, phrases de la page) lit ces fonctions : rien ne peut se contredire.
//   Donnée : vitesse du son dans l'air sec à 20 °C, 343 m/s (valeur de référence des manuels de physique).
//   Supposé (dit dans la note) : l'air de la salle est à 20 °C ; à 27 °C le son va à 347 m/s, la mesure
//   change d'environ 1 %, sans effet sur la décision du robot à quelques centimètres près.
// Vérification à la main : mur à 20 cm -> aller-retour 40 cm = 0,40 m ; 0,40 / 343 = 0,001166 s = 1 166 µs ;
//   et 1 166 µs × 343 m/s ÷ 2 = 0,200 m = 20 cm.
// ---------------------------------------------------------------------------
const SON = { V: 343 };                                         // m/s, air à 20 °C
const allerRetourCm = (d) => 2 * d;                             // le son va au mur et en revient
const tempsEchoUs = (d) => Math.round((allerRetourCm(d) / 100) / SON.V * 1e6);   // microsecondes
const distanceDepuisEcho = (us) => (us / 1e6) * SON.V * 100 / 2;                  // ce que calcule le capteur
const decide = (d, seuil) => (d > 0 && d < seuil ? 'recul' : 'avance');           // le programme d'A7, cas 2 et 3
