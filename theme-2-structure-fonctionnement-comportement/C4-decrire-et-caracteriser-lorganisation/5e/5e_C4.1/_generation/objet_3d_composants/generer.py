"""Composants agrandis : blender -b --factory-startup --python-exit-code 1 --python generer.py."""
from pathlib import Path
from math import cos, sin, tau
import sys
ici = Path(__file__).resolve().parent
racine = next(p for p in ici.parents if (p / "_outils/objet3d/atelier_blender.py").is_file())
sys.path.insert(0, str(racine / "_outils/objet3d"))
from atelier_blender import Atelier

def fabriquer():
    a = Atelier({"ambre":"#b95d17","rouge":"#b84342","ocre":"#cab489","gris":"#9faab5","vert":"#287361",
                 "or":"#d78b2b","bleu":"#4268a4","noir":"#283447","substrat":"#d8c686"})
    p = a.piece("del")
    # Profil de l'enveloppe visible ; l'intérieur est laissé lisible pour la maquette de coupe.
    angles = [tau*i/48 for i in range(12)]
    profil = [(.137,-.234)] + [(.137*cos(t), .137*sin(t)) for t in angles]
    profil += [(.123*cos(t), .123*sin(t)) for t in reversed(angles)] + [(.123,-.234)]
    p.tour(profil,(-.85,0,.517),"rouge",segments=24)
    a.repere("del",(-.98,-.10,.44))
    p = a.piece("del_interne")
    p.boite((.11,.043,.037),(-.83,0,.399),"gris")
    p.boite((.035,.035,.021),(-.82,0,.426),"or")
    for x,z in [(-.901,.201),(-.803,.175)]:
        p.cylindre(.016,z*1.6,(x,0,z),"gris",segments=12)
    p.tube([(-.90,0,.359),(-.882,0,.459),(-.843,0,.478),(-.82,0,.438)],.007,"or")
    p = a.piece("resistance")
    p.tour([(.086,-.20),(.114,-.20),(.114,.20),(.086,.20)],(-.28,0,.40),"ocre",axe="X",segments=24)
    for x,c in [(-.421,"ambre"),(-.363,"noir"),(-.305,"rouge"),(-.125,"or")]:
        p.tour([(.114,-.0125),(.116,-.0125),(.116,.0125),(.114,.0125)],(x,0,.40),c,axe="X",segments=24)
    a.repere("resistance",(-.30,-.116,.41))
    p = a.piece("resistance_interne")
    p.cylindre(.066,.371,(-.28,0,.40),"substrat",axe="X")
    points=[(-.452+.345*i/64,.070*cos(i*tau/16),.40+.070*sin(i*tau/16)) for i in range(65)]
    p.tube(points,.006,"noir",segments=6)
    for x in (-.545,-.015): p.cylindre(.017,.30,(x,0,.4),"gris",axe="X",segments=12)
    p = a.piece("ldr")
    p.cylindre(.121,.07,(.30,0,.40),"ocre",axe="Y")
    a.repere("ldr",(.26,-.033,.46))
    p = a.piece("ldr_surface")
    p.tube([(.22,-.039,.435),(.37,-.039,.435),(.37,-.039,.414),(.238,-.039,.414),
            (.238,-.039,.393),(.36,-.039,.393),(.36,-.039,.372),(.23,-.039,.372)],.007,"ambre")
    for x in (.26,.34): p.cylindre(.012,.29,(x,0,.235),"gris",segments=12)
    p = a.piece("carte")
    p.boite((.41,.054,.43),(.82,0,.43),"vert",.009); a.repere("carte",(.77,-.05,.51))
    p = a.piece("carte_details")
    p.boite((.41,.038,.43),(.82,0,.43),"substrat",.006)
    p.boite((.14,.047,.142),(.844,-.050,.461),"noir",.007)
    for dz in (-.052,-.018,.018,.052):
        p.boite((.27,.010,.009),(.835,-.031,.461+dz),"or")
    p.boite((.084,.055,.091),(.706,-.052,.32),"bleu",.009)
    # Repères clairs pour rapprocher chaque objet à sa fiche ; pas de boîte transparente fausse.
    return a.exporter(str(ici/"composants.glb"))

if __name__ == "__main__":
    print(fabriquer())
