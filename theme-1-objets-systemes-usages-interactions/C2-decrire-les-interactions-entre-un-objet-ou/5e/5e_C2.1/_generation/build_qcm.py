# -*- coding: utf-8 -*-
"""Assemble le QCM 5e_C2.1 · C2.2 à partir du gabarit maison et de `q.py`.

Une seule source de vérité pour les questions (`q.py`), un seul générateur
(ce fichier) — règle d'or n°38. Le moteur du QCM (barème, minuteur, modes,
sauvegarde) n'est pas recopié à la main : il est repris tel quel du gabarit,
seul le bloc `const QUESTIONS` et les libellés propres au lot sont remplacés.

Usage :
    python3 build_qcm.py <gabarit.html> <sortie.html>
puis  node _outils/fix_r.js <sortie.html> 502
pour répartir les bonnes réponses sur A/B/C/D (elles sont toutes en r:0 ici).
"""

import sys as _sys_ic
_sys_ic.path.insert(0, next(str(d / "_outils") for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "intituler_codes.py").is_file()))
import intituler_codes  # noqa: E402
import json
import re
import sys

import apports_audit
import q as banque

GRAINE = 502  # rappel : la graine passée à fix_r.js pour ce lot

ORDRE = ("expl", "ex", "err")


def bloc_question(o: dict) -> str:
    p = ["c:" + json.dumps(o["c"], ensure_ascii=False),
         "n:" + json.dumps(o["n"], ensure_ascii=False),
         "q:" + json.dumps(o["q"], ensure_ascii=False)]
    if "img" in o:
        p.append("img:{src:%s,alt:%s}" % (json.dumps(o["img"]["src"], ensure_ascii=False),
                                          json.dumps(o["img"]["alt"], ensure_ascii=False)))
    p.append("o:[%s]" % ",".join(json.dumps(x, ensure_ascii=False) for x in o["o"]))
    p.append("r:0")
    for k in ORDRE:
        p.append("%s:%s" % (k, json.dumps(o[k], ensure_ascii=False)))
    p.append("d:[%s]" % ",".join(json.dumps(x, ensure_ascii=False) for x in o["d"]))
    p.append("ret:" + json.dumps(o["ret"], ensure_ascii=False))
    return "{" + ",\n ".join(p) + "}"


