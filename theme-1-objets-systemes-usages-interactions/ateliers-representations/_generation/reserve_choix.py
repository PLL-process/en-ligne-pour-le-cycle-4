"""Insertion autonome de la réserve, limitée aux exercices à menus explicitement retenus."""
from pathlib import Path
import importlib.util
import re

ICI = Path(__file__).resolve().parent
_spec_aide = importlib.util.spec_from_file_location("aide_progressive", ICI / "aide_progressive.py")
AIDE = importlib.util.module_from_spec(_spec_aide)
_spec_aide.loader.exec_module(AIDE)
_spec_cases = importlib.util.spec_from_file_location("verification_cases", ICI / "verification_cases.py")
CASES = importlib.util.module_from_spec(_spec_cases)
_spec_cases.loader.exec_module(CASES)
DEBUT = "<!-- reserve-choix : début -->"
FIN = "<!-- reserve-choix : fin -->"
# Exercices guidés du kit repérés au dépôt : ni mesures libres, ni écrits, ni évaluation.
CDC = (
    "rc_exigences_4e", "rc_exigences_3e", "rc_hangzhou_4e", "rc_shenzhen_3e",
    "rc_arrosage_4e", "rc_capteur_confort_3e", "rc_boitier_3e", "rc_station_equiper_3e",
    "rc_produire_boitier_3e", "rc_jardin_conception_4e", "rc_bac_4e",
    "rc_jardin_incomplet_4e", "rc_mat_simulation_3e", "rc_mat_protocole_3e",
    "rc_validation_4e", "rc_station_programmee_3e", "pv_4e_e6",
    "ex_4e_e3", "ex_3e_e4", "ex_3e_e5", "fa_3e_e7",
)
BAC_MENU = ('bc_5e_mots', 'bc_4e_rappel', 'bc_3e_rappel', 'bc_4e_rappel-feux', 'bc_4e_rappel-velos', 'bc_3e_rappel-local')
BLOC = re.compile(re.escape(DEBUT) + ".*?" + re.escape(FIN) + r"\n?", re.S)
#: où le bloc était : il se met à jour à sa place. Retiré puis reposé avant </head>, il passait derrière les blocs posés
#: depuis (démonstration, vérification), et toute la page semblait changée (24/12/2026)
PLACE = "<!-- reserve-choix : place -->"

def poser(texte):
    """N'ajoute rien aux pages sans les repères exacts des exercices retenus."""
    texte = BLOC.sub("", BLOC.sub(PLACE, texte, count=1))
    cdc = [f'id="{ident}"' for ident in CDC if f'id="{ident}"' in texte]
    for ident in cdc:
        texte = texte.replace(ident + ' data-reserve-cdc', ident).replace(ident, ident + ' data-reserve-cdc')
    bac = [f'id="{ident}"' for ident in BAC_MENU if f'id="{ident}"' in texte]
    for ident in bac:
        texte = texte.replace(ident + ' data-reserve-bac-menu', ident).replace(ident, ident + ' data-reserve-bac-menu')
    if not (('id="bac_a"' in texte and 'id="bac_c"' in texte) or cdc or bac or 'data-reserve-rappel-station' in texte):
        return CASES.poser(AIDE.poser(texte.replace(PLACE, "")))
    styles = (ICI / "reserve_choix.css").read_text(encoding="utf-8")
    scripts = (ICI / "reserve_choix.js").read_text(encoding="utf-8")
    if cdc:
        styles += "\n" + (ICI / "reserve_cdc_dock.css").read_text(encoding="utf-8")
        scripts += "\n" + (ICI / "reserve_cdc_dock.js").read_text(encoding="utf-8")
    bloc = DEBUT + "\n<style>\n" + styles + "</style>\n<script>\n" + scripts + "</script>\n" + FIN + "\n"
    if PLACE in texte:
        return CASES.poser(AIDE.poser(texte.replace(PLACE, bloc, 1)))
    cible = "</head>" if "</head>" in texte else "<body>"
    if texte.count(cible) != 1:
        raise ValueError("La réserve attend un </head> ou <body> unique")
    return CASES.poser(AIDE.poser(texte.replace(cible, bloc + cible, 1)))
