# -*- coding: utf-8 -*-
"""Pose (ou met à jour) le bloc « les numéros d'un film se touchent » — clé de voûte n°392 (20/12/2026).

    python3 _outils/film_reperes/poser.py                 # toutes les pages des thèmes qui montrent un film de reperes.json
    python3 _outils/film_reperes/poser.py <page.html>…    # ces pages
    python3 _outils/film_reperes/poser.py --verifier      # rien n'est écrit : sortie 1 si un bloc manque ou n'est pas à jour

Une page est concernée quand son source nomme une affiche de `reperes.json` (en attribut `poster`, ou dans le script
qui change d'affiche). Le bloc va juste avant `</body>`, entre deux marqueurs : le style, les positions des seules
affiches de la page (JSON), le script. Rien d'autre dans la page n'est touché.

Sortie : 0 rien à faire ou fait · 1 (--verifier) un bloc manque ou diffère · 2 aucune page lue (n°299).
"""
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
DEBUT = "<!-- film-reperes v1 : début — les numéros du film se touchent (n°392) ; source unique : _outils/film_reperes/ (poser.py). Ne pas le modifier dans la page. -->"
FIN = "<!-- film-reperes v1 : fin -->"
BLOC_RE = re.compile(r"\n?<!-- film-reperes [^ ]+ : début.*?<!-- film-reperes [^ ]+ : fin -->", re.S)


def donnees():
    d = json.loads((ICI / "reperes.json").read_text(encoding="utf-8"))
    return {k: v for k, v in d.items() if not k.startswith("_")}


def bloc(affiches):
    css = (ICI / "reperes.css").read_text(encoding="utf-8").strip()
    js = (ICI / "reperes.js").read_text(encoding="utf-8").strip()
    j = json.dumps(affiches, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    return "\n".join([DEBUT, "<style>", css, "</style>",
                      '<script type="application/json" id="film-reperes-donnees">' + j + "</script>",
                      "<script>", js, "</script>", FIN])


def affiches_de(html, D):
    sans = BLOC_RE.sub("", html)
    if "<video" not in sans and 'class="o3d"' not in sans:      # une image fixe d'un QCM (« sans leur nom ») n'est pas un film
        return {}
    return {k: D[k] for k in sorted(D) if re.search(r'["/]' + re.escape(k) + r'"', sans)}


def poser_texte(html, D=None):
    """Le texte de la page avec son bloc à jour (ou sans bloc si elle ne montre aucune affiche) : pour un générateur
    de pages (n°283), qui l'appelle avant d'écrire sa page."""
    a = affiches_de(html, D or donnees())
    html = BLOC_RE.sub("", html)
    if not a:
        return html
    i = html.rfind("</body>")
    return html[:i] + bloc(a) + "\n" + html[i:]


def pages():
    for t in sorted(RACINE.glob("theme-*")):
        for p in sorted(t.rglob("*.html")):
            if "_archive" not in p.parts:
                yield p


def main(argv):
    verifier = "--verifier" in argv
    cibles = [pathlib.Path(a) for a in argv if not a.startswith("--")] or list(pages())
    D = donnees()
    lues = ecrites = refus = 0
    for p in cibles:
        html = p.read_text(encoding="utf-8")
        a = affiches_de(html, D)
        lues += 1
        if not a:
            continue
        neuf = bloc(a)
        anciens = BLOC_RE.findall(html)
        if anciens and len(anciens) == 1 and anciens[0].strip() == neuf.strip():
            continue
        if verifier:
            print("✘ %s : bloc %s" % (p, "absent" if not anciens else "pas à jour"))
            refus += 1
            continue
        html = BLOC_RE.sub("", html)
        i = html.rfind("</body>")
        html = html[:i] + neuf + "\n" + html[i:]
        p.write_text(html, encoding="utf-8")
        ecrites += 1
        print("✎ %s : %s" % (p, ", ".join(a)))
    if lues == 0:
        print("⛔ aucune page lue : ce contrôle n'a rien vérifié (n°299)")
        return 2
    print("%d page(s) lue(s) · %d écrite(s)%s" % (lues, ecrites, " · %d à reprendre" % refus if verifier else ""))
    return 1 if refus else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
