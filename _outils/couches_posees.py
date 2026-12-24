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

`refuser` compare la page déjà écrite et la nouvelle, couche par couche : la voix, les reliefs, et tout bloc posé entre deux
marqueurs « <!-- nom … début … --> », quel que soit l'outil. Rien à perdre : il ne dit rien, la page s'écrit.
Avec `forcer`, la page s'écrit, et l'outil dit ce qu'il faut reposer ensuite.

    python3 _outils/couches_posees.py <page.html> …      # ce que porte une page, couche par couche
"""
import collections
import pathlib
import re
import sys

#: un bloc posé par un outil du dépôt se reconnaît à ses marqueurs : « <!-- nom … début … --> »
BLOC = re.compile(r"<!--\s*([a-z0-9][^>:«]*?)\s*(?:v\d+\s*)?:?\s*(?:«[^»]*»\s*)?:?\s*(?:début|debut)\b[^>]*-->")
#: ce qui se pose sans marqueur, au fil du texte
VOIX = re.compile(r'<button type="button" class="voix-(?:consigne|lent)"[^>]*>.*?</button>', re.S)
RELIEF = re.compile(r'<(?:b|strong|span)\b[^>]*\bdata-relief="[^>]*>')
REPONSES = re.compile(r"\n?<!-- questions-394 « [^»]+ » : début.*?<!-- questions-394 « [^»]+ » : fin -->", re.S)
OBJET3D = re.compile(r'<details class="o3d-volet"')
#: le nom pour le dire, et l'outil qui repose
DIRE = {
    "objets 3D": "objets 3D : %d (_outils/objet3d/realiste/poser_objet.py)",
    "boutons 🔊": "boutons 🔊 : %d (_outils/voix_consignes/poser.py)",
    "mots en relief": "mots en relief : %d (skill mots-en-relief)",
    "questions-394": "réponses justifiées : %d (_outils/demonstration/questions.py)",
    "demonstration-394": "démonstrations : %d (_outils/demonstration/poser.py)",
}


_RELIEF_SPAN = re.compile(r'<span\b[^>]*\bdata-relief="[^>]*>(.*?)</span>', re.S)
_GRAS = re.compile(r"</?(?:b|strong)\b[^>]*>")
_SIGLE = re.compile(r'<abbr class="sigle"[^>]*>(.*?)</abbr>', re.S)
_QCM = re.compile(r"\s*\(questionnaires? à choix multiples\)")      # le seul sigle qu'`infobuller` écrit en clair


def nu(bloc):
    """Un bloc tel que sa source l'écrit : sans la voix, les réponses justifiées, le relief ni les sigles expliqués, sans le
    gras — depuis les mots en relief (n°398), le gras du fil du texte se règle dans la page. Les repères de la réserve
    d'étiquettes, posés sur la page entière, et les blancs ne comptent pas non plus. Deux blocs de même `nu` disent la même
    chose : un poseur laisse alors le bloc de la page, avec ce que les autres outils y ont mis."""
    bloc = _RELIEF_SPAN.sub(r"\1", REPONSES.sub("", VOIX.sub("", bloc)))
    for repere in (" data-relief-cache", " data-reserve-cdc", " data-reserve-bac-menu"):
        bloc = bloc.replace(repere, "")
    return re.sub(r"\s+", " ", _QCM.sub("", _SIGLE.sub(r"\1", _GRAS.sub("", bloc))))


def compter(source):
    """{nom de la couche : combien} dans une page ou un morceau de page."""
    n = collections.Counter(BLOC.findall(source))
    n["boutons 🔊"], n["mots en relief"] = len(VOIX.findall(source)), len(RELIEF.findall(source))
    n["objets 3D"] = len(OBJET3D.findall(source))
    return +n


def a_reposer(ancien, neuf):
    """Ce que `neuf` n'a plus et que `ancien` avait, dit avec l'outil qui le repose ; vide si rien."""
    manque = compter(ancien) - compter(neuf)
    ordre = list(DIRE) + sorted(set(manque) - set(DIRE))
    return [DIRE.get(nom, "bloc « %s » : %%d" % nom.replace("%", "%%")) % manque[nom] for nom in ordre if manque[nom]]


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
