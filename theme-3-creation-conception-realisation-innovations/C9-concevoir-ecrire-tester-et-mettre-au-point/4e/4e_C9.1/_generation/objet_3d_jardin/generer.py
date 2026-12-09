"""Maquette Jardin connecté : blender -b --factory-startup --python-exit-code 1 --python generer.py."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/atelier_blender.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from atelier_blender import Atelier

def jardin(A):
    B,C=A.piece,A.repere
    b=B("bac"); b.boite((1.26,.66,.08),(-.32,0,.06),"bois")
    for x in (-.96,.32): b.boite((.055,.72,.26),(x,0,.17),"bois")
    for y in (-.35,.35): b.boite((1.26,.045,.26),(-.32,y,.17),"bois")
    b.boite((1.22,.65,.16),(-.32,0,.17),"terre")
    C("bac",(-.69,-.38,.22))
    b=B("sonde"); b.boite((.09,.025,.27),(-.60,-.11,.34),"vert"); b.boite((.10,.055,.085),(-.60,-.11,.49),"vert"); C("sonde",(-.60,-.143,.47))
    b=B("reservoir"); b.boite((.49,.47,.045),(.71,0,.035),"coque")
    for x in (.46,.96): b.boite((.04,.49,.42),(x,0,.24),"coque")
    for y in (-.23,.23): b.boite((.49,.04,.42),(.71,y,.24),"coque")
    b.boite((.45,.42,.055),(.71,0,.08),"eau"); C("reservoir",(.57,-.26,.20))
    b=B("pompe"); b.cylindre(.06,.12,(.78,-.03,.15),"rouge"); C("pompe",(.81,-.085,.211))
    b=B("tuyau"); b.tube([(.78,-.03,.21),(.78,-.03,.51),(.50,-.03,.54),(.14,-.03,.53),(.02,-.03,.36),(-.24,-.03,.34)],.021,"eau"); C("tuyau",(.43,-.04,.54))
    b=B("carte"); b.boite((.205,.15,.035),(-.78,.44,.28),"vert"); b.boite((.075,.053,.025),(-.78,.44,.31),"fonce"); C("carte",(-.81,.44,.34))
    b=B("relais"); b.boite((.16,.145,.085),(-.43,.44,.30),"ambre"); C("relais",(-.43,.43,.365))
    b=B("cables"); b.tube([(-.60,-.11,.51),(-.71,.21,.53),(-.78,.40,.30)],.009,"vert"); b.tube([(-.46,.46,.32),(.72,.40,.34),(.77,.22,.33),(.78,-.03,.207)],.009,"ambre")


if __name__ == "__main__":
    A = Atelier({"bois":"#a36838","terre":"#76503a","vert":"#047951","coque":"#486074","eau":"#167ec7","rouge":"#b83a48","fonce":"#233147","ambre":"#ce820d","bleu":"#275bac","gris":"#99aabb","clair":"#fff0a4"})
    jardin(A)
    print(A.exporter(str(ici / "jardin.glb")))
