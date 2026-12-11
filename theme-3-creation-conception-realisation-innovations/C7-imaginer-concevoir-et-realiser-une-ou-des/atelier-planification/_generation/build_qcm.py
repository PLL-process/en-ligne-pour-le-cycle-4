# -*- coding: utf-8 -*-
"""Assemble le QCM de l'atelier C7.1 à partir du gabarit maison et de `q.py`.

Une seule source de vérité pour les questions (`q.py`), un seul générateur
(ce fichier) — règle d'or n°38. Le moteur du QCM (barème, minuteur, modes,
sauvegarde) n'est pas recopié à la main : il est repris tel quel du gabarit,
seuls le bloc `const QUESTIONS` et les libellés propres au lot sont remplacés.

Règle d'or n°51 — ce que l'élève voit en premier se vérifie en premier : le
gabarit vient d'un lot de Thème 1 ; son `<h1>`, son sous-titre et ses badges
AFFICHÉS parlent de Shenzhen. Ce générateur les remplace, puis REFUSE d'écrire
s'il en reste la moindre trace.

Ici les « compétences » du filtre ne sont pas trois codes différents mais les
trois NIVEAUX du même code C7.1 : la notion est unique, c'est le verbe qui
change (règle d'or n°65).

Usage :
    python3 build_qcm.py <gabarit.html> <sortie.html>
puis  node _outils/fix_r.js <sortie.html> 617
"""

import sys as _sys_ic
_sys_ic.path.insert(0, next(str(d / "_outils") for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "intituler_codes.py").is_file()))
import intituler_codes  # noqa: E402
from expliquer_sigles import infobuller  # noqa: E402  chaque sigle s'explique (n°44, 22/11/2026)
import json
import re
import sys

import q as banque
_sys_qa = __import__("sys")
_sys_qa.path.insert(0, next(str(d / "_outils" / "qcm_aides") for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "qcm_aides" / "poser.py").is_file()))
from poser import poser_si_donnees as _poser_aides  # noqa: E402  aides et pièges du lot (n°339)
import importlib.util as _iu_lis  # la lisibilité à l'écran, source unique `_outils/lisibilite_ecran/` : posée ici,
_spec_lis = _iu_lis.spec_from_file_location("poser_lisibilite", next(d / "_outils" / "lisibilite_ecran" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "lisibilite_ecran" / "poser.py").is_file()))
LISIBILITE = _iu_lis.module_from_spec(_spec_lis); _spec_lis.loader.exec_module(LISIBILITE)  # une régénération ne l'efface pas (n°283)

GRAINE = 617
ORDRE = ("expl", "ex", "err")

