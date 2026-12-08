"""Contrôle du modèle et de la manipulation réelle en Chromium, hors réseau."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/banc_vue.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from banc_vue import Banc

if __name__ == "__main__":
    b = Banc()
    page = ici / "atelier_coupes_composants.html"
    modele = ici / "_generation/objet_3d_composants/composants.glb"
    gltf = b.modele(modele, ["del","resistance","ldr","carte"], page, "vue-composants-3d")
    b.coupe_traverse(gltf, page, "vue-composants-3d", ["del","resistance","ldr","carte"])
    b.vue(page, "vue-composants-3d", "vue-composants-3d-volet", 4)
    sys.exit(b.fin())
