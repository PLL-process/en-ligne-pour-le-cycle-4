#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le banc de `controle_histoire_inventee.py` (n°111), sur des pages fabriquées. Sortie : 0 si tout passe, 1 sinon."""
import contextlib
import io
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import controle_histoire_inventee as C  # noqa: E402

RECIT = ("<section class='card'><h2>📖 Situation déclenchante</h2><div class='declencheur'><p>%s</p></div>"
         "<figure><figcaption>Le jardin. <i>%sImage générée par IA.</i></figcaption></figure></section>")
MAIRIE = "La mairie de Sainte-Luce écrit à votre classe."
CAS = [
    ("un récit muet est refusé", RECIT % (MAIRIE, ""), 1),
    ("la mention dans la légende suffit", RECIT % (MAIRIE, "Histoire inventée pour l'exercice. "), 0),
    ("l'apostrophe courbe aussi", RECIT % (MAIRIE, "Histoire inventée pour l’exercice. "), 0),
    ("la tournure du thème 1", RECIT % (MAIRIE + " Toutes les données sont <b>simulées</b>, construites pour l'exercice.", ""), 0),
    ("une équipe fictive", RECIT % ("Une équipe scolaire fictive prépare un service.", ""), 0),
    ("un récit qui commence par « Imagine »", RECIT % ("Imagine&nbsp;: un ami publie une photo de toi.", ""), 0),
    ("« imagine » ailleurs dans la page ne compte pas", RECIT % (MAIRIE, "") + "<section><p>Imagine que tu sois le capteur.</p></section>", 1),
    ("« trace fictive » d'un exercice ne dit rien du récit", RECIT % (MAIRIE, "") + "<section><p>Deux relevés fictifs au banc.</p></section>", 1),
    ("« ce ne sont pas des données inventées pour l'exercice » dit le contraire", RECIT % (MAIRIE + " Ce ne sont pas des données inventées pour l'exercice.", ""), 1),
    ("un mot caché dans un script ne compte pas", RECIT % (MAIRIE, "") + "<script>var t='Histoire inventée pour l\\'exercice.'</script>", 1),
    ("une page sans récit d'ouverture n'est pas jugée", "<section><h2>Séance 3</h2><p>Programme.</p></section>", 0),
]


def jouer(contenu):
    with tempfile.TemporaryDirectory() as d:
        if contenu is not None:
            with open(os.path.join(d, "sequence_essai.html"), "w", encoding="utf-8") as f:
                f.write("<!DOCTYPE html><html lang='fr'><body>%s</body></html>" % contenu)
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(sortie):
            code = C.main([d])
    return code, sortie.getvalue().strip()


if __name__ == "__main__":
    rates = []
    for titre, contenu, attendu in CAS + [("un dossier sans séquence : en panne", None, 2)]:
        code, dit = jouer(contenu)
        if code != attendu:
            rates.append("%s : code %s, attendu %s — %s" % (titre, code, attendu, dit))
    for r in rates:
        print("✘", r)
    print("══ controle_histoire_inventee : %d / %d ══" % (len(CAS) + 1 - len(rates), len(CAS) + 1))
    sys.exit(1 if rates else 0)
