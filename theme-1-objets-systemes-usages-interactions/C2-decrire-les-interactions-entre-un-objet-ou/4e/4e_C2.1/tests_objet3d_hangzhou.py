"""Contrôle du modèle et de la manipulation réelle en Chromium, hors réseau."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/banc_vue.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from banc_vue import Banc

if __name__ == "__main__":
    b = Banc()
    page = ici / 'sequence_4e_C2_hangzhou_borne.html'
    modele = ici / "_generation/objet_3d_hangzhou/hangzhou.glb"
    b.modele(modele, ['ecran', 'lecteur', 'verrou', 'carte'], page, "vue-hangzhou-3d")
    b.vue(page, "vue-hangzhou-3d", "vue-hangzhou-3d-volet", 4)
    sys.exit(b.fin())
