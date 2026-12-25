#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `rapport_audit.py` : aucun contrôle de `_outils/` n'échappe à l'audit.

    python3 _outils/tests_rapport_audit.py        (0 tout passe · 1 un échec)

Le 24/12/2026, 38 contrôles n'étaient dans aucune liste de l'audit hebdomadaire. Six étaient rouges : des corrections sans
raison, un lexique en retard sur son QCM, un Bonus sans corrigé… Personne ne les lançait.
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import rapport_audit as R  # noqa: E402

echecs = []


def cas(nom, ok, detail=""):
    print(("✅ " if ok else "❌ ") + nom + (" — %s" % detail if detail and not ok else ""))
    if not ok:
        echecs.append(nom)


rapides, navigateur = R.tous_les_controles()
tous = rapides + navigateur
presents = [f for f in os.listdir(ICI) if re.fullmatch(r"(?:controle|verif(?:ier)?)_\w+\.(?:py|mjs)", f)]
manque = sorted(f for f in presents if f not in tous and f not in R.HORS_AUDIT)
cas("chaque contrôle de _outils/ est lancé par l'audit, ou écarté avec sa raison", not manque, ", ".join(manque))
cas("aucun n'est lancé deux fois", len(set(tous)) == len(tous), ", ".join(sorted({f for f in tous if tous.count(f) > 1})))
cas("chaque contrôle inscrit existe", all(os.path.isfile(os.path.join(ICI, f)) for f in tous), ", ".join(f for f in tous if not os.path.isfile(os.path.join(ICI, f))))
cas("ce qui est écarté existe, et dit pourquoi", all(os.path.isfile(os.path.join(ICI, f)) and len(r) > 15 for f, r in R.HORS_AUDIT.items()))
cas("un contrôle au navigateur (.mjs) attend --complet", not [f for f in rapides if f.endswith(".mjs") and f not in R.CONTROLES_PY])
print("\n%d / 5" % (5 - len(echecs)))
sys.exit(1 if echecs else 0)
