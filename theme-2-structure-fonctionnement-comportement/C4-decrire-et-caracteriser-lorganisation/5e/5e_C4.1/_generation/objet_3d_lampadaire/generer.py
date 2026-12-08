"""Maquette Lampadaire solaire : blender -b --factory-startup --python-exit-code 1 --python generer.py."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/atelier_blender.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from atelier_blender import Atelier

def lampadaire(A):
    B,C=A.piece,A.repere
    b=B("socle"); b.boite((.57,.53,.105),(0,0,.052),"gris",.014)
    b=B("mat"); b.cylindre(.065,1.98,(0,0,1.075),"coque"); C("mat",(-.04,-.061,1.31))
    b=B("bras"); b.tube([(0,0,1.92),(.21,0,2.13),(.67,0,2.13)],.041,"coque")
    b=B("panneau"); b.boite((.63,.43,.047),(-.09,0,2.25),"bleu",.01,(14,"X")); C("panneau",(-.19,-.205,2.125))
    for x in (-.28,-.10,.08): b.boite((.008,.40,.005),(x,-.007,2.276),"gris",0,(14,"X"))
    b=B("bloc_led"); b.boite((.38,.25,.084),(.70,0,2.118),"coque",.014)
    b.boite((.27,.17,.025),(.73,0,2.062),"clair",.006); C("bloc_led",(.78,-.105,2.06))
    b=B("detecteur"); b.sphere(.050,(.522,0,2.041),"vert",aplati=.55); C("detecteur",(.52,-.041,2.018))
    b=B("coffret")
    for x in (-.171,.171): b.boite((.018,.28,.62),(x,0,.58),"coque")
    for y in (-.131,.131): b.boite((.324,.018,.62),(0,y,.58),"coque")
    for z in (.279,.881): b.boite((.324,.244,.018),(0,0,z),"coque")
    C("coffret",(.07,-.147,.73))
    b=B("batterie"); b.boite((.19,.13,.25),(-.052,0,.525),"rouge",.009); C("batterie",(-.067,-.072,.52))


if __name__ == "__main__":
    A = Atelier({"bois":"#a36838","terre":"#76503a","vert":"#047951","coque":"#486074","eau":"#167ec7","rouge":"#b83a48","fonce":"#233147","ambre":"#ce820d","bleu":"#275bac","gris":"#99aabb","clair":"#fff0a4"})
    lampadaire(A)
    print(A.exporter(str(ici / "lampadaire.glb")))
