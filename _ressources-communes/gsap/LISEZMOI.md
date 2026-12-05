# GSAP — copie locale (audit « Ultra-premium total », 05/12/2026)

Pascal, le 05/12/2026 : « Il faudrait installer ce que préconise l'audit », puis « Installe tout automatiquement ».
L'audit préconise GSAP pour les animations des pages. Ce dossier en est la **copie locale** : une page qui s'en sert
la charge d'ici, jamais d'un CDN (règle d'or n°305 : une page ne charge rien du réseau ; elle marche aussi ouverte
depuis un fichier, le kit sur clé).

| Fichier | Ce que c'est |
|---|---|
| `gsap.min.js` | GSAP 3.15.1, le cœur seul (73 Ko), script classique : `window.gsap` |

```html
<script src="../../../../_ressources-communes/gsap/gsap.min.js"></script>   <!-- chemin relatif à la page -->
```

## Licence — à part du dépôt

GSAP **n'est pas** sous la licence du dépôt (CC BY-NC-SA 4.0) : il garde la sienne, la licence Standard « no charge »
de Webflow (https://gsap.com/standard-license) — gratuite, usage sur tout site web permis, mention de droits
d'auteur à garder en tête du fichier (elle y est). Elle n'est pas libre : Webflow peut la modifier ou y mettre fin.
C'est pourquoi le dépôt ne **dépend** pas de GSAP : le lecteur pas à pas, la vue 3D et le mode mission s'en passent
(décision du 26/11/2026). GSAP sert là où il apporte quelque chose qu'une transition CSS ne fait pas (une
chronologie de plusieurs étapes), toujours avec les principes du skill `motion-design` et sous « moins de
mouvement » (n°175 : rien ne bouge seul).

Mettre à jour : `npm pack gsap`, puis recopier `package/dist/gsap.min.js` ici et changer la version ci-dessus.
