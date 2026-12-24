"""Aide à deux niveaux : opt-in des exercices guidés validés, jamais les rappels de mémoire."""
from pathlib import Path
import json
import re

ICI = Path(__file__).resolve().parent
DEBUT = "<!-- aide-etiquettes : début -->"
FIN = "<!-- aide-etiquettes : fin -->"
BLOC = re.compile(re.escape(DEBUT) + ".*?" + re.escape(FIN) + r"\n?", re.S)
PLACE = "<!-- aide-etiquettes : place -->"
PATRON = re.compile(r'\bid="([^"]+)"')

def poser(texte):
    """Réinsère le même bloc autonome, y compris si l'élève ouvre une copie hors ligne."""
    texte = BLOC.sub("", BLOC.sub(PLACE, texte, count=1))      # à sa place, s'il y est déjà (24/12/2026)
    familles = {}
    for repere in PATRON.findall(texte):
        if repere.startswith('rc_') or repere in {'pv_4e_e6','ex_3e_e4','ex_3e_e5','ex_4e_e3','fa_3e_e7'}:
            if re.search(r'\bid="' + re.escape(repere) + r'"[^>]*\bdata-reserve-cdc\b', texte):
                familles[repere] = 'cdc'
        elif repere in {'bac_a','bac_c','bc_3e_rappel','bc_3e_rappel-local','bc_4e_rappel','bc_4e_rappel-feux','bc_4e_rappel-velos','bc_5e_e2','bc_5e_mots'}:
            familles[repere] = 'bac'
        elif repere in {'cu_3e_e7','cu_4e_e4','cu_5e_e1'}:
            familles[repere] = 'cas'
        elif repere in {'cm_4e_e3','cm_5e_e1'}:
            familles[repere] = 'carte'
        elif repere == 'ex_4e_e2':
            familles[repere] = 'exigence'
        elif repere == 'pv_5e_e3':
            familles[repere] = 'pieuvre'
        elif repere == 'incruste-fa-4e-jardin-conception':
            familles[repere] = 'fast'
        elif repere == 'association-organes-station':
            familles[repere] = 'organes'
        elif repere == 'classement-donnees-lampadaire':
            familles[repere] = 'donnees'
    if not familles:
        return texte.replace(PLACE, "")
    cible = "</head>" if "</head>" in texte else "<body>"
    if PLACE not in texte and texte.count(cible) != 1:
        raise ValueError("L’aide attend un </head> ou <body> unique")
    css=(ICI / "aide_progressive.css").read_text(encoding="utf-8")
    js=(ICI / "aide_progressive.js").read_text(encoding="utf-8")
    conf=json.dumps(familles, ensure_ascii=False, sort_keys=True)
    bloc=f'{DEBUT}\n<style>\n{css}</style>\n<script type="application/json" id="etq-aide-config">{conf}</script>\n<script>\n{js}</script>\n{FIN}\n'
    return texte.replace(PLACE,bloc,1) if PLACE in texte else texte.replace(cible,bloc+cible,1)
