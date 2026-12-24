# -*- coding: utf-8 -*-
"""Banc du contrôle n°387 sur un arbre jetable : python3 _outils/tests_controle_animations_son.py"""
import pathlib
import sys
import tempfile

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import controle_animations_son as C  # noqa: E402

KO = []


def attendre(nom, ok):
    print(("✅ " if ok else "❌ ") + nom)
    if not ok:
        KO.append(nom)


def page(rac, nom, voix=None, geste=True, anim=True):
    d = rac / "t"
    d.mkdir(parents=True, exist_ok=True)
    t = "<html>" + ('<div id="demo-pas-a-pas"></div>' if anim else "")
    if voix:
        t += "<script>const o={voix: \"Audio/%s\"}</script>" % voix
    if geste:
        t += "<!-- VOIX-AU-GESTE -->"
    (d / nom).write_text(t + "</html>", encoding="utf-8")


def audio(rac, base, n, ogg=True, mp3=True):
    d = rac / "t" / "Audio"
    d.mkdir(parents=True, exist_ok=True)
    for i in range(1, n + 1):
        if ogg:
            (d / ("%s%d.ogg" % (base, i))).write_bytes(b"x")
        if mp3:
            (d / ("%s%d.mp3" % (base, i))).write_bytes(b"x")


def arbre():
    return pathlib.Path(tempfile.mkdtemp())


r = arbre()
code, _, _ = C.controler(r)
attendre("arbre vide : sortie 2 (rien vérifié)", code == 2)

r = arbre(); page(r, "a.html", "demo_", True); audio(r, "demo_", 3)
code, err, _ = C.controler(r)
attendre("voix complète + geste : sortie 0", code == 0 and not err)

r = arbre(); page(r, "a.html", "demo_", True); audio(r, "demo_", 3, mp3=False)
code, err, _ = C.controler(r)
attendre("voix partielle (mp3 absents) : sortie 1", code == 1 and any("incomplète" in e for e in err))

r = arbre(); page(r, "a.html", "demo_", True); audio(r, "demo_", 3)
(r / "t" / "Audio" / "demo_2.ogg").unlink()
code, err, _ = C.controler(r)
attendre("voix avec un trou (étape 2 sans ogg) : sortie 1", code == 1)

r = arbre(); page(r, "a.html", "demo_", False); audio(r, "demo_", 2)
code, err, _ = C.controler(r)
attendre("page qui parle sans lecteur à jour : sortie 1", code == 1 and any("à jour" in e for e in err))

r = arbre(); page(r, "a.html")
code, err, _ = C.controler(r)
attendre("animation muette : sortie 0 en essai", code == 0)
code, err, _ = C.controler(r, strict=True)
attendre("animation muette : sortie 1 en --strict", code == 1 and any("muette" in e for e in err))

A = C.A
VOULUS, A.MUETS_VOULUS = A.MUETS_VOULUS, (("5e_C1.1/Films/exemple_muet.", "film source, plus montré"),)   # la liste du dépôt peut être vide : l'exemple est au banc
attendre("un film source que les pages ne montrent plus est un muet voulu, avec sa raison",
         bool(A.raison_muet_voulu("x/5e_C1.1/Films/exemple_muet.mp4")))
attendre("un film neuf sans son n'est PAS un muet voulu : il reste compté",
         A.raison_muet_voulu("x/3e_C9.9/Films/un-film-neuf.mp4") is None)
attendre("le film qui parle n'est pas confondu avec le film source muet",
         A.raison_muet_voulu("x/5e_C1.1/Films/exemple_muet_narre.mp4") is None
         and A.raison_muet_voulu("x/3e_C4.3/Films/station-alerte_3d_narre.mp4") is None)

A.MUETS_VOULUS = VOULUS
print("\n%s" % ("✅ banc vert" if not KO else "❌ %d échec(s)" % len(KO)))
sys.exit(1 if KO else 0)
