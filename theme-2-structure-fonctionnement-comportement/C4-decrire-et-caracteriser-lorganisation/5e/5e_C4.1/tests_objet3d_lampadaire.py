"""Contrôle du modèle, de la manipulation et des trois gestes (s'approcher, zoomer, « Interroge-moi »), en Chromium, hors réseau."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/banc_vue.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from banc_vue import Banc

if __name__ == "__main__":
    b = Banc()
    page = ici / 'sequence_5e_C4.1-C4.8_lampadaire_intelligent.html'
    # rendu réaliste : la source du modèle est _outils/objet3d/objets/lampadaire/objet.js ; la page en porte le seul exemplaire
    b.modele(None, ['panneau', 'bloc_led', 'detecteur', 'mat', 'coffret', 'batterie'], page, "vue-lampadaire-3d")
    b.vue(page, "vue-lampadaire-3d", "vue-lampadaire-3d-volet", 6)
    sys.exit(b.fin())
