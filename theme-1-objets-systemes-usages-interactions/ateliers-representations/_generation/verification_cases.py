"""Retour local des groupes à cocher avec corrigé déterminé (Mission uniquement)."""
from pathlib import Path
import json
import re

ICI=Path(__file__).resolve().parent
NOMS=('bc_4e_e5__carac', 'cm_4e_e4__defauts', 'cm_5e_e1__donnees', 'cq_3e_e5__manques', 'cq_4e_e2__montrer', 'cq_4e_e3__regles', 'cu_3e_e6__ordre', 'cu_4e_e5__err', 'cu_5e_e2__batterie', 'fa_3e_e6__err')
DEBUT="<!-- verification-cases-mission : debut -->"
FIN="<!-- verification-cases-mission : fin -->"
BLOC=re.compile(re.escape(DEBUT)+".*?"+re.escape(FIN)+r"\n?",re.S)
PLACE="<!-- verification-cases-mission : place -->"

def poser(texte):
    t=BLOC.sub("",BLOC.sub(PLACE,texte,count=1))      # à sa place, s'il y est déjà (24/12/2026)
    ids=[n for n in NOMS if ('name="'+n+'"') in t]
    if not ids or 'id="donnees-page"' not in t:return t.replace(PLACE,"")
    cible="</head>" if "</head>" in t else "<body>"
    if PLACE not in t and t.count(cible)!=1: raise ValueError("En-tête absent ou ambigu")
    css=(ICI/"verification_cases.css").read_text(encoding="utf-8")
    js=(ICI/"verification_cases.js").read_text(encoding="utf-8")
    cfg=json.dumps(ids,ensure_ascii=False)
    bloc=f'{DEBUT}\n<style>\n{css}</style>\n<script type="application/json" id="verification-cases-mission-config">{cfg}</script>\n<script>\n{js}</script>\n{FIN}\n'
    return t.replace(PLACE,bloc,1) if PLACE in t else t.replace(cible,bloc+cible,1)
