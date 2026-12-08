"""Maquette Borne de retrait de vélo : blender -b --factory-startup --python-exit-code 1 --python generer.py."""
from pathlib import Path
import sys
ici = Path(__file__).resolve().parent
depot = next(p for p in ici.parents if (p / "_outils/objet3d/atelier_blender.py").is_file())
sys.path.insert(0, str(depot / "_outils/objet3d"))
from atelier_blender import Atelier

def borne(A, pekin):
    B,C=A.piece,A.repere
    b=B("coque")
    for x in (-.347,.347): b.boite((.026,.47,1.53),(x,0,.782),"coque")
    for y in (-.222,.222): b.boite((.668,.026,1.53),(0,y,.782),"coque")
    for z in (.030,1.534): b.boite((.668,.418,.026),(0,0,z),"coque")
    b.boite((.36,.183,.034),(0,.100,1.13),"coque")
    if pekin: b.boite((.42,.206,.033),(0,.098,.62),"coque")
    b.boite((.86,.57,.07),(0,0,.035),"gris",.016)
    b=B("ecran"); b.boite((.50,.048,.29),(0,-.246,1.22),"fonce",.012)
    b.boite((.425,.012,.232),(0,-.276,1.22),"bleu",.009); C("ecran",(-.11,-.287,1.24))
    b=B("carte"); b.boite((.28,.053,.18),(0,0,1.24),"vert",.009); C("carte",(.105,-.027,1.28))
    if pekin:
        b=B("paiement"); b.boite((.22,.048,.064),(.17,-.246,.94),"gris",.009)
        b.boite((.15,.011,.014),(.17,-.274,.938),"fonce"); C("paiement",(.169,-.288,.957))
        b=B("sortie"); b.boite((.42,.045,.117),(0,-.25,.56),"fonce",.013)
        b.boite((.20,.06,.018),(-.045,-.282,.546),"clair"); C("sortie",(-.08,-.29,.53))
        b=B("imprimante"); b.boite((.33,.16,.17),(-.04,0,.73),"ambre",.01)
        b.cylindre(.065,.24,(-.04,-.004,.876),"clair",axe="X"); C("imprimante",(.05,-.082,.77))
    else:
        b=B("lecteur"); b.boite((.20,.036,.13),(.15,-.249,.91),"vert",.014); C("lecteur",(.15,-.277,.91))
        b=B("verrou"); b.boite((.33,.29,.26),(.63,-.01,.71),"gris",.012)
        for y in (-.11,.10): b.boite((.33,.068,.12),(.849,y,.72),"ambre",.009)
        b.cylindre(.036,.235,(.949,0,.714),"fonce",axe="Y"); C("verrou",(.929,-.17,.77))


if __name__ == "__main__":
    A = Atelier({"bois":"#a36838","terre":"#76503a","vert":"#047951","coque":"#486074","eau":"#167ec7","rouge":"#b83a48","fonce":"#233147","ambre":"#ce820d","bleu":"#275bac","gris":"#99aabb","clair":"#fff0a4"})
    borne(A, False)
    print(A.exporter(str(ici / "hangzhou.glb")))
