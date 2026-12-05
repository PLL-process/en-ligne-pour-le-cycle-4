# `_outils/objet3d/` — fabriquer un objet 3D du site

Né le 05/12/2026, pour la vague des objets 3D de l'audit « Ultra-premium total »
(`docs/chantiers/SUIVI_AUDIT_ULTRA_PREMIUM.md`). Skill : `threejs-objet-3d-pedagogique`. La **vue** que l'élève fait
tourner est ailleurs, une seule pour tout le site : `_ressources-communes/objet3d/` (son `LISEZMOI.md` dit les
options : direction, pastilles, coupe). Ici, les trois outils qui **fabriquent** un objet et le **vérifient**.

| Outil | Rôle |
|---|---|
| `atelier_blender.py` | l'établi Blender : matières non métalliques aux couleurs du schéma, pièces faites de formes simples fermées (boîte, cylindre, sphère, tube), repères des pastilles, lissage, export `.glb` |
| `assembler.py` | du `.glb` aux fichiers de la page : le modèle en base64 et les deux affiches, **lus dans la figure de la page** |
| `banc_vue.py` | le banc commun : le modèle, ses copies, et la vue dans Chromium (`file://`, réseau coupé, 1 280 et 390 px, coupe, sans WebGL) |

## Un nouvel objet, en quatre gestes

1. **Le modèle** : `<lot>/_generation/objet_3d_<objet>/generer.py` n'écrit que ses pièces.
   ```python
   import sys; from pathlib import Path
   sys.path.insert(0, str(Path(__file__).resolve().parents[N] / "_outils" / "objet3d"))
   from atelier_blender import Atelier            # importe bpy (pip install bpy)
   A = Atelier({"bois": "#a0703c"})
   A.piece("bac").boite((0.6, 0.3, 0.2), (0, 0, 0.1), "bois", arrondi=0.01)
   A.repere("bac", (0, -0.15, 0.15))
   print(A.exporter(str(Path(__file__).with_name("jardin.glb"))))
   ```
   Mètres ; Z en haut ; l'avant vers −Y. Un objet minuscule (un composant) se modélise **agrandi**, et la page le dit.
2. **La figure dans la page** (le patron est dans `_ressources-communes/objet3d/LISEZMOI.md`) : feuille et amorce
   communes dans `<head>`, puis un volet `<details class="o3d-volet">` avec la figure, le bouton, l'aide et la légende
   numérotée écrite avec les mots du schéma.
3. **Les fichiers de la page** :
   `python3 _outils/objet3d/assembler.py --page <page> --figure <id> --glb <modele.glb> --titre "<objet>"`.
4. **Le banc du lot** : `<lot>/tests_objet3d_<objet>.py` appelle `Banc().modele(…)`, ajoute ce qui est propre à
   l'objet (mots du schéma, place du volet), puis `Banc().vue(…)`.

## Vérifié

Le banc commun redonne sur le vélo-cargo (5e_C3.1) les 35 résultats de son banc d'origine ; l'assembleur réécrit son
modèle octet pour octet (05/12/2026).