def construire(gabarit: str, sortie: str) -> None:
    s = open(gabarit, encoding="utf-8").read()
    s = intituler_codes.sans_bulles(s)   # les étiquettes du gabarit, sans leurs bulles (17/11/2026)

    lignes = ["const QUESTIONS = [",
              "/* ═══ 5e_C2.1 — recenser les interacteurs extérieurs ═══ */"]
    for i, o in enumerate(banque.Q):
        if o["c"] == "C2.2" and (i == 0 or banque.Q[i - 1]["c"] != "C2.2"):
            lignes.append("/* ═══ 5e_C2.2 — repérer et expliquer les choix de conception ═══ */")
        lignes.append(bloc_question(o) + ("," if i < len(banque.Q) - 1 else ""))
    lignes.append("];")

    ancien = re.search(r"const QUESTIONS = \[.*?\n\];", s, re.S)
    if not ancien:
        raise SystemExit("Bloc QUESTIONS introuvable dans le gabarit.")
    s = s[:ancien.start()] + "\n".join(lignes) + s[ancien.end():]

    n = len(banque.Q)
    n21 = sum(1 for x in banque.Q if x["c"] == "C2.1")
    n22 = sum(1 for x in banque.Q if x["c"] == "C2.2")
    nimg = sum(1 for x in banque.Q if "img" in x)
    remplacements = [
        ("/* Banque de questions — Shenzhen 3e : 30 questions "
         "(C3.1 : 8 · C3.3 : 8 · C3.4 : 7 · C3.2 : 7) */",
         "/* Banque de questions — Shenzhen 5e : %d questions "
         "(5e_C2.1 : %d · 5e_C2.2 : %d), dont %d illustrées */" % (n, n21, n22, nimg)),
        # La clé de sauvegarde change avec la banque (30 → 33 questions, 04/11/2026) : l'état d'un élève est rangé
        # par numéro de question, et fix_r.js redistribue toutes les bonnes réponses quand le nombre change. Une
        # ancienne sauvegarde, relue avec la nouvelle banque, marquerait juste ce qui ne l'est plus.
        ('const KEY="qcm_3e_C3.1-C3.4_shenzhen";', 'const KEY="qcm_5e_C2_shenzhen_%dq";' % n),
        ("""const COMP_LABELS={
  "C3.1":"3e_C3.1 — Établir une liste d'objets ou systèmes techniques possibles",
  "C3.3":"3e_C3.3 — Évaluer les solutions selon des exigences ou critères identifiés",
  "C3.4":"3e_C3.4 — Définir et mettre en œuvre un protocole de mesure",
  "C3.2":"3e_C3.2 — Choisir et argumenter en tenant compte du cycle de vie et des trois piliers" };""",
         # Règle d'or n°42 : ces formulations sont recopiées du référentiel, pas résumées.
         # « esthétique » était une substitution de ma main ; le texte officiel dit
         # « ou en lien avec des objectifs de développement durable ».
         """const COMP_LABELS={
  "C2.1":"5e_C2.1 — Faire la liste des interacteurs extérieurs d\u2019un OST.",
  "C2.2":"5e_C2.2 — Repérer et expliquer les choix de conception dans les domaines de l\u2019ergonomie et de la sécurité ou en lien avec des objectifs de développement durable." };"""),
        ("<title>Thème 1 · 3e — QCM : Shenzhen, comment refroidir un local qui surchauffe ? "
         "(3e_C3.1 à C3.4)</title>",
         "<title>Thème 1 · 5e — QCM : Shenzhen, la station de vélos et tout ce qui l'entoure "
         "(5e_C2.1 · C2.2)</title>"),
        ("<h1>Thème 1 · 3e — QCM : Shenzhen, comment refroidir un local qui surchauffe ?</h1>",
         "<h1>Thème 1 · 5e — QCM : Shenzhen, la station de vélos et tout ce qui l'entoure</h1>"),
        ('<p class="subtitle">Caractériser et choisir une solution (3e_C3.1 à C3.4) — protocole '
         "de mesure, évaluation des solutions et cycle de vie</p>",
         '<p class="subtitle">Recenser les interacteurs extérieurs d\'un OST (5e_C2.1) — usagers, '
         "données, autres objets, éléments de l'environnement — puis repérer et expliquer les choix "
         "de conception (5e_C2.2)</p>"),
        ('<span class="badge niveau">3e</span>', '<span class="badge niveau">5e</span>'),
        ('<span class="badge code">3e_C3.1</span><span class="badge code">3e_C3.2</span>'
         '<span class="badge code">3e_C3.3</span><span class="badge code">3e_C3.4</span>',
         '<span class="badge code">5e_C2.1</span><span class="badge code">5e_C2.2</span>'),
        # Le gabarit (le QCM de Shenzhen, `3e_C3.1`) change de nombre de questions illustrées quand son lot est
        # révisé (1, puis 6 le 21/11/2026, PR #838 — ce générateur refusait alors de tourner) : le motif lit ce
        # nombre au lieu de le citer.
        (re.compile(r"30 questions · \d+ illustrées? · chaque distracteur réfuté"),
         "%d questions · %d illustrées · chaque distracteur réfuté" % (n, nimg)),
        ("""      <option value="C3.1">3e_C3.1 — Établir une liste de solutions possibles</option>
      <option value="C3.3">3e_C3.3 — Évaluer selon des exigences identifiées</option>
      <option value="C3.4">3e_C3.4 — Définir et mettre en œuvre un protocole</option>
      <option value="C3.2">3e_C3.2 — Choisir et argumenter sur les trois piliers</option>""",
         """      <option value="C2.1">5e_C2.1 — Faire la liste des interacteurs extérieurs</option>
      <option value="C2.2">5e_C2.2 — Repérer et expliquer les choix de conception (ergonomie, sécurité, développement durable)</option>"""),
        ("QCM (questionnaire à choix multiples) d’entraînement 3e_C3.1 à C3.4 · Thème 1",
         "QCM (questionnaire à choix multiples) d’entraînement 5e_C2.1 · C2.2 · Thème 1"),
        # les compteurs écrits dans la page avant que le script ne les remplisse (le bouton du parcours complet,
        # lui, n'est jamais réécrit) : le gabarit en a 30, comme la banque de 3e
        ('data-mode="complet">Parcours complet (30)</button>', 'data-mode="complet">Parcours complet (%d)</button>' % n),
        ('<b id="dRest" class="v-warn">30</b>', '<b id="dRest" class="v-warn">%d</b>' % n),
        ('<b id="qTot">30</b>', '<b id="qTot">%d</b>' % n),
        ('<b id="rTot">30</b>', '<b id="rTot">%d</b>' % n),
    ]
    for avant, apres in remplacements:
        if isinstance(avant, re.Pattern):       # un motif qui lit un nombre du gabarit au lieu de le citer
            if len(avant.findall(s)) != 1:
                raise SystemExit("Motif absent ou ambigu dans le gabarit :\n%r" % avant.pattern[:70])
            s = avant.sub(lambda _m: apres, s)
            continue
        if s.count(avant) != 1:
            raise SystemExit("Motif absent ou ambigu dans le gabarit :\n%r" % avant[:70])
        s = s.replace(avant, apres)

    s = s.replace("sequence_3e_C3.1-C3.4_shenzhen.html",
                  "sequence_5e_C2_shenzhen_station_velos.html")

    reste = re.findall(r"\b3e_C3\.\d\b|\bC3\.\d\b", s)
    if reste:
        raise SystemExit("Restes du gabarit 3e non remplacés : %s" % sorted(set(reste)))


    # Le gabarit vient d'un lot de Thème 2 : son <h1> et son sous-titre AFFICHÉS
    # parlaient de « SOS serre » et de Packet Tracer. Six QCM de Thème 1 les ont
    # portés jusqu'en production, parce que les générateurs remplaçaient le
    # <title> de l'onglet — que personne ne lit — et pas le titre de la page.
    # Ce garde-fou refuse désormais toute trace du lot d'origine.
    for _reste in ("SOS serre", "Packet Tracer", "Adresse IP fixe"):
        if _reste in s:
            raise SystemExit("Reste du gabarit d'origine non remplacé : %r" % _reste)

    # L'audit « double regard » du 17/11/2026 : « Avant de commencer » en trois lignes, l'indice d'abord.
    s = apports_audit.appliquer(s)

    # Écriture seulement une fois tout le travail fait : ouvrir en 'w' tronque
    # immédiatement, et une erreur survenue après ce point détruirait le fichier.
    s = intituler_codes.poser_texte(s)   # chaque étiquette de code dit sa compétence au survol
    # B12 : accès à la figure originale depuis la question, après génération.
    s = s.replace('</figcaption></figure>', '</figcaption><p><a id="b12-original" hidden target="_blank" rel="noopener">Ouvrir le document d’origine</a></p></figure>', 1)
    if 'id="b12-original"' not in s:
        raise SystemExit("Figure originale B12 absente")
    s = s.replace('if(Q.img){ $("qFigure").hidden=false;', 'const b12Lien=$("b12-original"); const b12Src=Q.img&&Q.img.src; b12Lien.hidden=!(b12Src&&b12Src.endsWith("_b12.svg")); if(!b12Lien.hidden)b12Lien.href=b12Src.replace("_b12.svg",".svg");else b12Lien.removeAttribute("href");\n  if(Q.img){ $("qFigure").hidden=false;',1)
    if 'const b12Lien=' not in s:
        raise SystemExit("Câblage figure B12 absent")
    # B13, version de lecture locale : la banque conserve son chemin d’origine.
    if "id=\"b13-docorigine\"" not in s:
        _b13_figure = re.search(r'<figure[^>]*id="qFigure".*?</figure>', s, re.S)
        if _b13_figure is None:
            raise SystemExit("Figure B13 introuvable")
        s = s[:_b13_figure.end()-len("</figure>")] + '<p id="b13-docorigine" hidden><a id="b13-lienorigine" target="_blank" rel="noopener">Ouvrir le document d’origine</a></p>' + s[_b13_figure.end()-len("</figure>"):]
        _b13_assign = re.search(r'\$\("qImg"\)\.src=[^;]+;', s)
        if _b13_assign is None:
            raise SystemExit("Source figure B13 introuvable")
        s = s[:_b13_assign.end()] + '\n    const b13Doc={"Images/bete_a_cornes_de_la_station.svg": "Images/bete_a_cornes_de_la_station_lecture_b13.svg"}[Q.img.src];if(b13Doc) $("qImg").src=b13Doc;' + s[_b13_assign.end():]
        _b13_anchor = 'if(Q.img){ $("qFigure").hidden=false;'
        if s.count(_b13_anchor) != 1:
            raise SystemExit("Accès source figure B13 introuvable")
        s = s.replace(_b13_anchor, 'const b13Orig=$("b13-docorigine"),b13Lien=$("b13-lienorigine");const b13Src=Q.img&&Q.img.src;const b13Map={"Images/bete_a_cornes_de_la_station.svg": "Images/bete_a_cornes_de_la_station_lecture_b13.svg"};b13Orig.hidden=!(b13Src&&b13Map[b13Src]);if(!b13Orig.hidden)b13Lien.href=b13Src;else b13Lien.removeAttribute("href");\n  ' + _b13_anchor, 1)
    open(sortie, "w", encoding="utf-8").write(s)
    print("QCM écrit : %s (%d questions, %d illustrées)"
          % (sortie, len(banque.Q), sum(1 for x in banque.Q if "img" in x)))
    print("Étape suivante : node _outils/fix_r.js %s %d" % (sortie, GRAINE))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    construire(sys.argv[1], sys.argv[2])
