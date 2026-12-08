"""Maquette Robot mBot2 : blender -b --factory-startup --python-exit-code 1 --python generer.py."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/atelier_blender.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from atelier_blender import Atelier

def mbot(A):
    B,C=A.piece,A.repere
    b=B("chassis"); b.boite((.79,1.05,.085),(0,.03,.20),"bleu",.03)
    b.boite((.68,.78,.045),(0,.07,.27),"bleu",.015)
    b=B("roues")
    for x in (-.44,.44):
        b.cylindre(.192,.135,(x,.21,.195),"fonce",axe="X")
        b.cylindre(.112,.15,(x,.21,.195),"gris",axe="X")
    b.cylindre(.076,.070,(0,-.31,.10),"gris")
    b=B("moteurs")
    for x in (-.32,.32):
        b.boite((.19,.25,.145),(x,.215,.257),"ambre",.014)
        b.cylindre(.039,.145,(x,.215,.195),"gris",axe="X")
    C("moteurs",(.33,.209,.337))
    b=B("carte_mbot2"); b.boite((.43,.58,.062),(0,.035,.329),"fonce",.024); C("carte_mbot2",(.06,-.21,.363))
    b=B("cyberpi"); b.boite((.36,.45,.085),(0,.018,.411),"bleu",.025)
    b.boite((.253,.166,.012),(0,-.012,.461),"fonce",.009); C("cyberpi",(-.075,.030,.474))
    b=B("capteur"); b.boite((.57,.097,.225),(0,-.511,.248),"bleu",.015)
    for x in (-.143,.143):
        b.cylindre(.081,.059,(x,-.572,.26),"gris",axe="Y")
        b.cylindre(.058,.008,(x,-.606,.26),"fonce",axe="Y")
    C("capteur",(0,-.612,.264))


if __name__ == "__main__":
    A = Atelier({"bois":"#a36838","terre":"#76503a","vert":"#047951","coque":"#486074","eau":"#167ec7","rouge":"#b83a48","fonce":"#233147","ambre":"#ce820d","bleu":"#275bac","gris":"#99aabb","clair":"#fff0a4"})
    mbot(A)
    print(A.exporter(str(ici / "mbot.glb")))
