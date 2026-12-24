#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""couches_posees.py — un générateur n'efface pas en silence ce qu'un autre outil a posé après lui (24/12/2026).

Le constat : trois générateurs, relancés, retiraient des pages les boutons 🔊 des consignes (n°379), les mots en relief
(n°398), les réponses justifiées et les démonstrations (n°394), posés depuis par d'autres outils — sans un mot. Personne ne
l'aurait vu avant la classe.

Pour un générateur, avant d'écrire une page :

    import couches_posees
    if couches_posees.refuser(chemin, nouveau_contenu, forcer="--perdre-les-couches" in sys.argv):
        continue            # la page n'est pas écrite ; la raison est affichée

`refuser` compare la page déjà écrite et la nouvelle, couche par couche. Rien à perdre : il ne dit rien, la page s'écrit.
Avec `forcer`, la page s'écrit, et l'outil dit ce qu'il faut reposer ensuite.

    python3 _outils/couches_posees.py <page.html> …      # ce que porte une page, couche par couche
"""
import pathlib
import re
import sys

#: ce que d'autres outils posent dans une page déjà écrite : (son nom, ce qui le reconnaît, l'outil qui le repose)
COUCHES = (
    ("boutons 🔊", re.compile(r'<button type="button" class="voix-(?:consigne|lent)"[^>]*>.*?</button>', re.S),
     "_outils/voix_consignes/poser.py"),
    ("réponses justifiées", re.compile(r"\n?<!-- questions-394 « [^»]+ » : début.*?<!-- questions-394 « [^»]+ » : fin -->", re.S),
     "_outils/demonstration/questions.py"),
    ("démonstrations", re.compile(r"\n?<!-- demonstration-394 « [^»]+ » : début.*?<!-- demonstration-394 « [^»]+ » : fin -->", re.S),
     "_outils/demonstration/poser.py"),
    ("mots en relief", re.compile(r'<(?:b|strong|span)\b[^>]*\bdata-relief="[^>]*>'), "skill mots-en-relief"),
)


def compter(source):
    """{nom de la couche : combien} dans une page ou un morceau de page."""
    return {nom: len(motif.findall(source)) for nom, motif, _ in COUCHES}


def a_reposer(ancien, neuf):
    """Ce que `neuf` n'a plus et que `ancien` avait, dit avec l'outil qui le repose ; vide si rien."""
    avant, apres = compter(ancien), compter(neuf)
    return ["%s : %d (%s)" % (nom, avant[nom] - apres[nom], outil) for nom, _, outil in COUCHES if avant[nom] > apres[nom]]


def refuser(chemin, neuf, forcer=False):
    """Vrai si écrire `neuf` à la place de la page `chemin` effacerait ce que d'autres outils y ont posé (et le dit)."""
    chemin = pathlib.Path(chemin)
    if chemin.suffix != ".html" or not chemin.is_file():
        return False
    pertes = a_reposer(chemin.read_text(encoding="utf-8"), neuf)
    if not pertes:
        return False
    if forcer:
        print("  ⚠ %s : à reposer maintenant — %s" % (chemin.name, " · ".join(pertes)))
        return False
    print("  ⛔ %s : pas écrite, elle perdrait — %s. Pour l'écrire quand même : --perdre-les-couches, puis reposer."
          % (chemin.name, " · ".join(pertes)))
    return True


def main(argv):
    pages = [pathlib.Path(x) for x in argv if not x.startswith("--")]
    if not pages:
        print(__doc__)
        return 2
    for p in pages:
        n = compter(p.read_text(encoding="utf-8"))
        print("%s — %s" % (p.name, " · ".join("%s : %d" % x for x in n.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
