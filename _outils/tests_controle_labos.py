#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `controle_labos.py` : des pages fabriquées, bonnes et fautives (19/12/2026).

    python3 _outils/tests_controle_labos.py

CODES DE SORTIE (n°299) : 0 tout passe · 1 un test échoue · 2 le banc n'a pas pu tourner.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
CONTROLE = ICI / "controle_labos.py"
RESULTATS = []


def test(nom, ok, detail=""):
    RESULTATS.append(bool(ok))
    print(("✅ " if ok else "❌ ") + f"{len(RESULTATS):02d} · {nom}" + (f" — {detail}" if detail and not ok else ""))


def page(corps):
    return ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>t</title>'
            '<style>.seance-panel{display:none}.seance-panel.active{display:block}.feedback{display:none}.feedback.show{display:block}</style></head><body><main>'
            + corps + "</main></body></html>")


SEANCE = '<section class="card" id="rp-act1"><h2>Séance 1 — Le titre</h2><p>Une activité.</p><input type="text" id="a"></section>'
LABO = ('<details class="sc-lab"><summary>{titre}</summary><p>Un labo.</p><button type="button" id="v">✔ Vérifier</button>'
        '<p class="{classe}" id="fb" role="status"></p>'
        "<script>document.getElementById('v').addEventListener('click',function(){{var f=document.getElementById('fb');f.textContent='Voici le retour du labo.';{montre}}});</script></details>")
CAS = {
    "sequence_bonne.html": '<div class="seance-panel active" id="s1">' + SEANCE + LABO.format(titre="Labo des capteurs · facultatif · environ 10 min", classe="feedback", montre="f.classList.add('show');") + "</div>",
    "sequence_labo_en_tete.html": '<div class="seance-panel active" id="s1">' + LABO.format(titre="Labo des capteurs · facultatif · environ 10 min", classe="retour", montre="") + SEANCE + "</div>",
    "sequence_labo_sans_annonce.html": '<div class="seance-panel active" id="s1">' + SEANCE + LABO.format(titre="Laboratoire des capteurs", classe="retour", montre="") + "</div>",
    "sequence_bouton_muet.html": '<div class="seance-panel active" id="s1">' + SEANCE + LABO.format(titre="Labo des capteurs · facultatif · environ 10 min", classe="feedback", montre="") + "</div>",
    "sequence_au_labo.html": '<div class="seance-panel active" id="s1">' + SEANCE + '<details><summary>🅰 Version Filius (au labo, avec le professeur)</summary><p>Une version.</p></details></div>',
}


def jouer(fichier, *options):
    r = subprocess.run([sys.executable, str(CONTROLE), str(fichier), *options], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def main():
    travail = Path(tempfile.mkdtemp(prefix="tests_controle_labos_"))
    try:
        for nom, corps in CAS.items():
            (travail / nom).write_text(page(corps), encoding="utf-8")
        code, sortie = jouer(travail / "sequence_bonne.html")
        test("une séance qui s'ouvre sur ses activités, un labo annoncé : rien à signaler", code == 0 and "L1 0" in sortie and "L2 0" in sortie, sortie[-200:])
        code, sortie = jouer(travail / "sequence_labo_en_tete.html")
        test("L1 : un labo au-dessus du titre de la séance est refusé", code == 1 and "✘ L1" in sortie and "details.sc-lab" in sortie, sortie[-300:])
        code, sortie = jouer(travail / "sequence_labo_sans_annonce.html")
        test("L2 : un labo qui ne dit ni « facultatif » ni sa durée est refusé", code == 1 and "✘ L2" in sortie and "une durée en minutes" in sortie, sortie[-300:])
        code, sortie = jouer(travail / "sequence_au_labo.html")
        test("L2 : « au labo, avec le professeur » n'est pas un labo", code == 0, sortie[-300:])
        code, sortie = jouer(travail / "dossier_vide_qui_n_existe_pas")
        test("aucune page lue : le contrôle le dit (sortie 2), il ne passe pas au vert", code == 2 and "EN PANNE" in sortie, f"code {code}")
        try:
            import playwright  # noqa: F401
            code, sortie = jouer(travail / "sequence_bouton_muet.html", "--navigateur")
            test("L3 : un bouton « Vérifier » qui écrit dans un élément masqué est refusé", code == 1 and "✘ L3" in sortie and "masqué" in sortie, sortie[-300:])
            code, sortie = jouer(travail / "sequence_bonne.html", "--navigateur")
            test("L3 : le même bouton, quand son message s'affiche, passe", code == 0 and "L3 0" in sortie, sortie[-300:])
        except ImportError:
            print("ℹ Non joué : L3 (Playwright absent).")
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    print(f"\n{sum(RESULTATS)} / {len(RESULTATS)}")
    return 0 if all(RESULTATS) else 1


if __name__ == "__main__":
    sys.exit(main())
