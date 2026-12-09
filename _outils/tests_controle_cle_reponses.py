#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests_controle_cle_reponses.py — un contrôle se prouve par ce qu'il relève, et par ce qu'il laisse passer.

Ce banc joue `controle_cle_reponses.py` (mesure en essai, veille du 09/12/2026) sur des clés et des pages fabriquées :
chaque motif (M1 à M5) relevé une fois, une clé au sort laissée passer, un QCM du gabarit maison lu, une séquence à
boutons radio lue dans l'ordre de la page, une séquence qui mélange au chargement ignorée, les codes 0/1/2.

Usage : python3 _outils/tests_controle_cle_reponses.py
Sortie : 0 tout est vert · 1 un cas a échoué · 2 le banc n'a pas pu tourner (n°299).
"""
import os
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

QCM = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>q</title></head><body><script>
const QUESTIONS = [
{c:"5e_C4.1",n:"n1",q:"Q1 ?",o:["a","b","c","d"],r:0,expl:"e"},
{c:"5e_C4.1",n:"n2",q:"Q2 ?",o:["a","b","c","d"],r:1,expl:"e"},
{c:"5e_C4.1",n:"n3",q:"Q3 ?",o:["a","b","c","d"], r:2,expl:"e"},
{c:"5e_C4.1",n:"n4",q:"Q4 ?",o:["a","b","c","d"],
 r:3,expl:"e"},
{c:"5e_C4.1",n:"n5",q:"Q5 ?",o:["a","b","c"],r:0,expl:"e"},
{c:"5e_C4.1",n:"n6",q:"Q6 ?",o:["a","b","c"],r:1,expl:"e"},
{c:"5e_C4.1",n:"n7",q:"Q7 ?",o:["a","b"],r:1,expl:"e"},
];
</script></body></html>"""

GROUPE = """<fieldset class="qcm-groupe" id="g%d"><legend>Q%d</legend>
<div class="qcm-option"><input type="radio" name="g%d" id="g%d__1" value="un"><label for="g%d__1">un</label></div>
<div class="qcm-option"><input type="radio" name="g%d" id="g%d__2" value="deux"><label for="g%d__2">deux</label></div>
<div class="qcm-option"><input type="radio" name="g%d" id="g%d__3" value="trois"><label for="g%d__3">trois</label></div>
</fieldset>"""


def sequence(cle, melange=False):
    corps = "".join(GROUPE % ((i, i) + (i,) * 9) for i in range(len(cle)))
    att = ", ".join('g%d: "%s"' % (i, ["un", "deux", "trois"]["ABC".index(c)]) for i, c in enumerate(cle))
    script = "const att = {%s};" % att + (" propositions.sort(() => Math.random() - 0.5);" if melange else "")
    return ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>s</title></head><body>%s<script>%s</script>'
            "</body></html>" % (corps, script))


def lancer(*args):
    p = subprocess.run([sys.executable, "-I", os.path.join(ICI, "controle_cle_reponses.py"), *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    if not os.path.isfile(os.path.join(ICI, "controle_cle_reponses.py")):
        print("Fichier introuvable : controle_cle_reponses.py")
        return 2
    import controle_cle_reponses as C
    echecs = []
    for cle, code, n in (("ABBBBC", "M1", 1), ("CABCDA", "M2", 1), ("DCBAAB", "M2", 1), ("ACACAB", "M3", 1),
                         ("ACBACBD", "M4", 1), ("AABABAC", "M5", 1), ("BBBBBB", "M1", 3)):
        if C.motifs(cle)[code] != n:
            echecs.append("« %s » devait porter %d %s, en porte %d" % (cle, n, code, C.motifs(cle)[code]))
    if sum(C.motifs("CADBDACBADCB").values()):
        echecs.append("une clé sans motif fort en porte un : %s" % dict(C.motifs("CADBDACBADCB")))
    moy, seuil = C.repere_hasard([4] * 30)
    if not (0.9 < moy < 1.8 and 2 <= seuil <= 5):
        echecs.append("repère du hasard inattendu : moyenne %.2f, seuil %d" % (moy, seuil))
    if C.repere_hasard([4] * 30) != C.repere_hasard([4] * 30):
        echecs.append("le repère du hasard n'est pas rejouable")
    r = C.cle_qcm(QCM)
    if r != ("ABCDABB", [4, 4, 4, 4, 3, 3, 2]):
        echecs.append("clé du QCM inattendue : %s" % (r,))
    r = C.cle_sequence(sequence("ABCABC"))
    if r != ("ABCABC", [3] * 6):
        echecs.append("clé de la séquence inattendue : %s" % (r,))
    if C.cle_sequence(sequence("ABCABC", melange=True)) is not None:
        echecs.append("une séquence qui mélange au chargement a reçu une clé")
    with tempfile.TemporaryDirectory() as d:
        qcm = os.path.join(d, "qcm_essai.html")
        seq = os.path.join(d, "sequence_essai.html")
        open(qcm, "w", encoding="utf-8").write(QCM)
        open(seq, "w", encoding="utf-8").write(sequence("ABCABCABCABCABCABC"))
        code, sortie = lancer(qcm, seq, "--muet")
        if code != 0 or "2 clé(s) lues (1 QCM, 1 séquence(s))" not in sortie or "clés signalées ⚠ : 1" not in sortie:
            echecs.append("mesure sur deux pages : code %d, sortie « %s »" % (code, sortie.strip()[:200]))
        code, _ = lancer(qcm, seq, "--strict", "--muet")
        if code != 1:
            echecs.append("--strict devait sortir 1 (une clé signalée), sort %d" % code)
        code, _ = lancer(qcm, "--strict", "--muet")
        if code != 0:
            echecs.append("--strict sur un QCM sans motif devait sortir 0, sort %d" % code)
        code, _ = lancer(os.path.join(d, "absente.html"), "--muet")
        if code != 2:
            echecs.append("rien lu devait sortir 2, sort %d" % code)
    if echecs:
        print("✘ tests_controle_cle_reponses :\n  - " + "\n  - ".join(echecs))
        return 1
    print("✔ tests_controle_cle_reponses : 16 cas verts (M1 à M5, hasard rejouable, QCM, séquence, mélange ignoré, codes 0/1/2)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
