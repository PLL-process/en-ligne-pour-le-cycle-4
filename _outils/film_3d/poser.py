# -*- coding: utf-8 -*-
"""Pose un film 3D « Comment ça marche ? » dans sa page.
    python3 _outils/film_3d/poser.py <dossier des rendus> [objet…]     copie film, affiche, bande d'images, repères ; écrit le bloc de la page
    python3 _outils/film_3d/poser.py --bloc [objet…]                   réécrit seulement le bloc (texte, moments, question), sans toucher aux médias
    python3 _outils/film_3d/poser.py --verifier                        rien n'est écrit ; sortie 1 si un film posé n'a plus son bloc à jour, ou si un fichier manque

`film.json` dit où va le film (`page`, `id`), ses moments (`etapes`), sa question ; `temps.json` (copié ici à la pose) dit quand chaque mot est prononcé :
un film sans `temps.json` n'est pas encore posé. `"bloc": "freins"` : la page a son propre bloc (trois films, un lecteur), écrit par `_outils/film_3d/freins.py`.
Le lecteur commun : `_ressources-communes/film3d/` (film3d.js, film3d.css, LISEZMOI.md)."""
import base64, html, json, os, pathlib, re, shutil, subprocess, sys
ICI = pathlib.Path(__file__).resolve().parent; RACINE = ICI.parent.parent; FILMS = ICI / "films"; REPERES = RACINE / "_outils/film_reperes/reperes.json"
DEBUT, FIN = "<!-- film-3d v1 : début — « Comment ça marche ? » ; engendré par _outils/film_3d/poser.py -->", "<!-- film-3d v1 : fin -->"
BLOC = re.compile(r"<!-- film-3d v1 : début.*?<!-- film-3d v1 : fin -->", re.S); ANCIEN = re.compile(r"<!-- film-pieces v1 : début.*?<!-- film-pieces v1 : fin -->", re.S)
e = html.escape
# Ce qui vient d'ailleurs dans l'image : le mot du code → ce qu'il désigne (liens, auteurs, licences : SOURCES_MEDIAS.md de ce dossier)
EMPRUNTS = [("colorful_studio_1k", "lieu « Colorful Studio »"), ("large_corridor_1k", "lieu « Large Corridor »"), ("the_sky_is_on_fire_2k", "ciel « The Sky Is On Fire »"), ("abandoned_tank_farm_02_2k", "lieu « Abandoned Tank Farm 02 »"),
            ("moonless_golf_1k", "nuit « Moonless Golf »"), ("apartment.exr", "lieu « Lebombo »"), ("WoodFloor041", "parquet « Wood Floor 041 »"), ("Wood027_2K", "bois « Wood 027 »"), (r"mat\.bois\(", "bois « Wood 027 »"),
            (r'"nom": "stone"', "sol « Marble 012 »"), (r'"nom": "paving"', "pavés « Paving Stones 070 »"), (r'"nom": "grass"|\'herbe\'', "herbe « Grass 004 »"), ("sandstone_cracks_2k", "terre « Sandstone Cracks »"), (r"'carton'|mat\.carton\(", "carton « Paper 001 »"),
            ("chair.shell-stacking", "chaise « School Chair 01 »"), ("shelf.steel-frame", "étagère « Steel Frame Shelves 02 »"), ("table.coffee-industrial", "table « Industrial Coffee Table »"), ("plant.floor-02", "plante « Potted Plant 02 »"), ("plant.floor-tall", "plante « Potted Plant 01 »")]
PERSONNE = re.compile(r"personne\('\w+'")


def emprunts(dossier):
    """ce que l'image du film doit à d'autres, lu dans son code : lieux, sols, meubles (Poly Haven, ambientCG), personne (MakeHuman, CMU)"""
    t = "".join((dossier / f).read_text(encoding="utf-8") for f in ("film.json", "film.js")); t += (ICI / "freins.js").read_text(encoding="utf-8") if "freins.js" in t else ""; l = list(dict.fromkeys(nom for cle, nom in EMPRUNTS if re.search(cle, t)))
    return "photographiés, CC0 (Poly Haven, ambientCG) : " + ", ".join(l) + (" ; personne MakeHuman (CC0), gestes captés par l'université Carnegie-Mellon (CMU)" if PERSONNE.search(t) else "")


