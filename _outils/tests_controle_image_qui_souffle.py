#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de `controle_image_qui_souffle.py` et `extraire_texte_lecture.py`, sur des pages fabriquées.

    python3 _outils/tests_controle_image_qui_souffle.py      # 0 vert · 1 un cas échoue (n°299)
"""
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
Q = '{c:"C1",n:"n",q:"%s",\n %so:[%s],r:%d,\n expl:"e"}'
SVG = '<svg xmlns="http://www.w3.org/2000/svg"><title>%s</title>%s</svg>'


def banque(*qs):
    return '<!doctype html><html><head></head><body><script>\nconst QUESTIONS = [\n' + ",\n".join(qs) + '\n];\n</script></body></html>'


def main():
    ok = total = 0

    def cas(titre, vrai):
        nonlocal ok, total
        total += 1
        ok += bool(vrai)
        print(("  ✔ " if vrai else "  ✘ ") + titre)

    def lancer(script, *a):
        r = subprocess.run([sys.executable, os.path.join(ICI, script), *a], capture_output=True, text=True)
        return r.returncode, r.stdout

    with tempfile.TemporaryDirectory() as d:
        ecrire = lambda n, t: open(os.path.join(d, n), "w", encoding="utf-8").write(t)
        ecrire("verdict.svg", SVG % ("Chaîne", "<text>Chaque étape ajoute une incertitude,</text><text>aucune ne la retire</text>"))
        ecrire("releve.svg", SVG % ("Relevé", "<text>Lundi 12 °C</text><text>Mardi 15 °C</text>"))
        ecrire("corrige_chaine.svg", SVG % ("Chaîne", "<text>rien</text>"))
        ecrire("carte_a_corriger.svg", SVG % ("Carte", "<text>rien</text>"))
        img = lambda n, alt="": 'img:{src:"%s",alt:"%s"},\n ' % (n, alt)
        P = '"ajoute une incertitude, aucune ne la retire","rend le calcul exact","ne change rien au résultat","supprime les erreurs"'

        def un(*qs, strict=False):
            ecrire("qcm_a.html", banque(*qs))
            return lancer("controle_image_qui_souffle.py", os.path.join(d, "qcm_a.html"), *(["--strict"] if strict else []))

        c, o = un(Q % ("Chaque étape…", img("verdict.svg"), P, 0))
        cas("I1 la bonne réponse écrite dans l'image, même coupée sur deux lignes", "I1 question 1" in o and c == 0)
        cas("--strict rend 1", un(Q % ("Chaque étape…", img("verdict.svg"), P, 0), strict=True)[0] == 1)
        cas("un relevé qui donne des données ne sort pas", "⚠" not in un(Q % ("Que montre-t-il ?", img("releve.svg"), P, 0))[1])
        cas("I1 lit aussi la description", "⚠ I1" in un(Q % ("q", img("photo.png", "Chaque étape ajoute une incertitude, et aucune ne la retire."), P, 0))[1])
        cas("la mauvaise réponse dans l'image n'est pas signalée", "⚠ I1" not in un(Q % ("q", img("verdict.svg"), P, 1))[1])
        cas("I2 une image de corrigé", "⚠ I2" in un(Q % ("q", img("corrige_chaine.svg"), P, 0))[1])
        cas("« à corriger » n'est pas « corrigé »", "⚠ I2" not in un(Q % ("q", img("carte_a_corriger.svg"), P, 0))[1])
        cas("I3 des capitales dans la seule bonne réponse", "⚠ I3" in un(Q % ("q", "", '"il vole SUR la zone","il vole sur le côté","b","d"', 0))[1])
        cas("un sigle n'est pas signalé", "⚠ I3" not in un(Q % ("q", "", '"la licence CC BY NCA","sans licence","b","d"', 0))[1])
        ecrire("vide.html", "<p>rien</p>")
        cas("sortie 2 sans banque lue (n°299)", lancer("controle_image_qui_souffle.py", os.path.join(d, "vide.html"))[0] == 2)

        ecrire("sequence_x.html", '<html><head><style>x</style></head><body>\n<h2>Titre</h2>\n<script>var secret=1;\nconst att = {"a1":"oui"};</script>\n<p>Une\u00a0<b>phrase</b>.</p><img src="a.png" alt="un vélo"></body></html>')
        v = os.path.join(d, "vers")
        c, _ = lancer("extraire_texte_lecture.py", os.path.join(d, "sequence_x.html"), "--vers", v)
        t = open(os.path.join(v, os.listdir(v)[0]), encoding="utf-8").read()
        cas("extraction : texte, numéro de ligne, description, réponses attendues ; pas le script",
            c == 0 and "## Titre" in t and "5: Une phrase . [IMAGE : un vélo]".replace(" .", ".") in t and 'att = {"a1"' in t and "secret" not in t)
        cas("extraction : --vers obligatoire (sortie 2)", lancer("extraire_texte_lecture.py", d)[0] == 2)
    print("%s banc : %d / %d cas" % ("✅" if ok == total else "✘", ok, total))
    return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
