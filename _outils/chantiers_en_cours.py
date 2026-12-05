#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Clé de voûte n°383 de la fabrique (05/12/2026) : avant de commencer, on lit qui touche quoi ; on réserve ce qu'on
prend. Deux vues, lues ensemble à l'ouverture : les RÉSERVATIONS explicites (`CHANTIERS_EN_COURS.md`, branche `relais`,
ce script) et ce que GitHub montre des lots en cours (`qui_touche_quoi.py`, PR #1121).

Demande de Pascal (05/12/2026, 16 h 08 puis 16 h 14) : « Il y a d'autres sessions actives en parallèle. Attention aux
conflits. […] Créer une clé de voûte qui permet de lire CHANTIERS_EN_COURS.md sur la branche relais avant de
commencer, dès l'ouverture de session — et bien sûr d'automatiser cela. »

    python3 _outils/chantiers_en_cours.py                      # lire le tableau à jour (et les PR ouvertes si `gh` répond)
    python3 _outils/chantiers_en_cours.py --ouverture          # le même, pour le crochet d'ouverture de session : ne
                                                               #   bloque jamais (sortie 0), dit seulement s'il n'a pas pu lire
    python3 _outils/chantiers_en_cours.py --reserver "Session|Chantier|Branche(s)|Réserve|État"
                                                               # ajoute ou remplace la ligne de cette session, et pousse
    python3 _outils/chantiers_en_cours.py --verifier           # les fichiers de la branche courante (par rapport à
                                                               #   origin/main) réservés par une AUTRE ligne : sortie 1

Automatique : `.claude/settings.json` lance `--ouverture` à l'ouverture de chaque session Claude Code (crochet
SessionStart) ; `CLAUDE.md` (racine) le rappelle à toute session qui lit le dépôt.

CODES DE SORTIE (n°299) : 0 lu / réservé / rien en conflit · 1 conflit de réservation (--verifier) ou poussée refusée
deux fois (--reserver) · 2 tableau illisible (hors --ouverture).
"""
import os
import re
import subprocess
import sys
import tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHIER = "CHANTIERS_EN_COURS.md"
REF = "refs/remotes/origin/relais"


def git(*args, cwd=RACINE, timeout=30):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=timeout)


def recuperer():
    """Le tableau à jour depuis GitHub ; à défaut, la dernière copie connue. Rend (texte, à_jour)."""
    a_jour = False
    try:
        a_jour = git("fetch", "-q", "origin", "+refs/heads/relais:" + REF).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        a_jour = False
    try:
        r = git("show", "origin/relais:" + FICHIER)
    except (OSError, subprocess.TimeoutExpired):
        return None, False
    return (r.stdout if r.returncode == 0 else None), a_jour


def lignes_tableau(texte):
    """Les lignes de données : chaque ligne « | … | » sauf la ligne de séparation « |---| » et l'en-tête qui la précède."""
    lignes = texte.split("\n")
    entetes = {i - 1 for i, l in enumerate(lignes) if l.startswith("|---")}
    return [l for i, l in enumerate(lignes) if l.startswith("| ") and i not in entetes]


def cellules(ligne):
    return [c.strip() for c in ligne.strip().strip("|").split("|")]


def remplacer_ligne(texte, nouvelle):
    """Ajoute la ligne, ou remplace celle qui porte le même nom de session (première cellule)."""
    nom = cellules(nouvelle)[0]
    lignes = texte.rstrip("\n").split("\n")
    for i, l in enumerate(lignes):
        if l.startswith("| ") and cellules(l)[0] == nom:
            lignes[i] = nouvelle
            return "\n".join(lignes) + "\n"
    return "\n".join(lignes) + "\n" + nouvelle + "\n"