def objets(voulus=()):
    for p in sorted(FILMS.glob("*/film.json")):
        s = json.loads(p.read_text(encoding="utf-8"))
        if s.get("page") and not s.get("bloc") and (not voulus or s["objet"] in voulus): yield p.parent, s


REPERTOIRE = lambda s: FILMS / s["objet"]


def noms(s):
    lot, n = (RACINE / s["page"]).parent, s["objet"] + "_fonctionnement"
    return lot, {"mp4": "Films/%s.mp4" % n, "webm": "Films/%s.webm" % n, "vtt": "Films/%s.fr.vtt" % n, "affiche": "Images/%s.jpg" % n, "bande": "Images/%s_bande.jpg" % n}


def video(T, t):
    """l'instant t du film, en secondes de la vidéo : le film se joue à son propre rythme (`tempo`), après l'accroche"""
    return t / T.get("tempo", 1.0) + T["accroche"]


def moments(s, T):
    """[titre, début, fin] de chaque image de la bande, en secondes de la vidéo : du geste qui précède la phrase à celui qui la suit."""
    v, ph, l, dec, fin = T["voix"], T["phrases"], [], 1 if T["accroche"] else 0, T["video"]
    for x in s["etapes"]:
        i, j = x["phrases"]; a = min(video(T, ph[i]["a"]), v[i + dec]["a"]) - 0.3; b = min(video(T, ph[j + 1]["a"]), v[j + 1 + dec]["a"]) - 0.35 if j + 1 < len(ph) else fin - 0.1
        l.append([x["titre"], round(max(0, a), 2), round(b, 2)])
    return l


def donnees(s, T):
    """les mots et leur instant ; la question, posée juste avant la phrase suivante : l'image montre alors ce que la question dit"""
    dec = 1 if T["accroche"] else 0; d = {"voix": [[v["a"], v["b"], [[m, a] for m, a, _ in v["mots"]]] for v in T["voix"]]}; q = s.get("question")
    if q:
        i, c, k = q["fin"]; v, n = T["voix"], q["apres"] + dec; d["question"] = {"t": round(max(v[n]["b"] + 0.28, min(video(T, T["phrases"][q["apres"] + 1]["a"]), v[n + 1]["a"]) - 0.3), 2), "titre": q.get("titre", "Que va-t-il se passer ?"), "q": q["q"], "c": q["c"], "bon": q["bon"], "fin": round(video(T, T["phrases"][i][c]) + k, 2), "dit": q["dit"]}
    return d


