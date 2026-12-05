#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `_outils/chantiers_en_cours.py` (clé de voûte n°383) : un dépôt git jetable, sa branche `relais`, deux
sessions qui réservent, une branche qui touche un fichier réservé par l'autre.

    python3 _outils/tests_chantiers_en_cours.py

Codes de sortie (n°299) : 0 tout est vert · 1 un cas a échoué · 2 le banc n'a pas pu tourner (git absent…).
"""
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
OUTIL = os.path.join(ICI, "chantiers_en_cours.py")
TABLEAU = """# Chantiers en cours

| Session (début) | Chantier | Branche(s) | Réserve (fichiers, séquences, numéros) | État (mise à jour) |
|---|---|---|---|---|
| Session A | voix | `fable/a` | `_outils/voix_consignes/`, `sequence_5e_C4.1.html` | en cours |
| Session Z | ancien | `fable/z` | `vieux.html` | fini (#1) |
| Session C | voix d'une animation | `fable/c` | 3e_C1.5 : `voix.json` de l'animation, `SOURCES_MEDIAS.md` | en cours |
"""


def sh(*args, cwd):
    return subprocess.run(list(args), cwd=cwd, capture_output=True, text=True)


def main():
    if not shutil.which("git"):
        print("git absent : le banc n'a pas pu tourner.")
        return 2
    echecs = []
    with tempfile.TemporaryDirectory() as d:
        nu, travail = os.path.join(d, "origine.git"), os.path.join(d, "travail")
        sh("git", "init", "-q", "--bare", nu, cwd=d)
        sh("git", "clone", "-q", nu, travail, cwd=d)
        for k, v in (("user.name", "Banc"), ("user.email", "banc@exemple.org")):
            sh("git", "config", k, v, cwd=travail)
        os.makedirs(os.path.join(travail, "_outils"))
        shutil.copy(OUTIL, os.path.join(travail, "_outils"))
        open(os.path.join(travail, "README.md"), "w").write("x\n")
        sh("git", "add", "-A", cwd=travail)
        sh("git", "commit", "-q", "-m", "départ", cwd=travail)
        sh("git", "push", "-q", "origin", "HEAD:main", cwd=travail)
        sh("git", "checkout", "-q", "--orphan", "relais", cwd=travail)
        sh("git", "rm", "-rq", "--cached", ".", cwd=travail)
        open(os.path.join(travail, "CHANTIERS_EN_COURS.md"), "w", encoding="utf-8").write(TABLEAU)
        sh("git", "add", "CHANTIERS_EN_COURS.md", cwd=travail)
        sh("git", "commit", "-q", "-m", "relais", cwd=travail)
        sh("git", "push", "-q", "origin", "HEAD:relais", cwd=travail)
        sh("git", "checkout", "-q", "-f", "-B", "fable/b", "origin/main", cwd=travail)
        sh("git", "fetch", "-q", "origin", cwd=travail)
        outil = os.path.join(travail, "_outils", "chantiers_en_cours.py")
        lancer = lambda *a: subprocess.run([sys.executable, "-I", outil, *a], cwd=travail, capture_output=True, text=True)

        r = lancer("--ouverture")
        if r.returncode != 0 or "Session A" not in r.stdout or "Session Z" in r.stdout:
            echecs.append("--ouverture : la ligne en cours doit se lire, la ligne finie non (code %d)" % r.returncode)

        r = lancer("--reserver", "Session B|allègement|`fable/b`|`sequence_3e_C7.html`|en cours")
        if r.returncode != 0:
            echecs.append("--reserver a échoué : " + (r.stderr or r.stdout).strip())
        r = lancer("--reserver", "Session B|allègement|`fable/b`|`sequence_3e_C7.html`, `n°390`|en cours (2)")
        montre = sh("git", "show", "origin/relais:CHANTIERS_EN_COURS.md", cwd=travail).stdout
        if montre.count("| Session B |") != 1 or "en cours (2)" not in montre:
            echecs.append("une deuxième réservation de la même session doit remplacer sa ligne, pas en ajouter une")
        if lancer("--reserver", "trop|peu").returncode != 2:
            echecs.append("--reserver avec des champs manquants ne rend pas 2")

        # La branche fable/b touche un fichier réservé par la session A, et un fichier libre.
        os.makedirs(os.path.join(travail, "_outils", "voix_consignes"))
        open(os.path.join(travail, "_outils", "voix_consignes", "x.py"), "w").write("# x\n")
        open(os.path.join(travail, "libre.html"), "w").write("<p>libre</p>\n")
        # Session C réserve le SOURCES_MEDIAS.md de 3e_C1.5 : celui de 4e_C9.1 reste libre (faux conflit du 05/12/2026).
        for lot in ("4e_C9.1", "3e_C1.5"):
            os.makedirs(os.path.join(travail, "t", lot))
            open(os.path.join(travail, "t", lot, "SOURCES_MEDIAS.md"), "w").write("# sources\n")
        sh("git", "add", "-A", cwd=travail)
        sh("git", "commit", "-q", "-m", "travail", cwd=travail)
        r = lancer("--verifier")
        if r.returncode != 1 or "_outils/voix_consignes/x.py" not in r.stdout or "libre.html" in r.stdout:
            echecs.append("--verifier : attendu un conflit sur le dossier réservé par A, aucun sur libre.html "
                          "(code %d) : %s" % (r.returncode, r.stdout.strip()))
        if "t/3e_C1.5/SOURCES_MEDIAS.md" not in r.stdout or "t/4e_C9.1/SOURCES_MEDIAS.md" in r.stdout:
            echecs.append("--verifier : un nom de fichier réservé dans un lot (3e_C1.5) ne vaut que dans ce lot : %s"
                          % r.stdout.strip())

        # Plus de relais joignable : --ouverture ne bloque jamais, la lecture simple sort à 2 sans copie locale.
        sh("git", "remote", "set-url", "origin", os.path.join(d, "absent.git"), cwd=travail)
        sh("git", "update-ref", "-d", "refs/remotes/origin/relais", cwd=travail)
        if lancer("--ouverture").returncode != 0:
            echecs.append("--ouverture sans réseau ni copie doit sortir à 0 (ne jamais bloquer une session)")
        if lancer().returncode != 2:
            echecs.append("la lecture sans tableau doit sortir à 2 (n°299)")

    if echecs:
        print("✘ tests_chantiers_en_cours : %d échec(s)" % len(echecs))
        for e in echecs:
            print("  - " + e)
        return 1
    print("✔ tests_chantiers_en_cours : 8 cas verts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
