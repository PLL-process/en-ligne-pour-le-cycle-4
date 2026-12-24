#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""poser_objet.py — d'un `objet.js` prêt à sa page, en une commande.

    python3 poser_objet.py <nom>                    # pekin, hangzhou, velo_cargo, station, lampadaire, composants, presse_papier, mbot, jardin
    python3 poser_objet.py <nom> --depuis emballer  # reprendre plus loin : exporter, cuire, emballer, page, affiches, numeros
    python3 poser_objet.py <nom> --vite             # une cuisson brouillon (20 s au lieu de 2 min), pour regarder ; ne pas livrer
    python3 poser_objet.py <nom> --page <page.html> --figure <id>      # un objet qui n'est pas dans la table
    --finesse 0.10  --max 150000                    # → cuire.py ;  --niveau 0…4 → emballer.mjs ;  --sortie <dossier> : les fichiers de travail

Les étapes :
  1. exporter   ../objets/<nom>/objet.js → ses triangles                          (exporter.mjs)
  2. cuire      la lumière indirecte, l'ombre au sol                               (cuire.py)
  3. emballer   le .glb (dossier de travail) et le .js que lit la page             (emballer.mjs)
  4. page       dans la figure : "rendu": "realiste", la `direction` de l'objet ; les pièces, les numéros et la coupe ne changent pas ;
                les affiches .png deviennent des .webp
  5. affiches   les deux images fixes, au meilleur rendu, numéros compris          (affiches.py)
  6. numeros    leur place dans _outils/film_reperes/reperes.json, puis le bloc de la page (poser.py)
