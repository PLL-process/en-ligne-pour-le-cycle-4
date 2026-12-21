"""Insertion autonome de la réserve, limitée aux exercices à menus explicitement retenus."""
from pathlib import Path
import re

ICI = Path(__file__).resolve().parent
DEBUT = "<!-- reserve-choix : début -->"
FIN = "<!-- reserve-choix : fin -->"
# Exercices guidés du kit repérés au dépôt : ni mesures libres, ni écrits, ni évaluation.
CDC = (
    "rc_exigences_4e", "rc_exigences_3e", "rc_hangzhou_4e", "rc_shenzhen_3e",
    "rc_arrosage_4e", "rc_capteur_confort_3e", "rc_boitier_3e", "rc_station_equiper_3e",
    "rc_produire_boitier_3e", "rc_jardin_conception_4e", "rc_bac_4e",
    "rc_jardin_incomplet_4e", "rc_mat_simulation_3e", "rc_mat_protocole_3e",
    "rc_validation_4e", "rc_station_programmee_3e", "pv_4e_e6",
)
BLOC = re.compile(re.escape(DEBUT) + ".*?" + re.escape(FIN) + r"\n?", re.S)

def poser(texte):
    """N'ajoute rien aux pages sans les repères exacts des exercices retenus."""
    texte = BLOC.sub("", texte)
    cdc = [f'id="{ident}"' for ident in CDC if f'id="{ident}"' in texte]
    for ident in cdc:
        texte = texte.replace(ident + ' data-reserve-cdc', ident).replace(ident, ident + ' data-reserve-cdc')
    if not (('id="bac_a"' in texte and 'id="bac_c"' in texte) or cdc):
        return texte
    bloc = DEBUT + "\n<style>\n" + (ICI / "reserve_choix.css").read_text(encoding="utf-8") + "</style>\n<script>\n"
    bloc += (ICI / "reserve_choix.js").read_text(encoding="utf-8") + "</script>\n" + FIN + "\n"
    if texte.count("</head>") != 1:
        raise ValueError("La réserve attend un </head> unique")
    return texte.replace("</head>", bloc + "</head>", 1)
