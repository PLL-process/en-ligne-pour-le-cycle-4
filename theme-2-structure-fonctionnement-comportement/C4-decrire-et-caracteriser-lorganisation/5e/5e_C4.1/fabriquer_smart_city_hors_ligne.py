#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fabrique la version autonome de la séquence du lampadaire : UN fichier HTML, sans Internet ni dossier.

    python3 fabriquer_smart_city_hors_ligne.py [--out DOSSIER]

Depuis le 19/12/2026, l'emballage est celui de l'outil commun du dépôt, `_outils/fichier_autonome/empaqueter.py`
(skill `fichier-autonome`) : ce script ne garde que ce qui est propre au lot — le nom du fichier remis à Pascal et la page
jointe en plus du QCM et du lexique (le sujet d'évaluation). L'ancien emballage, écrit pour cette seule page, oubliait
l'image du lampadaire 3D au téléphone (`srcset`) et laissait le fichier Packet Tracer se télécharger sans son `.pkt`.

Le fichier produit ne se verse pas au dépôt (11 Mo) et ne se corrige pas à la main : on corrige la page, on refabrique.
Puis on le vérifie : `python3 _outils/fichier_autonome/banc.py <fichier>` et `python3 tests_smart_city_lab.py <fichier>`.
"""
import argparse
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "_outils" / "fichier_autonome"))
import empaqueter  # noqa: E402

PAGE = "sequence_5e_C4.1-C4.8_lampadaire_intelligent.html"
NOM = "5e_C4.1-C4.8_Lampadaire_Intelligent_ULTRA_PREMIUM_OFFLINE.html"


def main():
    cli = argparse.ArgumentParser(description="Assembler la séquence du lampadaire en un seul fichier HTML autonome.")
    cli.add_argument("--out", type=Path, default=Path.cwd() / "_sortie")
    a = cli.parse_args()
    code, _ = empaqueter.emballer(ICI / PAGE, a.out, NOM, avec=("smart-city-lab-evaluation.html",))
    return code


if __name__ == "__main__":
    sys.exit(main())