JALONS = {
    0: "/* ═══ 5e — SUIVRE un processus avec des tâches identifiées ═══ */",
    10: "/* ═══ 4e — ORGANISER un processus avec des tâches identifiées ═══ */",
    20: "/* ═══ 3e — ÉLABORER un processus avec des tâches identifiées ═══ */",
}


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
    # Les infobulles des sigles du gabarit (vague du thème 1, 22/11/2026) appartiennent au QCM de Shenzhen : retirées ici,
    # elles sont reposées pour ce QCM-ci par `infobuller` à la fin. Sans cela, le titre du gabarit ne se reconnaît plus.
    s = re.sub(r'<abbr class="sigle"[^>]*>(\w+)</abbr>', r'\1', s)
    s = re.sub(r'<style id="sigles-css">.*?</style>\n?', '', s, flags=re.S)

    lignes = ["const QUESTIONS = ["]
    for i, o in enumerate(banque.Q):
        if i in JALONS:
            lignes.append(JALONS[i])
        lignes.append(bloc_question(o) + ("," if i < len(banque.Q) - 1 else ""))
    lignes.append("];")

    ancien = re.search(r"const QUESTIONS = \[.*?\n\];", s, re.S)
    if not ancien:
        raise SystemExit("Bloc QUESTIONS introuvable dans le gabarit.")
    s = s[:ancien.start()] + "\n".join(lignes) + s[ancien.end():]

    nb_img = sum(1 for x in banque.Q if "img" in x)
    remplacements = [
        ("/* Banque de questions — Shenzhen 3e : 30 questions "
         "(C3.1 : 8 · C3.3 : 8 · C3.4 : 7 · C3.2 : 7) */",
         "/* Banque de questions — Atelier de planification des tâches, C7.1 : 30 questions "
         "(5e : 10 · 4e : 10 · 3e : 10), dont %d illustrées par de vraies captures de "
         "GanttProject en français. Toutes les valeurs numériques viennent du corrigé calculé "
         "par _verifier_planning.py. */" % nb_img),

        ('const KEY="qcm_3e_C3.1-C3.4_shenzhen";', 'const KEY="qcm_C7.1_planification_taches";'),

        ("""const COMP_LABELS={
  "C3.1":"3e_C3.1 — Établir une liste d'objets ou systèmes techniques possibles",
  "C3.3":"3e_C3.3 — Évaluer les solutions selon des exigences ou critères identifiés",
  "C3.4":"3e_C3.4 — Définir et mettre en œuvre un protocole de mesure",
  "C3.2":"3e_C3.2 — Choisir et argumenter en tenant compte du cycle de vie et des trois piliers" };""",
         # Règle d'or n°42 : formulations recopiées du référentiel, pas résumées.
         """const COMP_LABELS={
  "5e":"5e_C7.1 — Suivre un processus de conception et de réalisation dans une durée, avec des tâches identifiées.",
  "4e":"4e_C7.1 — Organiser un processus de conception et de réalisation dans une durée, avec des tâches identifiées.",
  "3e":"3e_C7.1 — Élaborer un processus de conception et de réalisation dans une durée, avec des tâches identifiées." };"""),

        ("<title>Thème 1 · 3e — QCM : Shenzhen, comment refroidir un local qui surchauffe ? "
         "(3e_C3.1 à C3.4)</title>",
         "<title>Thème 3 · 5e-4e-3e — QCM : le diagramme de planification des tâches (C7.1)</title>"),

        ("<h1>Thème 1 · 3e — QCM : Shenzhen, comment refroidir un local qui surchauffe ?</h1>",
         "<h1>Thème 3 — QCM : le diagramme de planification des tâches</h1>"),

        ('<p class="subtitle">Caractériser et choisir une solution (3e_C3.1 à C3.4) — protocole '
         "de mesure, évaluation des solutions et cycle de vie</p>",
         '<p class="subtitle">Tâches, durée, contraintes entre tâches — et la seule chaîne qui '
         "décide de la date de fin. Suivre en 5e, organiser en 4e, élaborer en 3e (C7.1)</p>"),

        ('<span class="badge niveau">3e</span>',
         '<span class="badge niveau">5e · 4e · 3e</span>'),
        ('<span class="badge code">3e_C3.1</span><span class="badge code">3e_C3.2</span>'
         '<span class="badge code">3e_C3.3</span><span class="badge code">3e_C3.4</span>',
         # un code par niveau, chacun avec sa bulle (n°388, n°390) : « C7.1 » seul ne disait pas le niveau
         '<span class="badge code">5e_C7.1</span> <span class="badge code">4e_C7.1</span> <span class="badge code">3e_C7.1</span>'),

        # Le nombre de questions illustrées du gabarit change quand son lot est révisé (1, puis 6 le 21/11/2026,
        # PR #838) : le motif le lit au lieu de le citer, pour que la chaîne ne casse plus à chaque révision.
        (re.compile(r"30 questions · \d+ illustrées? · chaque distracteur réfuté"),
         "30 questions · %d illustrées · chaque distracteur réfuté" % nb_img),

        ("""      <option value="C3.1">3e_C3.1 — Établir une liste de solutions possibles</option>
      <option value="C3.3">3e_C3.3 — Évaluer selon des exigences identifiées</option>
      <option value="C3.4">3e_C3.4 — Définir et mettre en œuvre un protocole</option>
      <option value="C3.2">3e_C3.2 — Choisir et argumenter sur les trois piliers</option>""",
         """      <option value="5e">5e — Suivre un processus avec des tâches identifiées</option>
      <option value="4e">4e — Organiser un processus avec des tâches identifiées</option>
      <option value="3e">3e — Élaborer un processus avec des tâches identifiées</option>"""),

        ("""  <p>QCM (questionnaire à choix multiples) d’entraînement 3e_C3.1 à C3.4 · Thème 1 · Technologie cycle 4 (2024) · <a href="sequence_3e_C3.1-C3.4_shenzhen.html">séquence associée</a></p>""",
         """  <p>QCM d’entraînement C7.1 · Thème 3 · Technologie cycle 4 (2024) · ateliers associés : <a href="atelier_5e_C7.1_planification_taches.html">Atelier 5e</a> · <a href="atelier_4e_C7.1_planification_taches.html">4e</a> · <a href="atelier_3e_C7.1_planification_taches.html">3e</a></p>"""),

        # Navigation croisée : cet atelier a trois niveaux (5e, 4e, 3e), chacun avec
        # sa propre séquence. Le gabarit ne connaît qu'un seul lien retour ; ce QCM
        # doit pouvoir ramener vers les trois ateliers ET les trois séquences.
        ("""<nav id="navharm" aria-label="Navigation du site"><a href="../../../../index.html">⌂ Accueil</a><a href="sequence_3e_C3.1-C3.4_shenzhen.html">← Séquence</a></nav>""",
         """<nav id="navharm" aria-label="Navigation du site"><a href="../../../index.html">⌂ Accueil</a><a href="atelier_5e_C7.1_planification_taches.html">← Atelier 5e</a><a href="atelier_4e_C7.1_planification_taches.html">4e</a><a href="atelier_3e_C7.1_planification_taches.html">3e</a>  <a href="../5e/5e_C7.1/sequence_5e_C7_mini-projet-objet.html">&#8592; Séquence de 5e</a>
  <a href="../4e/4e_C7.1/sequence_4e_C7_jardin-conception.html">&#8592; Séquence de 4e</a>
  <a href="../3e/3e_C7.1/sequence_3e_C7_capteur-confort-ny.html">&#8592; Séquence de 3e</a>
</nav>"""),

        # 21/11/2026 : sept liens ne tiennent pas sur une ligne au téléphone — la page mesurait 628 px sur un écran
        # de 390, à ses 30 questions (`_outils/balayer_questions_qcm.mjs`, B1). La barre passe à la ligne ; sous
        # 720 px elle ne colle plus en haut de l'écran, où trois lignes cacheraient la question.
        ("""@media print{#navharm{display:none}}
</style>""",
         """@media print{#navharm{display:none}}
#navharm{flex-wrap:wrap}
@media (max-width:720px){#navharm{position:static}}
</style>"""),

        ("""<p style="text-align:center"><a href="sequence_3e_C3.1-C3.4_shenzhen.html">⬅ Revenir à la séquence</a></p>""",
         """<p style="text-align:center">⬅ Revenir à l'atelier de ton niveau : <a href="atelier_5e_C7.1_planification_taches.html">Atelier 5e</a> · <a href="atelier_4e_C7.1_planification_taches.html">4e</a> · <a href="atelier_3e_C7.1_planification_taches.html">3e</a></p>"""),

        # Fonctionnalité « nuance » : latente dans q.py (aucune des 30 questions ne la
        # renseigne aujourd'hui), mais le moteur du QCM la sait afficher. On la reprend
        # telle quelle du gabarit — la faire disparaître silencieusement retirerait une
        # capacité que le générateur ne recréerait pas de lui-même (règle d'or n°38).
        ("""  .bloc-detail b{color:var(--hl)}
  .bloc-detail.retenir{border:1px solid #2f6b40}""",
         """  .bloc-detail b{color:var(--hl)}
  .bloc-detail.nuance{border:1px solid #3d5c8a;background:rgba(20,34,66,.72)}
  .bloc-detail.nuance b{color:#8fb6ff}
  .bloc-detail.retenir{border:1px solid #2f6b40}"""),

        ("""    <div class="bloc-detail"><b>Erreur fréquente :</b> ${Q.err}</div>""",
         """    ${Q.err ? `<div class="bloc-detail"><b>Erreur fréquente :</b> ${Q.err}</div>` : ""}"""),

        ("""    <div class="bloc-detail"><b>Pourquoi les autres réponses ne conviennent pas :</b><ul class="dist-liste">${dist}</ul></div>""",
         """    <div class="bloc-detail"><b>Pourquoi les autres réponses ne conviennent pas :</b><ul class="dist-liste">${dist}</ul></div>
    ${Q.nuance ? `<div class="bloc-detail nuance"><b>🤔 Et si tu te disais…</b> ${Q.nuance}</div>` : ""}"""),
    ]
    for avant, apres in remplacements:
        if isinstance(avant, re.Pattern):       # un motif qui lit un nombre du gabarit au lieu de le citer
            if len(avant.findall(s)) != 1:
                raise SystemExit("Motif absent ou ambigu dans le gabarit :\n%r" % avant.pattern[:90])
            s = avant.sub(lambda _m: apres, s)
            continue
        if s.count(avant) != 1:
            raise SystemExit("Motif absent ou ambigu dans le gabarit :\n%r" % avant[:90])
        s = s.replace(avant, apres)

    # Les aides et les pièges de l'atelier (n°339), avant les contrôles : ils remplacent la carte et les pièges que le
    # gabarit porterait ; sans cela, régénérer les effacerait.
    s = _poser_aides(s, sortie)
    s = LISIBILITE.poser_page(s, sortie)   # la lisibilité à l'écran, en dernier (n°283)

    # ── Contrôles avant écriture ────────────────────────────────────────────
    for reste in ("Shenzhen", "SOS serre", "Packet Tracer", "surchauffe ?", "Martinique — 4e"):
        if reste in s:
            raise SystemExit("Reste du gabarit d'origine non remplacé : %r" % reste)
    restes = re.findall(r"\b[345]e_C3\.\d\b|\"C3\.\d\"", s)
    if restes:
        raise SystemExit("Restes du gabarit 3e non remplacés : %s" % sorted(set(restes)))
    for niv in ("5e", "4e", "3e"):
        if s.count('"%s"' % niv) < 2:
            raise SystemExit("Le niveau %s n'apparaît pas assez : filtre ou questions manquants." % niv)

    # Écriture seulement une fois tout le travail fait.
    s = intituler_codes.poser_texte(s)   # chaque étiquette de code dit sa compétence au survol
    s = infobuller(s)   # chaque sigle s'explique : QCM en clair, les autres en infobulle (n°44, n°283)
    open(sortie, "w", encoding="utf-8").write(s)
    print("QCM écrit : %s (%d questions, %d illustrées)" % (sortie, len(banque.Q), nb_img))
    print("Étape suivante : node _outils/fix_r.js %s %d" % (sortie, GRAINE))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    construire(sys.argv[1], sys.argv[2])