La légende, la consigne et le texte alternatif sont à relire à la main ; à la fin, l'outil dit ce qui reste à faire.
Il s'arrête si une pièce numérotée de la page manque à l'objet. LOURD=<commande> : passe devant chaque étape lourde (une file d'attente).
Sortie : 0 fait · 1 une étape a échoué (rien n'est posé au-delà)."""
import argparse
import fcntl
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
DEPOT = ICI.parents[2]
OBJETS = {"jardin": ("vue-jardin-3d", "Jardin connecté"), "pekin": ("vue-pekin-3d", "Borne de tickets"), "hangzhou": ("vue-hangzhou-3d", "Borne de retrait de vélo"),
          "station": ("vue-station-3d", "Station d'alerte cyclonique"), "lampadaire": ("vue-lampadaire-3d", "Lampadaire solaire"), "composants": ("vue-composants-3d", "Planche de composants"),
          "mbot": ("vue-mbot-3d", "Robot mBot2"), "velo_cargo": ("vc3d", "Vélo-cargo"), "presse_papier": ("pp3d", "Presse-papier")}
ETAPES = ["exporter", "cuire", "emballer", "page", "affiches", "numeros"]
sys.path.insert(0, str(DEPOT / "_outils" / "film_reperes"))


def arret(m):
    print("✘", m)
    sys.exit(1)


def faire(cmd, lourd=True):
    r = subprocess.run((os.environ.get("LOURD", "").split() if lourd else []) + [str(c) for c in cmd], cwd=ICI, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    lignes = [x for x in r.stdout.splitlines() if x.strip()]
    print("\n".join("   " + x[:170] for x in lignes if re.match(r"\s*[✔✘⚠]|\s+cran|\s+allégé", x) or r.returncode))
    if r.returncode:
        arret(f"{Path(str(cmd[1])).name} s'est arrêté ({r.returncode})")
    return lignes


def page_de(figure):
    for t in sorted(DEPOT.glob("theme-*")):
        for p in t.rglob("*.html"):
            if "_archive" not in p.parts and f'<figure class="o3d" id="{figure}"' in p.read_text(encoding="utf-8"):
                return p
    arret(f"aucune page ne porte la figure #{figure}")


def lire(page, figure):
    s = page.read_text(encoding="utf-8")
    m = re.search(r'<figure class="o3d" id="' + re.escape(figure) + r'".*?</figure>', s, re.S)
    if not m:
        arret(f"la figure #{figure} n'est pas dans {page.name}")
    b = m.group(0)
    attr = lambda motif: html.unescape(re.search(motif, b, re.S).group(1))
    return s, b, {"modele": attr(r'data-o3d-modele="([^"]+)"'), "global": attr(r'data-o3d-global="([^"]+)"'), "options": json.loads(attr(r"data-o3d-options='([^']+)'")),
                  "large": attr(r'<img[^>]*?\bsrc="([^"]+)"'), "etroite": attr(r'<source[^>]*?\bsrcset="([^"]+)"')}


ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
ap.add_argument("nom"); ap.add_argument("--page", type=Path); ap.add_argument("--figure"); ap.add_argument("--depuis", choices=ETAPES, default="exporter"); ap.add_argument("--vite", action="store_true")
ap.add_argument("--finesse"); ap.add_argument("--max"); ap.add_argument("--niveau"); ap.add_argument("--sortie", type=Path)
a = ap.parse_args()
figure = a.figure or OBJETS.get(a.nom, [None])[0] or arret(f"« {a.nom} » n'est pas dans la table : donner --page et --figure")
page = (a.page or page_de(figure)).resolve()
objet = ICI.parent / "objets" / a.nom / "objet.js"
travail = (a.sortie or Path(os.environ.get("TMPDIR", "/tmp")) / "objet3d" / a.nom).resolve(); brut = travail / "brut"; brut.mkdir(parents=True, exist_ok=True)
a_faire = lambda e: ETAPES.index(e) >= ETAPES.index(a.depuis)
s, bloc, f = lire(page, figure)
print(f"{a.nom} → {page.relative_to(DEPOT)}  #{figure}\n   travail : {travail}")

if a_faire("exporter"):
    print("1 · exporter"); objet.is_file() or arret(f"{objet} n'existe pas"); faire(["node", "exporter.mjs", objet, brut])
j = json.loads((brut / "brut.json").read_text(encoding="utf-8"))
etiquettes = f["options"].get("etiquettes", [])
manque = [e["piece"] for e in etiquettes if not j["pieces"].get(e["piece"], {}).get("repere")]
if manque or not etiquettes:
    arret(f"la page numérote {manque or 'rien'} : `pieces` et `reperes` de objet.js doivent porter ces noms (il a {', '.join(j['pieces'])})")
if bool(f["options"].get("coupe")) != bool(j.get("coupe")):
    arret("la figure a une coupe et objet.js ne la dit pas (`coupe: [x, y, z]`), ou l'inverse")
if a_faire("cuire"):
    print("2 · cuire"); faire([sys.executable, "cuire.py", brut] + (["--rayons", 60, "--finesse", 0.3, "--sol-px", 160] if a.vite else []) + (["--finesse", a.finesse] if a.finesse else []) + (["--max", a.max] if a.max else []))
if a_faire("emballer"):
    print("3 · emballer"); titre = OBJETS.get(a.nom, [0, a.nom.replace("_", " ").capitalize()])[1]
    faire(["node", "emballer.mjs", brut, travail / f"{a.nom}.glb", "--js", page.parent / f["modele"], "--global", f["global"], "--titre", titre] + (["--niveau", a.niveau] if a.niveau else []))
if a_faire("page"):
    print("4 · page"); o = {"rendu": "realiste", **{k: v for k, v in f["options"].items() if k != "rendu"}}
    if j.get("direction"): o["direction"] = [round(x, 3) for x in j["direction"]]
    neuf = re.sub(r"data-o3d-options='[^']+'", lambda _: "data-o3d-options='" + html.escape(json.dumps(o, ensure_ascii=False), quote=False).replace('"', "&quot;").replace("'", "&#x27;") + "'", bloc, count=1)
    for k in ("large", "etroite"):
        neuf = neuf.replace(f[k], str(Path(f[k]).with_suffix(".webp")))
    if neuf != bloc:
        page.write_text(s.replace(bloc, neuf, 1), encoding="utf-8"); print("   ✔ la figure :", ", ".join(x for x in ("rendu réaliste" if f["options"].get("rendu") != "realiste" else "", "direction" if o.get("direction") != f["options"].get("direction") else "", "affiches en .webp" if Path(f["large"]).suffix != ".webp" else "") if x))
anciennes = [Path(f[k]) for k in ("large", "etroite") if Path(f[k]).suffix != ".webp"]
if a_faire("affiches"):
    print("5 · affiches"); lignes = faire([sys.executable, "affiches.py", "--page", page, "--figure", figure]); (travail / "reperes.json").write_text(next(x for x in reversed(lignes) if x.startswith("{")), encoding="utf-8")
if a_faire("numeros"):
    verrou = open("/tmp/objet3d_reperes.verrou", "w"); fcntl.flock(verrou, fcntl.LOCK_EX)          # deux objets posés en même temps : chacun son tour sur reperes.json
    print("6 · numéros"); neufs = json.loads((travail / "reperes.json").read_text(encoding="utf-8")); R = DEPOT / "_outils" / "film_reperes" / "reperes.json"; tous = json.loads(R.read_text(encoding="utf-8")); suite = {}
    for k, v in tous.items():                                              # à leur place d'avant : la différence se relit
        n = Path(k).with_suffix(".webp").name if Path(k).suffix in (".png", ".webp") else k
        if n in neufs and (k == n or k in {x.name for x in anciennes}): suite[n] = neufs.pop(n)
        elif k not in suite: suite[k] = v
    suite.update(neufs); R.write_text(json.dumps(suite, ensure_ascii=False, indent=1) + ("\n" if R.read_text(encoding="utf-8").endswith("\n") else ""), encoding="utf-8")
    faire([sys.executable, DEPOT / "_outils" / "film_reperes" / "poser.py", page], lourd=False); print("   ✔ reperes.json et le bloc de la page")

lot = page.parent; reste = [p for p in (lot / x for x in anciennes) if p.is_file()]
for p in reste:
    if not any(p.name in q.read_text(encoding="utf-8", errors="ignore") for q in lot.rglob("*.html")): p.unlink(); print(f"   retiré : {p.relative_to(DEPOT)} (remplacée par {p.stem}.webp)")
gen = lot / "_generation" / f"objet_3d_{a.nom}"
print(f"""✔ posé. Reste à la main :
   · relire le texte alternatif, la phrase « Maquette simplifiée… » et la consigne dans {page.name} ;
   · le banc du lot : `b.modele(None, [...], page, "{figure}")`, puis le lancer ;
   · SOURCES_MEDIAS.md du lot{" ; retirer l'ancien générateur " + str(gen.relative_to(DEPOT)) if gen.is_dir() else ""} ;
   · régénérer ce qui liste les fichiers (index, audit, hors-ligne).""")