def vtt(T):
    h = lambda x: "%02d:%02d:%06.3f" % (x // 3600, x % 3600 // 60, x % 60)
    return "\n".join(["WEBVTT", "Kind: captions", "Language: fr", ""] + sum(([h(v["a"]) + " --> " + h(v["b"]), v["dit"], ""] for v in T["voix"]), []))


def bloc(dossier, s):
    T = json.loads((dossier / "temps.json").read_text(encoding="utf-8")); lot, N = noms(s); com = os.path.relpath(RACINE / "_ressources-communes/film3d", lot).replace(os.sep, "/"); M = moments(s, T); n = len(M); sec = round(T["video"]); i = s["id"]
    vue = lambda k: '<span class="f3d-vue"><img data-loupe="non" src="%s" alt="" width="%d" height="211" loading="lazy" style="transform:translateX(-%s%%)"></span>' % (N["bande"], 300 * n, ("%.4f" % (100 * k / n)).rstrip("0").rstrip("."))
    L = [DEBUT, '<link rel="stylesheet" href="%s/film3d.css">' % com, '<details class="o3d-film f3d-volet" id="%s-film-volet">' % i,
         '  <summary>%s<span>🎬 Comment ça marche ? <small>Film en 3D, %d secondes, avec la voix.</small></span></summary>' % (vue(s.get("vignette", 0)), sec), '  <div class="f3d"><div class="f3d-grille">', '  <figure class="o3d-film-ecran f3d-ecran">',
         '    <video id="%s-film" controls playsinline preload="none" width="1200" height="844" poster="%s"' % (i, N["affiche"]), '      aria-label="%s">' % e("Film en 3D de %d secondes, avec la voix : %s. À la fin, toutes les pièces sont nommées." % (sec, s["resume"])),
         '      <source src="%s" type="video/webm">' % N["webm"], '      <source src="%s" type="video/mp4">' % N["mp4"], '      <track kind="captions" src="data:text/vtt;charset=utf-8;base64,%s" srclang="fr" label="Français" default>' % base64.b64encode(vtt(T).encode("utf-8")).decode("ascii"), "    </video>", "  </figure>",
         '  <div class="f3d-sous" hidden>', '    <p class="f3d-texte" lang="fr"></p>', '    <div class="f3d-cote">', '    <p class="f3d-aide">👆 Touche une image : le film rejoue ce moment, puis s\'arrête.</p>', '    <ul class="f3d-bande">']
    for k, (t, a, b) in enumerate(M): L.append('      <li><button type="button" data-de="%s" data-a="%s">%s<b>%s</b></button></li>' % (a, b, vue(k), e(t)))
    L += ["    </ul>", '    <button type="button" class="f3d-raconte">🎤 À toi de raconter</button>', "    </div>"] + (['    <p class="f3d-note">ℹ️ %s</p>' % e(s["note"])] if s.get("note") else []) + ['    <p class="f3d-note">Images calculées par un ordinateur : un modèle simplifié, pas un vrai tournage. Voix de synthèse, bruits fabriqués.</p>', "  </div>", '  <script type="application/json" class="f3d-donnees">%s</script>' % json.dumps(donnees(s, T), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"), "  </div></div>", "</details>", '<script src="%s/film3d.js" defer></script>' % com, FIN]
    return "\n".join(L)


def poser_texte(t, dossier, s):
    """Le texte de la page avec son film. Un générateur de pages l'appelle avant d'écrire (n°283). Le film passe avant l'objet à tourner (« comment ça
    marche ? », puis « tourne-le ») : juste avant son volet ; `"place": "fin"` le laisse après la légende de l'objet."""
    b = bloc(dossier, s); m = BLOC.search(t)
    if m: return t[:m.start()] + b + t[m.end():]
    k = ANCIEN.search(t); t = t[:k.start()].rstrip("\n") + "\n" + t[k.end():].lstrip("\n") if k and s.get("place") != "fin" else t
    f = t.index('id="%s"' % s["id"])
    if s.get("place") == "fin": return ANCIEN.sub(lambda _: b, t, count=1) if k else (lambda o: t[:o] + "\n" + b + t[o:])(f + re.search(r"<ol[^>]*>.*?</ol>", t[f:], re.S).end())
    v = t.rindex('<details class="o3d-volet"', 0, f); return t[:v] + b + "\n" + t[v:]


def pour_page(t, page):
    """le même geste, pour un générateur qui ne connaît que sa page"""
    page = pathlib.Path(page).resolve()
    for dossier, s in objets():
        if (RACINE / s["page"]).resolve() == page and (dossier / "temps.json").exists(): t = poser_texte(t, dossier, s)
    return t


def ecrire(dossier, s):
    p = RACINE / s["page"]; t = p.read_text(encoding="utf-8"); n = poser_texte(t, dossier, s)
    if n != t: p.write_text(n, encoding="utf-8")
    return n != t


def medias(dossier, s, R):
    """film, affiche, bande d'images, sous-titres, repères à toucher ; les fichiers de l'ancien « pièce par pièce » s'en vont."""
    lot, N = noms(s); T = json.loads((R / "temps.json").read_text(encoding="utf-8")); shutil.copy(R / "temps.json", dossier / "temps.json"); (lot / "Films").mkdir(exist_ok=True); (lot / "Images").mkdir(exist_ok=True)
    shutil.copy(R / "film.mp4", lot / N["mp4"]); shutil.copy(R / "film.webm", lot / N["webm"]); (lot / N["vtt"]).write_text(vtt(T), encoding="utf-8"); ff = lambda *x: subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, x)], check=True)
    ff("-i", R / "film.jpg", "-vf", "scale=960:676:flags=lanczos", "-q:v", "3", lot / N["affiche"]); im = [R / ("_b%d.jpg" % k) for k in range(len(s["etapes"]))]
    for f, x in zip(im, s["etapes"]): ff("-ss", "%.3f" % video(T, x["image"]), "-i", R / "film.mp4", "-frames:v", "1", "-vf", "scale=300:211:flags=lanczos", "-q:v", "2", f)
    ff(*sum((["-i", f] for f in im), []), "-filter_complex", "hstack=inputs=%d" % len(im), "-q:v", "4", lot / N["bande"]); [f.unlink() for f in im]
    D = json.loads(REPERES.read_text(encoding="utf-8")); vieux = s["objet"] + "_pieces.jpg"; D.pop(vieux, None); D[pathlib.Path(N["affiche"]).name] = {"reperes": [[n, round(x * 0.8), round(y * 0.8)] for n, x, y in json.loads((R / "pastilles.json").read_text(encoding="utf-8"))]}
    REPERES.write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for f in [lot / "Images" / vieux] + [lot / "Films" / (s["objet"] + "_pieces" + x) for x in (".mp4", ".webm", ".fr.vtt")] + list((lot / "Audio").glob("objet3d_%s_piece*" % s["objet"])):
        if f.exists(): f.unlink()
    shutil.rmtree(lot / "_generation" / ("voix_objet3d_" + s["objet"]), ignore_errors=True); credit(lot, N, s)


