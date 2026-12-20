# -*- coding: utf-8 -*-
"""Un film « pièce par pièce » qui parle pour chaque objet 3D du site — chantier « animations uniformes », vague 5.

    python3 _outils/film_2d/objets.py                # tous les objets : voix, film, affiche, repères, page
    python3 _outils/film_2d/objets.py <figure-id>…   # ces objets seulement
    python3 _outils/film_2d/objets.py --verifier     # rien n'est écrit : sortie 1 si un objet n'a pas son film posé

Pour chaque `<figure class="o3d" data-o3d-modele>` d'une page des thèmes :
  1. les noms : la légende `<ol>` qui suit la figure (le texte en gras de la ligne, sinon la ligne) ; les positions :
     `_outils/film_reperes/reperes.json`, entrée de l'affiche large ;
  2. la voix : une phrase par pièce, « Numéro n : nom. », dans `<lot>/_generation/voix_objet3d_<objet>/`
     (`animation.json`, `voix.json`), prises par `_outils/animation_scenes/voix.py` (Piper ; PIPER_MODELE) ;
  3. le film : `piece_par_piece.py` (Manim), puis `_outils/film_narre/narrer.py --fixe` pose les phrases ;
     `<lot>/Films/<objet>_pieces.mp4` · `.webm` · `.fr.vtt`, affiche `<lot>/Images/<objet>_pieces.jpg` (dernière image) ;
  4. les numéros de l'affiche dans `reperes.json` (calculés : la place de l'image dans le cadre est connue) ;
  5. dans la page, sous la légende du volet, entre deux marqueurs : un volet « 🎬 Les pièces, une à une ».
"""
import base64
import html as H
import json
import os
import pathlib
import re
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
REPERES = RACINE / "_outils/film_reperes/reperes.json"
DEBUT_M = "<!-- film-pieces v1 : début — chantier « animations uniformes » ; engendré par _outils/film_2d/objets.py -->"
FIN_M = "<!-- film-pieces v1 : fin -->"
BLOC = re.compile(r"\n?<!-- film-pieces v1 : début.*?<!-- film-pieces v1 : fin -->", re.S)
CHIFFRES = "zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize".split()


def nom_ligne(li):
    g = re.search(r"<(b|strong)>(.*?)</\1>", li, re.S)
    t = H.unescape(re.sub(r"<[^>]+>", "", g.group(2) if g else li))
    return re.sub(r"\s+", " ", t).strip().rstrip(". :\u00a0")


def objets(cibles=None):
    for page in sorted(RACINE.glob("theme-*/**/*.html")):
        if "_archive" in page.parts:
            continue
        s = page.read_text(encoding="utf-8")
        for m in re.finditer(r'<figure class="o3d" id="([^"]+)"', s):
            fid = m.group(1)
            if cibles and fid not in cibles:
                continue
            fin_fig = s.index("</figure>", m.start())
            large = re.search(r'<img[^>]*src="Images/([^"]+_affiche\.png)"', s[m.start():fin_fig]).group(1)
            ol = re.search(r"<ol[^>]*>(.*?)</ol>", s[fin_fig:fin_fig + 4000], re.S)
            noms = [nom_ligne(li) for li in re.findall(r"<li[^>]*>(.*?)</li>", ol.group(1), re.S)]
            yield page, fid, large, noms, fin_fig + ol.end()


