# Boucle 6 — Finition Mission : véritable banc de liaison

Base : bf884cb7. Contrôle réel avant : l'activité 1 en Mission présentait le bouton d'affichage local ; son clic déplaçait bien l'unique banc mais le nœud conservait la classe ms-cache (hauteur 0). Le correctif écran ciblé rend le banc lisible après déplacement et le panneau de commande visible dans les écrans de questions de l'activité active. Quand l'activité devient masquée, le banc revient à son emplacement précédent. L'état et le journal natifs ne sont ni clonés ni recalculés. Aucun changement de programme, réponses, score, films, voix, TP ou données.

11 assertions DOM/CSS : scripts historiques inchangés (seul le nouveau handler de déplacement de la boucle est affiné), un seul nœud, champs et journal conservés, retour après masquage, aria-expanded, visibilité CSS locale. Contrôle Chrome après déploiement nécessaire.
