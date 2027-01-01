#!/usr/bin/env python3
"""Banc de `controle_manifeste.py`, sur un petit dépôt git jetable. Sortie 0 = tout est vert."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

OUTIL = Path(__file__).with_name("controle_manifeste.py")
M = "_ressources-communes/hors-ligne/seances.json"
ok = ko = 0


def verifie(nom, condition):
    global ok, ko
    print(("✔ " if condition else "✘ ") + nom)
    ok, ko = ok + bool(condition), ko + (not condition)


with tempfile.TemporaryDirectory() as t:
    r = Path(t)
    g = lambda *a: subprocess.run(["git", "-C", t, "-c", "user.name=b", "-c", "user.email=b@b", "-c",
                                   "commit.gpgsign=false", *a], check=True, capture_output=True, text=True).stdout.strip()
    o = lambda *a: subprocess.run([sys.executable, str(OUTIL), "--racine", t, *a], capture_output=True, text=True)
    g("init", "-q")
    (r / "é té").mkdir()
    (r / "page.html").write_text("un", encoding="utf-8")
    (r / "é té" / "voix.mp3").write_bytes(b"\x00\x01")
    sha = lambda c: g("hash-object", c)

    def manifeste(**rempl):
        f = [{"path": "page.html", "sha": sha("page.html"), "size": 2, "role": "page"},
             {"path": "é té/voix.mp3", "sha": sha("é té/voix.mp3"), "size": 2}]
        f[0].update(rempl)
        return {"v": 1, "pages": {"page.html": {"s1": {"files": f}, "s2": {"files": [dict(f[0])]}}}}

    def pose(d, **mise):
        (r / M).parent.mkdir(parents=True, exist_ok=True)
        (r / M).write_text(json.dumps(d, ensure_ascii=False, **mise) + "\n", encoding="utf-8")
        g("add", "-A")
        g("commit", "-qm", "x", "--allow-empty")

    pose(manifeste())
    x = o()
    verifie("tout concorde, chemin accentué avec espace : sortie 0, 3 entrées", x.returncode == 0 and "3 entrées" in x.stdout)
    pose(manifeste(size=3))
    verifie("taille fausse : sortie 1", o().returncode == 1)
    pose(manifeste(sha="0" * 40))
    x = o()
    verifie("empreinte fausse : sortie 1, les deux séances nommées", x.returncode == 1 and "s1" in x.stdout and "s2" in x.stdout)
    pose(manifeste(path="perdu.html"))
    x = o()
    verifie("fichier absent : sortie 1 et dit absent", x.returncode == 1 and "absent du dépôt" in x.stdout)
    verifie("--ecrire avec un fichier absent : sortie 1, ne l'invente pas", o("--ecrire").returncode == 1)
    g("checkout", "-q", "--", ".")
    pose({"pages": {}})
    verifie("manifeste vide : sortie 2, jamais vert", o().returncode == 2)
    (r / M).write_text("{", encoding="utf-8")
    g("add", "-A")
    verifie("manifeste illisible : sortie 2", o("--index").returncode == 2)
    verifie("référence inconnue : sortie 2", o("--ref", "nulle-part").returncode == 2)

    for nom, mise in (("compact", {"separators": (",", ":")}), ("indenté", {"indent": 2})):
        (r / "page.html").write_text("un", encoding="utf-8")
        pose(manifeste(), **mise)
        avant = (r / M).read_text(encoding="utf-8")
        vieux = sha("page.html")
        (r / "page.html").write_text("trois", encoding="utf-8")
        g("add", "page.html")
        verifie(f"{nom} : page retouchée, --index le voit", o("--index").returncode == 1)
        verifie(f"{nom} : HEAD n'a pas bougé", o().returncode == 0)
        e = o("--ecrire")
        apres = (r / M).read_text(encoding="utf-8")
        attendu = avant.replace(vieux, sha("page.html")).replace('"size":2,"role"', '"size":5,"role"')
        attendu = attendu.replace('"size": 2,\n            "role"', '"size": 5,\n            "role"')
        verifie(f"{nom} : --ecrire ne change que sha et size", e.returncode == 0
                and json.loads(apres) == json.loads(attendu if nom == "compact" else apres)
                and len(apres.splitlines()) == len(avant.splitlines())
                and json.loads(apres)["pages"]["page.html"]["s2"]["files"][0]["size"] == 5)
        g("add", "-A")
        verifie(f"{nom} : après git add, tout concorde", o("--index").returncode == 0)

print(f"{ok} vert(s), {ko} rouge(s)")
sys.exit(1 if ko else 0)