def faire(page, fid, large, noms, fin_ol, verifier=False):
    lot = page.parent
    objet = large.replace("_3d_affiche.png", "")
    R = json.loads(REPERES.read_text(encoding="utf-8"))
    reps = sorted(R[large]["reperes"])
    assert len(reps) == len(noms), (fid, len(reps), len(noms))
    film = lot / "Films" / (objet + "_pieces")
    if verifier:
        return film.with_suffix(".mp4").exists() and DEBUT_M in page.read_text(encoding="utf-8")
    V = lot / "_generation" / ("voix_objet3d_" + objet)
    V.mkdir(parents=True, exist_ok=True)
    def bas(nm):                                  # « Écran côté usager » → « écran… » ; « DEL », « CyberPi » gardent leurs capitales
        m1 = nm.split()[0]
        return nm[0].lower() + nm[1:] if m1[1:] == m1[1:].lower() else nm
    phrases = ["Numéro %d : %s." % (n, bas(nm)) for (n, _, _), nm in zip(reps, noms)]
    DIRE = {"DEL (diode électroluminescente)": "diode électroluminescente", "LED": "lède", "CyberPi": "Saïbeur Paï",
            "mBot2": "aime bote deux"}
    def dire(t):
        for k, v in DIRE.items():
            t = t.replace(k, v)
        return t
    envoyes = [dire("%s : %s." % (CHIFFRES[n].capitalize(), p.split(" : ", 1)[1].rstrip("."))) for (n, _, _), p in zip(reps, phrases)]
    rel = os.path.relpath(page, V).replace(os.sep, "/")
    (V / "animation.json").write_text(json.dumps({
        "id": "objet3d-" + objet, "page": rel, "voix": "Audio/objet3d_%s_piece" % objet,
        "note": "Le film « pièce par pièce » de l'objet 3D %s : une phrase par pièce (chantier « animations uniformes », vague 5, 20/12/2026)." % objet,
        "scenes": [{"p": p} for p in phrases]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    modele = json.loads((RACINE / "theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/4e/4e_C4.1/_generation/voix_film_jardin/voix.json").read_text(encoding="utf-8"))
    modele["commentaire"] = "La voix du film « pièce par pièce » de l'objet 3D %s : SIWIS medium, mêmes réglages que les films des séquences." % objet
    modele["prises"] = {"etat": "Prises du 20/12/2026 : validées par Pascal (consigne du 20/12/2026, 10 h 16 : « considère que les voix sont validées »)."}
    modele["etapes"] = [{"n": i + 1, "dit": p, "envoye": e} for i, (p, e) in enumerate(zip(phrases, envoyes))]
    (V / "voix.json").write_text(json.dumps(modele, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(RACINE / "_outils/animation_scenes/voix.py"), str(V)], check=True, capture_output=True)
    pref = lot / "Audio" / ("objet3d_%s_piece" % objet)
    durees = [float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    "%s%d.ogg" % (pref, i + 1)], capture_output=True, text=True).stdout) for i in range(len(reps))]
    # l'objet en grand : l'image recadrée autour de ses pastilles (marge 20 %, 4:3, dans l'image)
    from PIL import Image
    im = Image.open(lot / "Images" / large).convert("RGBA")
    fond = Image.new("RGBA", im.size, "#0d2347")              # le fond des vues 3D du site, pas un noir de transparence
    im = Image.alpha_composite(fond, im).convert("RGB")
    xs, ys = [r[1] for r in reps], [r[2] for r in reps]
    w = max(max(xs) - min(xs), (max(ys) - min(ys)) * 4 / 3) * 1.4 + 160
    w = min(w, 1600); h = w * 3 / 4
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    x0 = int(min(max(cx - w / 2, 0), 1600 - w)); y0 = int(min(max(cy - h / 2, 0), 1200 - h))
    W, Hh = int(w), int(h)
    image = pathlib.Path("/tmp") / ("cadre_%s.png" % objet)
    im.crop((x0, y0, x0 + W, y0 + Hh)).save(image)
    reps_c = [[n, x - x0, y - y0] for n, x, y in reps]
    spec = {"image": str(image), "taille": [W, Hh], "reperes": reps_c, "noms": noms, "durees": durees,
            "titre": "Les pièces, une à une", "fin": "Les %d pièces, à leur place" % len(reps)}
    sp = pathlib.Path("/tmp") / ("spec_%s.json" % objet)
    sp.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    media = pathlib.Path("/tmp") / ("manim_%s" % objet)
    subprocess.run(["manim", "-qh", "--fps", "30", "-r", "1440,1014", "--media_dir", str(media), str(ICI / "piece_par_piece.py"),
                    "PieceParPiece"], check=True, capture_output=True, env=dict(os.environ, FILM_SPEC=str(sp)))
    rendu = next(media.rglob("PieceParPiece.mp4"))
    debuts, t = [], 0.5
    for d in durees:
        debuts.append(round(t, 2))
        t += max(0.65, d + 0.45)
    subprocess.run([sys.executable, str(RACINE / "_outils/film_narre/narrer.py"), "--source", str(rendu), "--fixe",
                    "--voix", str(pref), "--debuts", ",".join("%.2f" % x for x in debuts),
                    "--textes", str(V / "animation.json"), "--sortie", str(film), "--crf", "25", "--crfw", "38"], check=True)
    affiche = lot / "Images" / (objet + "_pieces.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", str(film.with_suffix(".mp4")), "-frames:v", "1",
                    "-update", "1", "-q:v", "3", str(affiche)], check=True)
    # les numéros de l'affiche du film : la place de l'image dans le cadre est connue (piece_par_piece.py)
    u = 960 / (8.0 * 1440 / 1014)
    def px(x, y):
        mx, my = -0.5 * 6.3 * 4 / 3 + x / W * 6.3 * 4 / 3, 0.55 + 3.15 - y / Hh * 6.3
        return [int(round((mx + 8.0 * 1440 / 1014 / 2) * u)), int(round((4 - my) * u))]
    R = json.loads(REPERES.read_text(encoding="utf-8"))
    R[affiche.name] = {"reperes": [[n] + px(x, y) for n, x, y in reps_c]}
    if R[large].get("estompes"):
        R[affiche.name]["estompes"] = R[large]["estompes"]
    REPERES.write_text(json.dumps(R, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    page.write_text(poser_texte(page.read_text(encoding="utf-8"), page), encoding="utf-8")
    print("✔ %s : %d pièces, %s" % (fid, len(reps), page.relative_to(RACINE)))
    return True


def bloc_de(lot, fid, objet):
    film = lot / "Films" / (objet + "_pieces")
    duree = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                  str(film.with_suffix(".mp4"))], capture_output=True, text=True).stdout)
    vtt = pathlib.Path(str(film) + ".fr.vtt").read_text(encoding="utf-8")
    piste = '<track kind="captions" src="data:text/vtt;charset=utf-8;base64,%s" srclang="fr" label="Français" default>' % \
            base64.b64encode(vtt.encode()).decode()
    sec = int(round(duree))
    return "\n".join([DEBUT_M,
        '<details class="o3d-film" id="%s-film-volet">' % fid,
        "  <summary>🎬 Les pièces, une à une (film en 2D, %d secondes, avec la voix)</summary>" % sec,
        '  <figure class="o3d-film-ecran" style="margin:6px 0">',
        '    <video id="%s-film" controls playsinline preload="none" width="960" height="676" style="width:100%%;height:auto;border-radius:10px"' % fid,
        '      poster="Images/%s_pieces.jpg"' % objet,
        '      aria-label="Film de %d secondes, avec la voix et les sous-titres : l\'image de l\'objet ; un anneau entoure chaque pièce à son tour, et le bandeau dit son numéro et son nom. À la fin, toutes les pièces sont entourées.">' % sec,
        '      <source src="Films/%s_pieces.mp4" type="video/mp4">' % objet,
        '      <source src="Films/%s_pieces.webm" type="video/webm">' % objet,
        "      " + piste,
        "    </video>", "  </figure>", "</details>", FIN_M])