def credit(lot, N, s):
    """la ligne du film dans SOURCES_MEDIAS.md, à la place de celle de l'ancien film (ou de la sienne, si elle existe déjà)"""
    p = lot / "SOURCES_MEDIAS.md"; t = p.read_text(encoding="utf-8"); n = s["objet"] + "_fonctionnement"
    neuf = "| `%s` · `.mp4` · `.fr.vtt` ; `%s` (affiche = dernière image, n°176) ; `%s` (la bande d'images) | Le film « Comment ça marche ? » : %s. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/%s/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; %s (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « %s » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |" % (N["webm"], N["affiche"], N["bande"], s["resume"], s["objet"], emprunts(REPERTOIRE(s)), json.loads((REPERTOIRE(s) / "temps.json").read_text(encoding="utf-8")).get("narrateur", "?"))
    r = re.compile(r"^\| `Films/(?:%s_pieces\.mp4|%s\.webm)`.*$" % (re.escape(s["objet"]), re.escape(n)), re.M)
    if not r.search(t): raise SystemExit("SOURCES_MEDIAS.md : aucune ligne à remplacer pour " + s["objet"] + " (l'ajouter à la main)")
    p.write_text(r.sub(lambda _: neuf, t, count=1), encoding="utf-8")


def principal():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--verifier" in sys.argv:
        mal = lus = 0; attente = [s["objet"] for d, s in objets() if not (d / "temps.json").exists()]
        for dossier, s in objets():
            if s["objet"] in attente: continue
            lus += 1; t = (RACINE / s["page"]).read_text(encoding="utf-8"); m = BLOC.search(t); lot, N = noms(s); manque = [f for f in N.values() if not (lot / f).exists()]
            if not m or m.group(0) != bloc(dossier, s) or manque: mal += 1; print("✘ %s : %s" % (s["objet"], "bloc absent" if not m else "fichier absent : " + ", ".join(manque) if manque else "bloc pas à jour (poser.py --bloc)"))
        print("%d film(s) posé(s) et relu(s), %d à revoir%s" % (lus, mal, " ; pas encore posés : " + ", ".join(attente) if attente else "")); return 2 if not lus else 1 if mal else 0
    if "--bloc" in sys.argv:
        for dossier, s in objets(a):
            if (dossier / "temps.json").exists(): print("✔" if ecrire(dossier, s) else "=", s["objet"])
        return 0
    R = pathlib.Path(a[0])
    for dossier, s in objets(a[1:]):
        r = R / s["objet"]
        if not (r / "film.webm").exists() or not (r / "pastilles.json").exists(): print("… %s : pas encore rendu" % s["objet"]); continue
        medias(dossier, s, r); ecrire(dossier, s); lot, N = noms(s); print("✔ %s : %s (%s)" % (s["objet"], s["page"].split("/")[-1], ", ".join("%.1f Mo" % ((lot / N[k]).stat().st_size / 1e6) for k in ("webm", "mp4"))))
    return 0


if __name__ == "__main__":
    sys.exit(principal())
