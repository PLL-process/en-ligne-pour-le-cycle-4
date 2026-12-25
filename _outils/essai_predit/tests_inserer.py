#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc d'`inserer.py` : corriger la source d'un essai prédit n'efface plus ce que d'autres outils ont posé dans la page.

    python3 _outils/essai_predit/tests_inserer.py        (0 tout passe · 1 un échec)
"""
import contextlib
import io
import pathlib
import sys
import tempfile

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import inserer  # noqa: E402

echecs, n = [], 0


def cas(nom, ok, detail=""):
    global n
    n += 1
    print(("✅ " if ok else "❌ ") + nom + (" — %s" % detail if detail and not ok else ""))
    if not ok:
        echecs.append(nom)


def lancer(*a):
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        code = inserer.main([str(x) for x in a])
    return code, s.getvalue()


BLOC = '<div class="activite">\n  <p class="consigne"><b>Consigne :</b> prévois, puis essaie.</p>\n</div>'
VOIX = '<button type="button" class="voix-consigne" data-voix="voix/c1" aria-pressed="false" aria-label="Écouter la consigne">🔊 <span class="vc-txt">Écouter</span></button>'
PAGE = '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>x</title></head><body>\n<!-- ep:ep-x : début -->\n%s\n<!-- ep:ep-x : fin -->\n</body></html>'

with tempfile.TemporaryDirectory() as tmp:
    d = pathlib.Path(tmp)
    src, page = d / "ep-x.ep", d / "page.html"

    def jouer(bloc_page, bloc_source, *options):
        page.write_text(PAGE % bloc_page, encoding="utf-8")
        src.write_text(bloc_source + "\n", encoding="utf-8")
        code, sortie = lancer(page, src, "--avant", "rien", *options)
        return code, sortie, page.read_text(encoding="utf-8")

    dite = BLOC.replace('<p class="consigne">', '<p class="consigne">' + VOIX)
    c, s, t = jouer(dite, BLOC)
    cas("mêmes mots : la voix posée dans la page reste", c == 0 and VOIX in t, s)
    neuf = BLOC.replace("prévois, puis essaie", "prévois, essaie, puis compare")
    c, s, t = jouer(dite, neuf)
    cas("source changée, page avec sa voix : refusé (sortie 1), page intacte", c == 1 and VOIX in t and "compare" not in t, s)
    cas("… et le refus nomme ce qui serait perdu", "🔊" in s, s)
    c, s, t = jouer(dite, neuf, "--perdre-les-couches")
    cas("--perdre-les-couches : réécrit, et dit ce qu'il faut reposer", c == 0 and "compare" in t and "reposer" in s, s)
    c, s, t = jouer(BLOC, neuf)
    cas("source changée, page sans rien de plus : mise à jour", c == 0 and "compare" in t, s)
    cas("le film et l'objet 3D posés dans l'essai ne comptent pas comme un écart",
        inserer.nu(BLOC.replace("</div>", '<details class="o3d-volet"><summary>En 3D</summary><details><p>x</p></details></details></div>')) == inserer.nu(BLOC))

print("\n%d / %d" % (n - len(echecs), n))
sys.exit(1 if echecs else 0)
