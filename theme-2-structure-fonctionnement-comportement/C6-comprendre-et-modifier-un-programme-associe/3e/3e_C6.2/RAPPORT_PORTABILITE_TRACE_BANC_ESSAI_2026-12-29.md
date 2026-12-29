# 3e C6.2 — lisibilité de la trace de banc d'essai (29/12/2026)

## Défaut constaté, correction

Le document de lecture illustrant la correction de l'activité 5 (trace d'un autre matin, radio et gyrophare en panne) repose sur des sélecteurs CSS `text:not([fill])`. Le SVG original, exporté directement en PNG par Inkscape, rend la plupart des caractères noirs sur le fond bleu/noir ; le contraste empêche de lire les valeurs et la correction, notamment dans un support exporté pour la classe. L'original écran est prévu avec des couleurs claires ; le défaut documenté porte sur la portabilité des rendus, non sur un échec Chrome inventé.

Correction ciblée : rendre explicites les valeurs de couleur, taille et graisse déjà prévues dans les styles CSS sur 30 éléments `text`/`tspan`. Les positions, noms, valeurs, libellés, ordre, structure, dimensions et autres attributs XML restent intacts. Le compteur, les états, messages et corrections sont rigoureusement les mêmes. L'URL d'origine est maintenue. Aucun fichier de la séquence HTML, jeu de données, schéma normalisé, voix, film, QCM, synthèse ni question n'est modifié.

## Contrôles effectués

- SVG d'origine téléchargé au commit `52e71818a25e693c080213c354521ca714ea0a18`, blob Git `669a1ae16a99586eabe99f2dcda8885af0cb0e70`. SOURCES_MEDIAS origine `5c726470d0dca775c679f5a5816b0509f57b578b`.
- Analyse XML : 44 éléments dans le même ordre, textes et tails identiques, attributs existants tous conservés, seules 63 nouvelles valeurs d'attributs présentation ajoutées. Aucun script ni HTML de page concerné.
- Export PNG par le même Inkscape à 1140 px de large avant/après ; comparaison exacte des deux rendus générée et inspectée. Licence CC0 conservée. Le navigateur Chromium local était indisponible (exécutable absent) : aucune réussite de test Chrome n'est revendiquée. Contrôle du déploiement à faire après intégration.

Note intégration : nouveau fichier de lecture trace_banc_essai_lecture_premium.svg ; ancienne URL et SVG d’origine strictement conservés, seul le lien de la séquence a changé.
