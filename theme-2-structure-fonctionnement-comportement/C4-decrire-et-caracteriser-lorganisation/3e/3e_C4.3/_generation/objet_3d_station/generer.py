"""Maquette Station d’alerte cyclonique : blender -b --factory-startup --python-exit-code 1 --python generer.py."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/atelier_blender.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from atelier_blender import Atelier

def station(A):
    B,C=A.piece,A.repere
    b=B("socle"); b.boite((.86,.66,.10),(0,0,.05),"gris",.02)
    b=B("mat"); b.cylindre(.051,1.77,(0,0,.94),"coque"); C("mat",(-.04,-.046,1.22))
    b=B("boitier"); b.boite((.37,.25,.40),(0,-.098,.81),"coque",.023); C("boitier",(.03,-.236,.78))
    b=B("support"); b.cylindre(.033,.93,(0,0,1.77),"gris",axe="X")
    b=B("anemometre"); b.cylindre(.026,.26,(-.37,0,1.91),"coque")
    for a in range(3):
        from math import cos,sin,pi
        x,y=(-.37+.18*cos(a*2*pi/3),.18*sin(a*2*pi/3))
        b.tube([(-.37,0,2.025),(x,y,2.025)],.014,"bleu")
        b.sphere(.055,(x,y,2.025),"bleu",aplati=.68)
    C("anemometre",(-.49,-.12,1.955))
    b=B("girouette"); b.cylindre(.027,.27,(.35,0,1.92),"coque")
    b.cylindre(.025,.43,(.35,0,2.056),"vert",axe="X")
    b.cylindre(.059,.14,(.605,0,2.056),"vert",axe=(1,0,0),rayon2=0)
    b.boite((.14,.028,.14),(.145,0,2.056),"vert",0,(12,"Y")); C("girouette",(.57,-.06,1.975))


if __name__ == "__main__":
    A = Atelier({"bois":"#a36838","terre":"#76503a","vert":"#047951","coque":"#486074","eau":"#167ec7","rouge":"#b83a48","fonce":"#233147","ambre":"#ce820d","bleu":"#275bac","gris":"#99aabb","clair":"#fff0a4"})
    station(A)
    print(A.exporter(str(ici / "station.glb")))