def poser_texte(s, page):
    """Le texte de la page avec, sous la légende de chaque objet 3D qui a son film, le volet du film (n°283 : un
    générateur de pages l'appelle avant d'écrire). Rien n'est engendré ici."""
    s = BLOC.sub("", s)
    lot = pathlib.Path(page).parent
    for m in list(re.finditer(r'<figure class="o3d" id="([^"]+)"', s))[::-1]:
        fid = m.group(1)
        k = s.index("</figure>", m.start())
        large = re.search(r'<img[^>]*src="Images/([^"]+_affiche\.png)"', s[m.start():k])
        if not large:
            continue
        objet = large.group(1).replace("_3d_affiche.png", "")
        if not (lot / "Films" / (objet + "_pieces.mp4")).exists():
            continue
        o = re.search(r"<ol[^>]*>.*?</ol>", s[k:], re.S)
        pos = k + o.end()
        s = s[:pos] + "\n" + bloc_de(lot, fid, objet) + s[pos:]
    return s


def main(argv):
    verifier = "--verifier" in argv
    cibles = [a for a in argv if not a.startswith("--")] or None
    vus = manque = 0
    for page, fid, large, noms, fin_ol in objets(cibles):
        vus += 1
        ok = faire(page, fid, large, noms, fin_ol, verifier)
        if verifier and not ok:
            manque += 1
            print("✘ %s : film « pièce par pièce » absent ou non posé" % fid)
    if not vus:
        print("⛔ aucun objet 3D lu (n°299)")
        return 2
    print("%d objet(s) 3D lu(s)%s" % (vus, " · %d sans film" % manque if verifier else ""))
    return 1 if manque else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
