# 5e C1.5–C1.6 · Le compte du club

## Avant
Questions A0.1–3 : le banc réel, positionné avant le groupe d'exercices, portait le masque .ms-cache en parcours Mission. Aux A1.1–2, l'accès au vrai relevé n'était pas incorporé à chaque question.

## Après
Le banc réel et unique reste en place, révélé exclusivement sur les trois écrans grâce à une règle CSS locale écran. Les deux questions A1 reprennent le dock natif des relevés. Aucun état du banc n'est cloné, recréé ni corrigé. Les 3 questions gardent leur formulation.

## Pourquoi
L'élève conserve la question et ses données sous les yeux ; la lecture, puis la réponse et la correction, sont distinctes.

## Preuves
- 5 points d'accès ; 16 assertions sélecteur/DOM testées avec Linkedom (élément unique, état sélectionné conservé et trois sorties correctement masquées, deux liens du dock). Le test échoue sur l'original. Native modal, affichage visuel et sauvegarde tâche non réexécutés.
- 20 scripts anciens identiques octet pour octet ; contrôles de réponse et balises média préexistants intacts. Pas de nouvel identifiant dupliqué.
- Base Git : 4b495e0c255bfc219f2d1417fa339214466a28cd ; blob avant : 834a1d3fb463197914e3d395869bcc095d73335b.
- Contrôle structurel local et intégrité des liens relatifs ajoutés (inventaire Git), pas de rendu Chrome, impression réelle ni test en établissement.
