# -*- coding: utf-8 -*-
"""Contrôle de la clé de voûte n°387 : une animation parle, et la voix suit chaque geste.

    python3 _outils/controle_animations_son.py [racine] [--strict]

Sortie 1 (défaut, « en essai ») :
  · la source du lecteur ne porte pas VOIX-AU-GESTE (la voix ne suivrait plus Suivant / Précédent) ;
  · une page déclare une voix dont des fichiers manquent (.ogg ou .mp3, numéros sans trou) ;
  · une page qui parle ne porte pas le lecteur à jour (pas de VOIX-AU-GESTE : à re-poser avec poser.py).
Sortie 1 aussi avec --strict : une animation muette (aucune voix) ou un film sans piste son.
Sortie 2 : aucune page lue (règle n°299 : un contrôle qui n'a rien vérifié est en panne, pas vert).
Sortie 0 sinon ; les muettes et les films sans son sont alors comptés, jamais cachés.

Ce que ce contrôle ne juge pas : la qualité de la voix (écoute de Pascal), la justesse des phrases.
"""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import audit_animations_son as A  # noqa: E402


def controler(racine, strict=False):
    a = A.analyser(racine)
    if a["lues"] == 0:
        return 2, ["✘ aucune page lue : rien n'a été vérifié (règle n°299)"], a
    r = A.resume(a)
    err = []
    if not r["voix_au_geste_dans_la_source"]:
        err.append("✘ lecteur.js ne porte pas VOIX-AU-GESTE : la voix ne suit plus le geste")
    for p in r["pages_partielles"]:
        err.append("✘ voix incomplète : %s" % p)
    for p in r["pages_sans_geste"]:
        err.append("✘ la page parle mais son lecteur n'est pas à jour (poser.py) : %s" % p)
    if strict:
        err += ["✘ animation muette : %s" % p for p in r["pages_muettes"]]
        err += ["✘ film sans piste son : %s" % f for f in r["films_muets"]]
    return (1 if err else 0), err, a


def main(argv):
    strict = "--strict" in argv
    args = [x for x in argv if not x.startswith("--")]
    racine = pathlib.Path(args[0]) if args else ICI.parent
    code, err, a = controler(racine, strict)
    for e in err:
        print(e)
    if a["lues"]:
        r = A.resume(a)
        print("%d page(s) lue(s) · %d animation(s) dont %d qui parlent · %d page(s) muette(s) · %d film(s) sans son sur %d"
              % (r["pages_lues"], r["animations"], r["animations_sur_pages_qui_parlent"], len(r["pages_muettes"]),
                 len(r["films_muets"]), r["films"]))
    print("✅ clé n°387 : rien à corriger" + (" (mode strict)" if strict else " (essai : muettes comptées, non bloquantes)")
          if code == 0 else "sortie %d" % code)
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
