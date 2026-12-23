# -*- coding: utf-8 -*-
"""Rassemble les lieux, les matières et les meubles photographiés dont se servent les films réalistes : python3 actifs.py <dossier> [--personnes]
--personnes : dépose aussi de quoi fabriquer les personnes (MakeHuman, CC0), avant personnes.mjs. Il n'en faut qu'à la mise en nombres, pas au calcul des images.
Tous viennent de Poly Haven et d'ambientCG (CC0, domaine public), redistribués dans trois paquets npm dont l'empreinte est vérifiée. Rien n'est exécuté :
on n'en lit que les données. Ils ne sont pas copiés dans le dépôt ; seule leur image apparaît dans les films (crédits : SOURCES_MEDIAS.md de chaque lot)."""
import base64, hashlib, io, pathlib, re, subprocess, sys, tarfile, urllib.request
OUT = pathlib.Path(sys.argv[1]); R = "https://registry.npmjs.org/"
PAQUETS = {
    "assets": (R + "@pmndrs/assets/-/assets-1.7.0.tgz", "zHmKNS+3Jvu9K3zJBQfYQKT9Pn9IQt8s0q/eJC3CXKpWpyg6IBa+ivN9NgDn+fDT2AVjUh2YRZ//GXUueuAdCg=="),
    "fitout": (R + "fitout-assets/-/fitout-assets-1.2.0.tgz", "L8PdDqrgesFe1wKKMn2P0M0rNdhJ8g2U5COkHWEoV/QEGGmgnWuG/TgGDnc3Dmci3ywpj0datf1KLUAzWZI3pQ=="),
    "enviro": (R + "aframe-enviropacks/-/aframe-enviropacks-0.10.0.tgz", "H57XYEUktJr6TeqXJ0HYUiqrgudrK61s+UwVbYKlE1H6Qjc/bT5oW50StLSWmhGakkdyag47190HSAewMOfR2A=="),
    "ara3d": (R + "ara3d/-/ara3d-0.34.0.tgz", "yIatgg9PXUxPFhTkxszIYEMRnjq+paj7ed5Ukk9CqDDIeD19h9bkhgWrfUbwZ/YhIQAa0eYFBDB6HKIIHBeVRw=="),
    "ara3d-data": (R + "ara3d-data/-/ara3d-data-1.4.0.tgz", "qgfC8Y6zxFBqHnEQpLPBw77ork592V7IMYHe+UEmNWWqC7qPsPvtYW8VvFeMNxkH7yOGXRmckuMUQL0u1udtGQ=="),
    "sols": (R + "@jeffscottward/katamari-pack-realistic/-/katamari-pack-realistic-0.4.0.tgz", "1/JCWgJ2DXdqmZq2Kiu7inHzuHGvo/EIP1YoU9OkEhG/wDLF96gyS1m9kircu4TUiFbaB2v3oIB9GzMX1Svfqg=="),
}


def ouvrir(nom):
    url, attendu = PAQUETS[nom]
    for essai in range(4):
        try: b = urllib.request.urlopen(url, timeout=120).read(); break
        except Exception as e:
            if essai == 3: raise
    if base64.b64encode(hashlib.sha512(b).digest()).decode() != attendu: raise SystemExit("✘ empreinte inattendue : " + nom)
    return tarfile.open(fileobj=io.BytesIO(b), mode="r:gz")


def ecrire(chemin, b):
    chemin.parent.mkdir(parents=True, exist_ok=True); chemin.write_bytes(b)


if "--personnes" in sys.argv:
    for nom in ("ara3d", "ara3d-data"):
        if (OUT / nom / "package.json").exists(): continue
        with ouvrir(nom) as t:
            for m in t.getmembers():
                q = pathlib.PurePosixPath(m.name)
                if m.isfile() and q.parts[0] == "package" and ".." not in q.parts: ecrire(OUT / nom / pathlib.Path(*q.parts[1:]), t.extractfile(m).read())
    print("✔ de quoi fabriquer les personnes, dans", OUT)
if (OUT / "complet").exists(): print("✔ déjà là :", OUT); raise SystemExit(0)
b64 = lambda s: base64.b64decode(re.search(r"[\"',]([A-Za-z0-9+/=]{400,})[\"']", s).group(1))
with ouvrir("assets") as t:
    for m in t.getmembers():
        if m.isfile() and re.fullmatch(r"package/hdri/\w+\.exr\.js", m.name): ecrire(OUT / "hdri" / pathlib.Path(m.name).name[:-3], b64(t.extractfile(m).read().decode()))
with ouvrir("fitout") as t:
    for m in t.getmembers():
        if m.isfile() and re.fullmatch(r"package/models/[\w.-]+\.js", m.name) and not m.name.endswith("-lite.js"): ecrire(OUT / "glb" / (pathlib.Path(m.name).stem + ".glb"), b64(t.extractfile(m).read().decode()))
with ouvrir("enviro") as t:
    for m in t.getmembers():
        q = re.fullmatch(r"package/asset/(hdris/[\w.-]+\.hdr|[\w-]+_2[Kk][_-](?:JPG|jpg)/[\w.-]+\.jpg)", m.name) if m.isfile() else None
        if q: ecrire(OUT / q.group(1).replace("hdris/", "hdri/") if q.group(1).startswith("hdris/") else OUT / "textures" / q.group(1), t.extractfile(m).read())
with ouvrir("sols") as t:
    for m in t.getmembers():
        if m.isfile() and re.fullmatch(r"package/textures/[\w-]+\.jpg", m.name): ecrire(OUT / "textures/ambientcg512" / pathlib.Path(m.name).name, t.extractfile(m).read())
subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parent / "textures_maison.py"), str(OUT / "textures/maison")], check=True)
(OUT / "complet").write_text("oui"); print("✔", sum(1 for f in OUT.rglob("*") if f.is_file()), "fichiers dans", OUT)
