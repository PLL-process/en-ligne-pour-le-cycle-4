# -*- coding: utf-8 -*-
"""Banc de resoudre_conflits_communs.py : de vrais conflits git, dans un dépôt jetable.

Quatre cas : une fusion (`git merge main` sur la branche du lot), un rebasage (`git rebase main`), deux lots qui ont
pris le même numéro de règle d'or (refus attendu), et aucun conflit (sortie 2 attendue).
Sortie : 0 tout passe · 1 un cas échoue, nommé · 2 le banc n'a rien joué.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

OUTIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resoudre_conflits_communs.py")
ENTETE = "# 📖 JOURNAL DES DÉCISIONS\n\n| N° | Titre |\n|----|-------|\n| 1 | Première |\n\n## 01/12/2026 — Départ\n\nTexte.\n"
ok_total, ko = 0, []


def g(d, *a):
    return subprocess.run(["git", "-c", "user.name=banc", "-c", "user.email=banc@exemple", *a], cwd=d,
                          capture_output=True, text=True)


def ecrire(d, f, contenu):
    p = os.path.join(d, f); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(contenu if isinstance(contenu, str) else json.dumps(contenu, ensure_ascii=False, indent=2) + "\n")


def lire(d, f):
    return open(os.path.join(d, f), encoding="utf-8").read()


def depot(registre_main="", registre_lot=""):
    d = tempfile.mkdtemp(prefix="banc_conflits_")
    g(d, "init", "-q", "-b", "main")
    ecrire(d, "JOURNAL_DES_DECISIONS.md", ENTETE)
    ecrire(d, "nouveautes.json", {"config": {"duree_jours_defaut": 21}, "entrees": [{"titre": "a"}]})
    ecrire(d, "_outils/index_complements.json", {"_lisezmoi": ["x"], "ranges_ailleurs": [],
                                                 "acces_rapide": [{"groupe": "G1", "chemin": "p1.html", "titre": "ancien"}]})
    ecrire(d, "index.html", "v0\n")
    g(d, "add", "-A"); g(d, "commit", "-q", "-m", "base")
    g(d, "checkout", "-q", "-b", "lot")
    j = ENTETE.replace("| 1 | Première |\n", "| 1 | Première |\n" + registre_lot) + "\n## 05/12/2026 — Le lot\n\nL.\n"
    ecrire(d, "JOURNAL_DES_DECISIONS.md", j)
    ecrire(d, "nouveautes.json", {"config": {"duree_jours_defaut": 21}, "entrees": [{"titre": "lot"}, {"titre": "a"}]})
    ecrire(d, "_outils/index_complements.json", {"_lisezmoi": ["x", "xl"], "ranges_ailleurs": [],
                                                 "acces_rapide": [{"groupe": "G1", "chemin": "p1.html", "titre": "nouveau"}]})
    ecrire(d, "index.html", "lot\n")
    g(d, "add", "-A"); g(d, "commit", "-q", "-m", "le lot")
    g(d, "checkout", "-q", "main")
    j = ENTETE.replace("| 1 | Première |\n", "| 1 | Première |\n" + registre_main) + "\n## 05/12/2026 — Main\n\nM.\n"
    ecrire(d, "JOURNAL_DES_DECISIONS.md", j)
    ecrire(d, "nouveautes.json", {"config": {"duree_jours_defaut": 21}, "entrees": [{"titre": "main"}, {"titre": "a"}]})
    ecrire(d, "_outils/index_complements.json", {"_lisezmoi": ["x", "xm"], "ranges_ailleurs": [],
                                                 "acces_rapide": [{"groupe": "G1", "chemin": "p1.html", "titre": "ancien"},
                                                                  {"groupe": "G2", "chemin": "p2.html", "titre": "deux"}]})
    ecrire(d, "index.html", "main\n")
    g(d, "add", "-A"); g(d, "commit", "-q", "-m", "main avance")
    return d


def outil(d):
    r = subprocess.run([sys.executable, OUTIL, "--sans-regenerer"], cwd=d, capture_output=True, text=True)
    return r.returncode, r.stdout


def verif(nom, cond, detail=""):
    global ok_total
    if cond:
        ok_total += 1; print("  ✔ " + nom)
    else:
        ko.append(nom); print("  ✘ " + nom + (" — " + detail if detail else ""))


def attendus(d, nom):
    j = lire(d, "JOURNAL_DES_DECISIONS.md")
    verif(nom + " : journal sans marqueur", "<<<<<<<" not in j and ">>>>>>>" not in j)
    verif(nom + " : journal, l'entrée de main puis celle du lot", 0 < j.find("— Main") < j.find("— Le lot"), j[-200:])
    n = json.loads(lire(d, "nouveautes.json"))["entrees"]
    verif(nom + " : nouveautés = lot, main, a", [e["titre"] for e in n] == ["lot", "main", "a"], str(n))
    c = json.loads(lire(d, "_outils/index_complements.json"))
    verif(nom + " : _lisezmoi garde les deux ajouts", c["_lisezmoi"] == ["x", "xm", "xl"], str(c["_lisezmoi"]))
    titres = {x["groupe"]: x["titre"] for x in c["acces_rapide"]}
    verif(nom + " : accès rapide, G1 changé par le lot et G2 ajouté par main", titres == {"G1": "nouveau", "G2": "deux"}, str(titres))
    verif(nom + " : index.html engendré = la version de main", lire(d, "index.html") == "main\n")
    verif(nom + " : plus aucun fichier en conflit", not g(d, "diff", "--name-only", "--diff-filter=U").stdout.strip())


# 1. fusion
d = depot(); g(d, "checkout", "-q", "lot"); g(d, "merge", "main")
code, out = outil(d)
verif("fusion : sortie 0", code == 0, out); attendus(d, "fusion"); shutil.rmtree(d)

# 2. rebasage (le lot rejoué sur main)
d = depot(); g(d, "checkout", "-q", "lot"); g(d, "rebase", "main")
code, out = outil(d)
verif("rebasage : sortie 0", code == 0, out); attendus(d, "rebasage"); shutil.rmtree(d)

# 3. deux lots prennent le même numéro de règle d'or
d = depot(registre_main="| 2 | Celle de main |\n", registre_lot="| 2 | Celle du lot |\n"); g(d, "checkout", "-q", "lot"); g(d, "merge", "main")
code, out = outil(d)
verif("même numéro des deux côtés : refus (sortie 1), le numéro nommé", code == 1 and "numéro 2" in out, out)
shutil.rmtree(d)

# 4. rien en conflit
d = depot(); g(d, "checkout", "-q", "main")
code, out = outil(d)
verif("aucun conflit : sortie 2", code == 2, out); shutil.rmtree(d)

if not ok_total:
    print("⛔ le banc n'a rien vérifié (n°299)"); sys.exit(2)
print(("⛔ %d échec(s) : " % len(ko) + " · ".join(ko)) if ko else "✅ %d / %d" % (ok_total, ok_total))
sys.exit(1 if ko else 0)
