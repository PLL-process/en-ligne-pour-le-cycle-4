# 3e C7.1 — capteur de confort scolaire (T3, New York)
Base 52e71818a25e693c080213c354521ca714ea0a18, blob vérifié.
Avant : température, curseur, LED et état verticalement empilés, valeur modeste. Après : affichage de température et voyant côte à côte, valeur agrandie, repères min/max 15 et 40 °C déjà présents dans le curseur, grande cible tactile. Seuil caché, texte guide conservé. Le voyant représente un état, non une mesure. Image de situation intacte.
29 scripts identiques à l'octet, 21 Node checks sans erreur, 403 IDs DOM uniques, contrôles identiques. JS réel exécuté sur 28/29/30/28/15/40 °C : mêmes état voyant, montée, descente, sauvegarde que l'original. Aucun changement de modèle, d'évaluations, voix, films et synthèse.
AVANT_APRES.jpg représentation documentaire, PAS une capture navigateur. Test rendu responsive/tactile réel restant (Chromium wrapper sans binaire).
