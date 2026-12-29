# Contrôle modernisation T1 — HTTPS/TLS ≠ site honnête

Avant : HTTPS veut dire que la liaison est chiffrée : personne ne peut lire en chemin ce que tu envoies.

Après : Première condition Python seulement ; 4 chaînes fictives, aucune connexion. Précisions sur TLS et authenticité du domaine. Une chaîne incomplète ne prouve rien. Le texte de la première sortie est nuancé ; les algorithmes et barèmes inchangés.

Preuves : MDN https://developer.mozilla.org/en-US/docs/Glossary/HTTPS et https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Transport_Layer_Security ; test Python natif des quatre chaînes, résultats vrai/faux/vrai/faux.

- 25 blocs scripts préexistants identiques, contrôles input, textarea, select, images, audio et vidéo identiques.
- Test pré-édition rouge : absence du document ciblé ; test post-édition vert : identifiant unique, contenus attendus, expressions contrôlées.
- HTML analysé avec lxml ; contrôles structurels uniquement, éléments natifs details/summary sans nouveau script ni dépendance. Pas de test navigateur local (Chromium système absent), ni manipulation physique. Contrôle Pages à effectuer.
- Voix, films, TP évalué, barèmes, synthèses et fichiers d’origine de ressources préservés.
