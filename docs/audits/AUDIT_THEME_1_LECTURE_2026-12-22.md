# Thème 1 lu en entier — audit, corrections, liaisons séance / atelier (21-22/12/2026)

**Demande** : Pascal, avec un « prompt maître » (phases 0 à 3 : audit, corrections, fusion), puis « Corrige tout ce qu'il y a
jusqu'à la fusion ». **Lu** : 14 séquences (195 000 mots), 22 QCM (671 questions), 2 activités, les données téléchargeables,
17 pages d'accueil d'ateliers. Les ateliers eux-mêmes n'ont été lus que là où un constat le demandait.

**Méthode** : huit relecteurs délégués en lecture seule, un constat = une ligne, une preuve, un texte de remplacement ; les plus
graves revérifiés (données recalculées, sources cherchées), puis arbitrés avec les règles d'or ; chaque relecteur applique son
lot ; intégration, fusion et tests par l'orchestrateur. Skill `relecture-ligne-a-ligne`.

## Ce qui a été trouvé : 212 constats

| Lot | Constats | Les plus graves |
|---|---|---|
| 5e Chengdu, freins | 34 | valeurs d'un corrigé absentes du CSV ; formule « sous la pluie » qui prend aussi les essais en pente ; physique du frein à disque à l'envers |
| 5e données, compte du club, Shanghai | 32 | lien vers un dossier que le site ne sait pas ouvrir ; dates introuvables dans trois fichiers sur six ; domaine public « sans citer l'auteur » ; vélo électrique dont « l'utilisation pèse le plus » |
| 5e Shenzhen, 4e borne de Hangzhou | 26 | « le cyclone n'existait pas à Shenzhen » ; moyennes fausses dans une explication |
| 4e Tsinghua, cybersécurité | 29 | un calcul juste refusé par le vérificateur ; une page Bonus à moitié vide ; associations à deux bonnes réponses |
| 4e flotte de Hangzhou, 3e Pékin | 17 | une aide qui mène à la mauvaise réponse ; la moyenne présentée comme « le milieu » |
| 3e Tsinghua, Shenzhen | 40 | une clé contredite par la question suivante ; les QCM illustrés par leurs propres corrigés |
| 3e numérique et société | 26 | huit questions sur dix sans réponse dans le document fourni ; du JavaScript donné pour du Python |
| QCM et sources des ateliers | 8 | aucune clé fausse sur 210 ; trois QCM annoncés « de la 5e à la 3e » à tort |

**Appliqués : 205. Écartés ou réglés autrement : 7** — l'historique de Madininair (non vérifié) ; « seule séquence aux chiffres non
simulés » (non vérifié) ; trois déplacements de l'échauffement tableur (la n°297 le veut à la porte de l'outil : durées ajustées à
la place) ; le CHU de Brest et le HTTPS « sécurisé » (blocs retirés avec la page Bonus allégée).

**L'image qui souffle** : la famille la plus répandue, qu'aucun contrôle ne voyait. `controle_image_qui_souffle.py`, avant et
après : images de corrigé 43 → 7, réponse lue dans l'image 33 → 23, capitales dans la seule bonne réponse 3 → 0. 29 documents
neutres dessinés ; chaque QCM de séquence garde six questions sur document ou plus (n°345).

## Fusion : ce qui relie maintenant séance et atelier

Les pages restent ; l'atelier est une étape de la séance. Skill `fusion-seance-atelier`.

| Séquence | Atelier | Ajout |
|---|---|---|
| 5e_C1.1, 4e_C1.4 | aucun | rien : aucun ne répond à la question |
| 5e_C1.2 | FAST | le mot « solution » raccordé avant l'exercice |
| 5e_C1.3 | carte mentale | une seule définition de « donnée » ; « chaque branche devient un dossier » |
| 5e_C1.5 | cas d'utilisation | lien facultatif, fin de l'activité 3 |
| 5e_C2.1 | bête à cornes, pieuvre, cas d'utilisation | la pieuvre reprise en activité 4 ; liens directs |
| 5e_C3.1 | bête à cornes | du but au cahier des charges, en séance 4 |
| 4e_C1.1 | besoin, carte mentale, exigences | le besoin « plus exigeant » dit partout pareil ; cours non recollé ; lien facultatif |
| 4e_C2.1 | croquis, pieuvre, cas d'utilisation, exigences | liens directs ; renvoi aux exigences |
| 4e_C3.1 | bête à cornes | « chaque partie du besoin appelle une caractéristique » |
| 3e_C1.1 | carte mentale | lien facultatif pour commencer l'argumentaire |
| 3e_C1.5 | carte mentale | reprise au début de l'argumentaire final |
| 3e_C2.1 | cas d'utilisation | l'ordre dit pareil dans l'atelier et dans la séance |
| 3e_C3.1 | bête à cornes, cahier des charges, exigences | les familles de solutions ; l'exigence F0 et la grille |

## Reste

- **À écouter par Pascal** : 6 consignes refaites (9 fichiers posés) et 2 phrases de l'animation « Shenzhen, Sainte-Luce ».
- **À confirmer en classe** : les durées de 4e_C1.4, estimées ; la séance 4 de 5e_C3.1 (environ 65 min pour 55).
- **À concevoir** : en 5e_C3.1, l'élève lit des mesures toutes faites alors que 5e_C3.4 demande de mesurer. La page le dit.
- **Non vérifié** : l'article 226-4-1 et la garantie légale de deux ans (non relus à la source) ; les citations du Monde de 2017 ; un
  vrai téléphone ; l'impression à l'œil.
- **Rouges déjà sur `main`** : versions étayées comptées (n°31) dans cinq tests, infobulles (n°44) dans deux, le test de Shenzhen
  qui s'arrête sur des boutons masqués, `banc_ateliers.py`.
- **Autres thèmes** : `controle_image_qui_souffle.py` sort 32 à 37 questions dans le thème 2 et 17 à 24 dans le thème 3, à relire.