def prs_ouvertes():
    try:
        r = subprocess.run(["gh", "api", "repos/PLL-process/en-ligne-pour-le-cycle-4/pulls?state=open&per_page=30",
                            "--jq", '.[] | "  #\\(.number) \\(.head.ref) — \\(.title[0:80])"'],
                           capture_output=True, text=True, timeout=20)
        return r.stdout.strip() if r.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def lire(ouverture):
    texte, a_jour = recuperer()
    print("🔑 Clé de voûte n°383 — avant de commencer : qui touche quoi (CHANTIERS_EN_COURS.md, branche relais)")
    if texte is None:
        print("  ⚠ tableau illisible (réseau ou branche `relais` absente) : NON VÉRIFIÉ — le lire avant de toucher au dépôt.")
        return 0 if ouverture else 2
    if not a_jour:
        print("  ⚠ GitHub injoignable : copie locale, peut-être ancienne.")
    lignes = lignes_tableau(texte)
    actives = [l for l in lignes if not re.search(r"\|\s*fini\b[^|]*\|\s*$", l)]
    if not actives:
        print("  Aucun chantier en cours déclaré.")
    for l in actives:
        c = cellules(l)
        if len(c) >= 5:
            print("  • %s — %s\n    branche(s) : %s\n    réserve : %s\n    état : %s" % tuple(c[:5]))
    # La vue GitHub (PR ouvertes, branches poussées, numéros pris) : `qui_touche_quoi.py` (n°383, #1121), sinon `gh`.
    qtq = os.path.join(RACINE, "_outils", "qui_touche_quoi.py")
    vu = False
    if os.path.isfile(qtq):
        try:
            r = subprocess.run([sys.executable, qtq], cwd=RACINE, capture_output=True, text=True, timeout=90)
            if r.returncode in (0, 1) and r.stdout.strip():
                print("  — Ce que montre GitHub (qui_touche_quoi.py) —")
                print("\n".join("  " + l for l in r.stdout.strip().split("\n")))
                vu = True
        except (OSError, subprocess.TimeoutExpired):
            pass
    if not vu:
        prs = prs_ouvertes()
        if prs:
            print("  PR ouvertes :\n" + prs)
    print("  ➜ Réserver avant de toucher : python3 _outils/chantiers_en_cours.py --reserver "
          "\"Session|Chantier|Branche(s)|Réserve|État\" ; un numéro de règle d'or se prend sur main "
          "(registre_regles.py --prochain) et se réserve ici tout de suite.")
    return 0


def reserver(champs):
    morceaux = [m.strip() for m in champs.split("|")]
    if len(morceaux) != 5 or not morceaux[0]:
        print("--reserver attend cinq champs séparés par « | » : Session|Chantier|Branche(s)|Réserve|État", file=sys.stderr)
        return 2
    nouvelle = "| " + " | ".join(morceaux) + " |"
    with tempfile.TemporaryDirectory() as d:
        for essai in (1, 2):
            if git("fetch", "-q", "origin", "+refs/heads/relais:" + REF).returncode != 0:
                print("Branche relais injoignable : rien n'est réservé.", file=sys.stderr)
                return 2
            arbre = os.path.join(d, "relais%d" % essai)
            if git("worktree", "add", "-q", "--detach", arbre, "origin/relais").returncode != 0:
                print("Copie de travail de relais impossible.", file=sys.stderr)
                return 2
            try:
                chemin = os.path.join(arbre, FICHIER)
                texte = open(chemin, encoding="utf-8").read()
                open(chemin, "w", encoding="utf-8").write(remplacer_ligne(texte, nouvelle))
                git("add", FICHIER, cwd=arbre)
                git("commit", "-q", "-m", "Relais : %s — réservation (n°383)" % morceaux[0], cwd=arbre)
                if git("push", "-q", "origin", "HEAD:relais", cwd=arbre, timeout=60).returncode == 0:
                    print("✔ réservé sur relais : %s" % morceaux[0])
                    return 0
            finally:
                git("worktree", "remove", "--force", arbre)
    print("✘ poussée refusée deux fois (une autre session écrivait) : relancer.", file=sys.stderr)
    return 1


def verifier():
    texte, _ = recuperer()
    if texte is None:
        print("Tableau illisible : NON VÉRIFIÉ (n°299).", file=sys.stderr)
        return 2
    branche = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    fichiers = [f for f in git("diff", "--name-only", "origin/main...HEAD").stdout.split("\n") if f]
    conflits = []
    for l in lignes_tableau(texte):
        c = cellules(l)
        if len(c) < 5 or re.match(r"fini\b", c[4]) or branche in c[2]:
            continue   # ligne finie, ou ligne de cette branche
        reserve = c[3]
        # Un nom de fichier seul (« SOURCES_MEDIAS.md », « voix.json ») se retrouve dans chaque lot : quand la réserve
        # nomme ses lots (« 3e_C1.5 : … »), le nom ne vaut que dans ces lots (faux conflit du 05/12/2026, #1140).
        lots = set(re.findall(r"\b[3-6]e_C\d+(?:\.\d+)?\b", reserve))
        dossiers = [p for p in re.findall(r"`([^`]+)`", reserve) if p.endswith("/")]
        for f in fichiers:
            nom = os.path.basename(f)
            dans_ses_lots = not lots or any(re.search(r"(^|/)" + re.escape(l) + r"(/|$)", f) for l in lots)
            if (nom in reserve and dans_ses_lots) or f in reserve or any(f.startswith(p) for p in dossiers):
                conflits.append((f, c[0]))
    for f, qui in conflits:
        print("✘ %s est réservé par « %s »" % (f, qui))
    print("%d fichier(s) de la branche %s ; %d réservé(s) par une autre session" % (len(fichiers), branche, len(conflits)))
    return 1 if conflits else 0


def main():
    a = sys.argv[1:]
    if "--reserver" in a:
        i = a.index("--reserver")
        return reserver(a[i + 1] if i + 1 < len(a) else "")
    if "--verifier" in a:
        return verifier()
    return lire("--ouverture" in a)


if __name__ == "__main__":
    sys.exit(main())
