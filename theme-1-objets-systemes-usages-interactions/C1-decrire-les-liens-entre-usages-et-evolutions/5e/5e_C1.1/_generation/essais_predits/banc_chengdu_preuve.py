"""Contrôle du n°334 : relevés, publication responsable et causalité (Chengdu).
Aucun accès réseau requis. Exécuter avec Python 3."""
from pathlib import Path
import csv, statistics, json, xml.etree.ElementTree as ET
base=Path(__file__).resolve().parents[2]
read=lambda p:(base/p).read_text(encoding="utf-8")
rows={r["jour"]:float(r["pm25_ug_m3"].replace(",", ".")) for r in csv.DictReader(open(base/"releves_air_chengdu_simules.csv",encoding="utf-8"),delimiter=";") if r["heure"]=="07:00"}
pix=[rows[d] for d in ("mardi","jeudi")]
others=[v for d,v in rows.items() if d not in ("mardi","jeudi")]
a,b=statistics.mean(pix),statistics.mean(others)
checks=[]
def check(name, ok):checks.append((name,bool(ok)))
check("sept relevés à 7 h",len(rows)==7 and pix==[66.8,68.8])
check("moyennes brutes 67,8 et 27,72",abs(a-67.8)<1e-8 and abs(b-27.72)<1e-8)
check("moyennes arrondies 68 et 28 ; rapport 2,4",round(a)==68 and round(b)==28 and round(a/b,1)==2.4)
seq=read("sequence_5e_C1.1-C1.6_chengdu_air.html")
qcm=read("qcm_5e_C1.1-C1.6_chengdu.html")
source=read("_generation/q.py")
check("séquence : observation, piste, test, exactitude", all(x in seq for x in ("67,8 µg/m³","27,72","coïncidence ne prouve pas","comparer plusieurs relevés","2,4 fois")))
check("séquence : aucun verdict causal non établi", all(x not in seq for x in ("Le pic vient du passage de M.","dit le fait et sa cause","publication contient le chiffre, la cause","la valeur monte à 67 µg/m³")))
check("séquence : choix historiques conservés",all(x in seq for x in ('a5_6:"exacte, mais inacceptable"','a5_7:"acceptable, mais inutile"','a5_8:"le désigne quand même"','a5_9:"elle parle d\'un horaire, pas d\'une personne"')))
for n,t in (("QCM",qcm),("source QCM",source)):
    check(n+": alternative A et test C", "conduit la balayeuse à l'heure du pic" in t and "coïncide avec le nettoyage mécanique" in t and "hypothèse" in t)
    check(n+": information utile, pas causalité", "La troisième nomme la cause — le nettoyage" not in t and "Le pic vient du passage de M." not in t and "67 µg/m³ les mardis" not in t)
for f in ("Images/la_donnee_qui_designe.svg","Images/doc_trois_publications.svg"):
    t=read(f);r=ET.fromstring(t)
    check(f+": SVG valide",r.tag.endswith("svg"))
    check(f+": graphique/document non causal", "coïncide" in t and "Le pic vient du passage" not in t and ("68" in t or "67,8" in t))
doc=json.loads(read("documents_qcm_5e_C1.1.json"))["documents"]["doc_trois_publications"]
check("source du SVG : valeurs et coïncidence", "68" in doc["desc"] and "coïncide" in doc["desc"] and "Le pic vient du passage" not in doc["desc"])
for f in ("Synthèses/synthese_eleve_5e_C1.1-C1.6.html","Synthèses/synthese_professeur_5e_C1.1-C1.6.html","fiche_pedagogique_5e_C1.1-C1.6.md"):
    t=read(f);check(f+": l'hypothèse reste à tester", "hypothèse" in t and ("tester" in t or "essai" in t))
for n,ok in checks:print("OK" if ok else "ECHEC",n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)}")
raise SystemExit(0 if all(ok for _,ok in checks) else 1)
