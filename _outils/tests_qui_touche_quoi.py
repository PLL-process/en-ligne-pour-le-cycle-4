# -*- coding: utf-8 -*-
"""Banc de qui_touche_quoi.py : les fonctions pures, sans réseau ni GitHub.

    python3 _outils/tests_qui_touche_quoi.py

Sortie : 0 tout passe · 1 un cas au moins échoue · 2 l'outil introuvable (règle n°299).
"""
import datetime as dt
import importlib.util
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
try:
    spec = importlib.util.spec_from_file_location("qtq", ICI / "qui_touche_quoi.py")
    q = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(q)
except (FileNotFoundError, OSError) as e:
    print("⛔ EN PANNE — qui_touche_quoi.py introuvable (%s)" % e)
    sys.exit(2)

SEQ = "theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/4e/4e_C9.1"
SEQ2 = "theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/3e/3e_C4.7"
cas = []


def ok(nom, obtenu, attendu):
    cas.append((nom, obtenu == attendu, obtenu, attendu))


# les fichiers communs : chaque lot y écrit, ils ne comptent pas
for f in ["JOURNAL_DES_DECISIONS.md", "nouveautes.json", "index.html", "audit_couverture.csv",
          "docs/REGISTRE_DES_REGLES_OR.md", "_outils/index_complements.json", "SKILLS_AUDIT.md"]:
    ok("commun : " + f, q.commun(f), True)
ok("pas commun : une séquence", q.commun(SEQ + "/sequence_4e_C9_jardin-programme.html"), False)
ok("pas commun : un outil", q.commun("_outils/controle_axe.mjs"), False)

# les zones : une séquence, un outil, un skill
ok("zone d'une page de séquence", q.zone(SEQ + "/sequence_4e_C9_jardin-programme.html"), SEQ)
ok("zone d'un fichier profond de la séquence", q.zone(SEQ + "/_generation/simulab/pince/model.js"), SEQ)
ok("zone d'un outil seul", q.zone("_outils/controle_axe.mjs"), "_outils/controle_axe.mjs")
ok("zone d'un dossier d'outils", q.zone("_outils/simulab/kit/index.html"), "_outils/simulab")
ok("zone d'un skill", q.zone(".claude/skills/labo-simulab/SKILL.md"), ".claude/skills/labo-simulab")
ok("zone courte d'une séquence", q.court(SEQ), "4e_C9.1")

# les numéros pris : seules les lignes AJOUTÉES au tableau comptent
patch = "@@ -70,6 +70,8 @@\n | 381 | Une couleur |\n+| 383 | Une session dit ce qu'elle prend |\n+| 384 | Autre |\n-| 380 | retirée |\n"
ok("numéros ajoutés", q.numeros_ajoutes(patch), [383, 384])
ok("patch absent", q.numeros_ajoutes(None), [])
ok("une ligne de texte avec « | 12 | » au milieu ne compte pas", q.numeros_ajoutes("+ voir | 12 | ici"), [])
ok("dernier numéro de main", q.dernier_numero("| n° | titre |\n| 380 | a |\n| 382 | b |\n| 99 | c |\n"), 382)

# les chevauchements
lots = [
    {"nom": "#1", "branche": "b1", "fichiers": [SEQ + "/sequence_4e_C9_jardin-programme.html", "JOURNAL_DES_DECISIONS.md"], "numeros": [383]},
    {"nom": "#2", "branche": "b2", "fichiers": [SEQ + "/SOURCES_MEDIAS.md", "nouveautes.json"], "numeros": []},
    {"nom": "#3", "branche": "b3", "fichiers": [SEQ2 + "/sequence.html", "JOURNAL_DES_DECISIONS.md"], "numeros": []},
    {"nom": "moi", "branche": "moi", "fichiers": [SEQ + "/sequence_4e_C9_jardin-programme.html"], "numeros": [385]},
]
mes = [SEQ + "/sequence_4e_C9_jardin-programme.html", "JOURNAL_DES_DECISIONS.md", "nouveautes.json"]
ch = q.chevauchements(mes, lots, moi="moi")
ok("même fichier : #1 seul en dur", [(l["nom"], m) for l, m, z in ch if m], [("#1", [SEQ + "/sequence_4e_C9_jardin-programme.html"])])
ok("même dossier sans fichier commun : #2", [(l["nom"], z) for l, m, z in ch if not m], [("#2", [SEQ])])
ok("les fichiers communs seuls ne chevauchent pas (#3)", any(l["nom"] == "#3" for l, m, z in ch), False)
ok("sa propre branche est ignorée", any(l["nom"] == "moi" for l, m, z in ch), False)

ok("numéro pris par un lot en cours", q.conflits_de_numeros([383], lots, 382, moi="moi"), [(383, "#1")])
ok("numéro déjà dans main", q.conflits_de_numeros([380], lots, 382, moi="moi"), [(380, "main")])
ok("numéro libre", q.conflits_de_numeros([386], lots, 382, moi="moi"), [])
ok("son propre numéro ne se heurte pas à lui-même", q.conflits_de_numeros([385], lots, 382, moi="moi"), [])

maintenant = dt.datetime(2026, 12, 5, 21, 0, tzinfo=dt.timezone.utc)
ok("âge en minutes", q.age("2026-12-05T20:48:00Z", maintenant), "il y a 12 min")
ok("âge en heures", q.age("2026-12-05T15:00:00Z", maintenant), "il y a 6 h")

# une sortie de git coupée au milieu d'un caractère accentué (en-tête de diff pendant un conflit, 05/12/2026) ne plante
# pas l'outil : un objet git de quelques octets invalides, relu par q.git()
import subprocess
blob = subprocess.run(["git", "-C", str(q.RACINE), "hash-object", "-w", "--stdin"], input=b"journal \xc3 coupe",
                      capture_output=True).stdout.decode().strip()
try:
    lu = q.git("cat-file", "-p", blob) if blob else None
    ok("sortie git en UTF-8 coupé : lue sans planter", isinstance(lu, str) and lu.startswith("journal"), True)
except UnicodeDecodeError:
    ok("sortie git en UTF-8 coupé : lue sans planter", "UnicodeDecodeError", True)

rate = [c for c in cas if not c[1]]
for nom, bon, obtenu, attendu in cas:
    print(("✅ " if bon else "❌ ") + nom + ("" if bon else "  — obtenu %r, attendu %r" % (obtenu, attendu)))
print("\n%d / %d" % (len(cas) - len(rate), len(cas)))
sys.exit(1 if rate else 0)
