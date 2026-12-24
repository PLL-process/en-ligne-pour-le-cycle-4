"""Contrôle du modèle, de la manipulation et des trois gestes (s'approcher, zoomer, « Interroge-moi »), en Chromium, hors réseau."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/banc_vue.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from banc_vue import Banc

if __name__ == "__main__":
    b = Banc()
    page = ici / 'sequence_4e_C2_hangzhou_borne.html'
    # rendu réaliste : la source du modèle est _outils/objet3d/objets/hangzhou/objet.js ; la page en porte le seul exemplaire
    b.modele(None, ['ecran', 'lecteur', 'verrou', 'carte'], page, "vue-hangzhou-3d")
    b.vue(page, "vue-hangzhou-3d", "vue-hangzhou-3d-volet", 4)
    sys.exit(b.fin())
