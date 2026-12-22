#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Règle d'or n°394 — dans la correction d'une activité, chaque question à choix a sa réponse ET sa raison.

Relevé du 22/12/2026 : sur 1 790 questions à choix, 823 bonnes réponses n'étaient pas dites dans la correction. L'élève
lisait des explications, sans retrouver sa question.

DONNÉE — `_outils/demonstration/raisons/<nom de la page>.json` : {"page": chemin, "questions": [{"id", "question", "reponse",
"pourquoi", "affiche" (facultatif : la question, plus courte)}]}. `id` est celui du champ (fieldset, select) ; `question` et `reponse` sont relevées dans la page par
`banc_questions.mjs`, qui vérifie aussi que la réponse écrite est bien celle que la page attend.

POSE — un bloc « Les réponses, une par une, et pourquoi », en tête de la correction qui suit la question :
    <!-- questions-394 « id du premier champ » : début … -->  …  <!-- questions-394 « … » : fin -->
On ne le retouche pas dans la page : on corrige la donnée, puis on relance.

Usage : python3 _outils/demonstration/questions.py [--verifier] [donnée.json…]   (sans donnée : toutes)
Sortie : 0 à jour · 1 une page n'est pas à jour, ou refus · 2 rien lu.
"""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from poser import CSS, STYLE, att, typo  # noqa: E402

RACINE = pathlib.Path(__file__).resolve().parents[2]
RAISONS = RACINE / "_outils/demonstration/raisons"
BLOC = re.compile(r"\n?<!-- questions-394 « [^»]+ » : début.*?<!-- questions-394 « [^»]+ » : fin -->", re.S)
COR = re.compile(r'<details\b[^>]*class="[^"]*\b(?:correction|corrige|correction-complete)\b[^"]*"[^>]*>\s*<summary[^>]*>(.*?)</summary>', re.S)


def ligne(x):
    return typo(html.escape(x, quote=False))


def poser(s, j):
    s = BLOC.sub("", s); groupes = {}
    for q in j["questions"]:
        for k in ("id", "question", "reponse", "pourquoi"):
            if not str(q.get(k, "")).strip(): raise SystemExit("✘ %s : « %s » manque pour %s" % (j["page"], k, q.get("id")))
        m = re.search(r'<(?:fieldset|select)\b[^>]*\bid="%s"' % re.escape(q["id"]), s)
        if not m: raise SystemExit("✘ %s : aucun champ « %s »" % (j["page"], q["id"]))
        c = next((c for c in COR.finditer(s, m.end()) if "Revoir" not in c[1] and "jumeau" not in c[1]), None)
        if not c: raise SystemExit("✘ %s : aucune correction après « %s »" % (j["page"], q["id"]))
        groupes.setdefault(c.end(), []).append(q)
    for i in sorted(groupes, reverse=True):
        L = groupes[i]; n = L[0]["id"]
        corps = "\n".join('<li><p>%s</p><p>✅ <b>%s</b></p><p class="demo-pq"><b>Pourquoi&nbsp;?</b> %s</p></li>' % (ligne(q.get("affiche") or q["question"]), ligne(q["reponse"]), ligne(q["pourquoi"])) for q in L)
        titre = "🔎 Les réponses, une par une, et pourquoi" if len(L) > 1 else "🔎 La réponse, et pourquoi"
        s = s[:i] + '\n<!-- questions-394 « %s » : début (questions.py, donnée raisons/) -->\n<section class="demo dm-questions" id="reponses-%s" aria-label="%s"><p class="demo-titre">%s</p>\n<ul class="dm-q">\n%s\n</ul></section>\n<!-- questions-394 « %s » : fin -->' % (n, n, att(titre[2:]), titre, corps, n) + s[i:]
    st = STYLE % CSS; m = re.search(r'<style id="demonstration-394">.*?</style>', s, re.S)
    return s[:m.start()] + st + s[m.end():] if m else s.replace("</head>", st + "\n</head>", 1)


def main(a):
    verif = "--verifier" in a; F = [pathlib.Path(x) for x in a if not x.startswith("--")] or sorted(RAISONS.glob("*.json"))
    if not F: print("⛔ aucune donnée lue"); return 2
    ko = n = 0
    for f in F:
        j = json.loads(f.read_text(encoding="utf-8")); p = RACINE / j["page"]; avant = p.read_text(encoding="utf-8"); s = poser(avant, j); n += len(j["questions"])
        if s != avant:
            if verif: ko += 1; print("✘ %s : pas à jour avec %s" % (p.name, f.name))
            else: p.write_text(s, encoding="utf-8")
    print("%d page(s), %d question(s) · %s" % (len(F), n, "⛔ %d à reposer" % ko if ko else "✅ à jour"))
    return 1 if ko else 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
