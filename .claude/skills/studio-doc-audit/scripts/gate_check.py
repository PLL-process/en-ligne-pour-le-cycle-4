"""Verrou de publication documentaire : contrôle un rapport JSON, ne publie rien.

Usage : python gate_check.py chemin/08-audit.json
Sortie 0 = seuils et champs renseignés ; 1 = blocage ; 2 = fichier illisible.
Le script ne valide ni la réalité ni la qualité des preuves citées : la relecture
indépendante reste indispensable.
"""
import json
import sys
from pathlib import Path

CAPS = {"science":35,"pedagogie":20,"recit":15,"image":15,
        "son_accessibilite":10,"ethique_droits":5}
REQUIRED = ("preuves","alignement","prototype","image","audio","sous_titres","droits",
            "accessibilite","integration","regression")
CORE = {"preuves","alignement","prototype","image","droits","accessibilite"}

def mapping(x):
    return x if isinstance(x,dict) else {}

def nonempty(x):
    return isinstance(x,str) and bool(x.strip())

def validnum(x,maximum):
    return type(x) in (int,float) and 0 <= x <= maximum

def evaluate(report):
    p=mapping(report); reasons=[]
    scores=mapping(p.get("scores"))
    valid_scores=all(validnum(scores.get(k),v) for k,v in CAPS.items())
    total=sum(scores[k] for k in CAPS) if valid_scores else None
    if not valid_scores: reasons.append("Scores absents ou hors barème.")
    else:
        if scores["science"] < 30: reasons.append("Science < 30/35.")
        if total < 85: reasons.append("Total < 85/100.")
    issues=p.get("issues")
    if not isinstance(issues,list):
        reasons.append("Registre des anomalies absent.")
    else:
        for i,raw in enumerate(issues,1):
            x=mapping(raw)
            sev=x.get("severity"); state=x.get("status")
            if sev not in ("BLOQUANT","MAJEUR","MINEUR") or state not in ("OUVERT","CORRIGE","NON_PERTINENT"):
                reasons.append(f"Anomalie {i} : statut/gravité inconnu.");continue
            if state=="CORRIGE" and not nonempty(x.get("evidence")):
                reasons.append(f"Anomalie {i} : correction sans preuve.")
            if state=="NON_PERTINENT" and not nonempty(x.get("evidence")):
                reasons.append(f"Anomalie {i} : non-pertinence non justifiée.")
            if sev in ("BLOQUANT","MAJEUR") and state!="CORRIGE":
                reasons.append(f"Anomalie {i} : {sev} non résolu ({x.get('domain','?')}).")
    checks=mapping(p.get("checks"))
    for name in REQUIRED:
        c=mapping(checks.get(name));status=c.get("status")
        if status=="PASS" and nonempty(c.get("evidence")):continue
        if status=="NON_APPLICABLE" and name not in CORE and nonempty(c.get("evidence")):continue
        reasons.append(f"Contrôle {name} : non validé, absent ou sans preuve.")
    rev=mapping(p.get("review"))
    if rev.get("independent") is not True or not nonempty(rev.get("evidence")):
        reasons.append("Relecture indépendante non établie.")
    voice=mapping(p.get("voice"))
    if type(voice.get("changed")) is not bool:reasons.append("Statut voix non renseigné.")
    if voice.get("changed") is True and voice.get("approval") is not True:
        reasons.append("Voix modifiée sans aval explicite.")
    spent=voice.get("credits_spent");budget=voice.get("credits_approved")
    if type(spent) is not int or type(budget) is not int or spent<0 or budget<0 or spent>budget:
        reasons.append("Crédits non renseignés, hors budget ou non autorisés.")
    scope=mapping(p.get("scope"))
    if scope.get("reserved_touched") is not False:
        reasons.append("Périmètre réservé touché ou non vérifié.")
    if scope.get("media_approved") is not True:
        reasons.append("Droits et autorisations des médias non établis.")
    return {"publish":not reasons,"score":total,"reasons":reasons,
            "limit":"Verrou structurel uniquement ; ne prouve pas les faits ni un test réel."}

if __name__=="__main__":
    try:
        if len(sys.argv)!=2: raise ValueError("un rapport JSON est attendu")
        result=evaluate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError,ValueError) as e:
        print(json.dumps({"publish":False,"error":str(e)},ensure_ascii=False))
        sys.exit(2)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(0 if result["publish"] else 1)
