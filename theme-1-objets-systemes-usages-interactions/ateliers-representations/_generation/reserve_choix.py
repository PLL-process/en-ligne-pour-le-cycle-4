"""Insertion autonome de la réserve, limitée aux deux pilotes à menus."""
from pathlib import Path
import re

ICI = Path(__file__).resolve().parent
DEBUT = "<!-- reserve-choix : début -->"
FIN = "<!-- reserve-choix : fin -->"
BLOC = re.compile(re.escape(DEBUT) + ".*?" + re.escape(FIN) + r"\n?", re.S)

def poser(texte):
    """N'ajoute rien aux pages sans les repères exacts des exercices pilotes."""
    texte = BLOC.sub("", texte)
    if not ('id="bac_a"' in texte and 'id="bac_c"' in texte or 'id="rc_exigences_4e"' in texte):
        return texte
    bloc = DEBUT + "\n<style>\n" + (ICI / "reserve_choix.css").read_text(encoding="utf-8") + "</style>\n<script>\n"
    bloc += (ICI / "reserve_choix.js").read_text(encoding="utf-8") + "</script>\n" + FIN + "\n"
    if texte.count("</head>") != 1:
        raise ValueError("La réserve attend un </head> unique")
    return texte.replace("</head>", bloc + "</head>", 1)
