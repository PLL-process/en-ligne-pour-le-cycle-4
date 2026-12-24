# -*- coding: utf-8 -*-
"""Pose un film 3D « Comment ça marche ? » dans sa page.
    python3 _outils/film_3d/poser.py <dossier des rendus> [objet…]     allège le film pour le site, copie affiche, bande d'images, repères ; écrit le bloc de la page
                                                                       (--tel-quel : sans l'alléger, pour une répétition)
    python3 _outils/film_3d/poser.py --bloc [objet…]                   réécrit seulement le bloc (texte, moments, question), sans toucher aux médias
    python3 _outils/film_3d/poser.py --verifier                        rien n'est écrit ; sortie 1 si un film posé n'a plus son bloc à jour, ou si un fichier manque

`film.json` dit où va le film (`page`, `id`), ses moments (`etapes`), sa question ; `temps.json` (copié ici à la pose) dit quand chaque mot est prononcé :
un film sans `temps.json` n'est pas encore posé. Facultatifs dans `film.json` :
- `"page"` peut être une liste (le même film dans plusieurs pages) ; `"lot"` dit alors dans quel dossier vivent ses fichiers ;
- `"titre_volet"`, `"vignette"` (le moment, compté depuis 0, dont l'image illustre le volet : plusieurs films d'une page doivent se distinguer), `"ouvert"`,
  `"groupe"` (plusieurs films dans une page : un seul volet ouvert à la fois), `"suite"` (true : pas le premier de la page ; ou la liste des pages où un autre film charge déjà le lecteur commun) ;
- `"legende"`, `"rond"`, `"jumeau"` : la liste des numéros, ce que montre la loupe, le même film en 2D, quand la page ne les porte pas déjà ;
- `"chaine"` : un schéma qui se construit avec le film : `"svg"` (dessiné par un générateur, chaque morceau porte `data-id`), `"nom"`, `"legende"`, `"scenes"` = [[phrase, secondes après son début, [morceaux]], …] ;
- dans `question` : `"arret": [phrase, "a" ou "b", secondes]` cale l'arrêt sur un geste ; sans `"c"` (les réponses), l'élève répond dans son cahier.
Où le poser la première fois : juste avant le volet de l'objet 3D (`id`), ou à la place de « <!-- film-3d : ici « objet » --> » écrit dans la page.
Le lecteur commun : `_ressources-communes/film3d/` (film3d.js, film3d.css, LISEZMOI.md)."""
import base64, html, json, os, pathlib, re, shutil, subprocess, sys
ICI = pathlib.Path(__file__).resolve().parent; RACINE = ICI.parent.parent; FILMS = ICI / "films"; REPERES = RACINE / "_outils/film_reperes/reperes.json"
DEBUT, FIN = "<!-- film-3d v1 : début — « Comment ça marche ? » ; engendré par _outils/film_3d/poser.py -->", "<!-- film-3d v1 : fin -->"
BLOC = re.compile(r"<!-- film-3d v1 : début.*?<!-- film-3d v1 : fin -->", re.S); ANCIEN = re.compile(r"<!-- film-pieces v1 : début.*?<!-- film-pieces v1 : fin -->", re.S)
e = html.escape
# Ce qui vient d'ailleurs dans l'image : le mot du code → ce qu'il désigne (liens, auteurs, licences : SOURCES_MEDIAS.md de ce dossier)
EMPRUNTS = [("colorful_studio_1k", "lieu « Colorful Studio »"), ("large_corridor_1k", "lieu « Large Corridor »"), ("the_sky_is_on_fire_2k", "ciel « The Sky Is On Fire »"), ("abandoned_tank_farm_02_2k", "lieu « Abandoned Tank Farm 02 »"),
            ("moonless_golf_1k", "nuit « Moonless Golf »"), ("apartment.exr", "lieu « Lebombo »"), ("WoodFloor041", "parquet « Wood Floor 041 »"), ("Wood027_2K", "bois « Wood 027 »"), (r"mat\.bois\(", "bois « Wood 027 »"),
            (r'"nom": "stone"', "sol « Marble 012 »"), (r'"nom": "paving"', "pavés « Paving Stones 070 »"), (r'"nom": "grass"|\'herbe\'', "herbe « Grass 004 »"), ("sandstone_cracks_2k", "terre « Sandstone Cracks »"), (r"'beton'", "béton « Sandstone Cracks »"), (r"'carton'|mat\.carton\(", "carton « Paper 001 »"),
            ("chair.shell-stacking", "chaise « School Chair 01 »"), ("shelf.steel-frame", "étagère « Steel Frame Shelves 02 »"), ("table.coffee-industrial", "table « Industrial Coffee Table »"), ("plant.floor-02", "plante « Potted Plant 02 »"), ("plant.floor-tall", "plante « Potted Plant 01 »")]
PERSONNE = re.compile(r"personne\('\w+'")


def emprunts(dossier):
    """ce que l'image du film doit à d'autres, lu dans son code : lieux, sols, meubles (Poly Haven, ambientCG), personne (MakeHuman, CMU)"""
    t = "".join((dossier / f).read_text(encoding="utf-8") for f in ("film.json", "film.js")); t += (ICI / "freins.js").read_text(encoding="utf-8") if "freins.js" in t else ""; l = list(dict.fromkeys(nom for cle, nom in EMPRUNTS if re.search(cle, t)))
    return "photographiés, CC0 (Poly Haven, ambientCG) : " + ", ".join(l) + (" ; personne MakeHuman (CC0), gestes captés par l'université Carnegie-Mellon (CMU)" if PERSONNE.search(t) else "")


def objets(voulus=()):
    for p in sorted(FILMS.glob("*/film.json")):
        s = json.loads(p.read_text(encoding="utf-8"))
        if s.get("page") and (not voulus or s["objet"] in voulus): yield p.parent, s


def pages(s):
    return s["page"] if isinstance(s["page"], list) else [s["page"]]


def bloc_de(t, s):
    """le bloc de CE film dans la page (une page peut en porter plusieurs)"""
    return next((m for m in BLOC.finditer(t) if 'id="%s-film-volet"' % s["id"] in m.group(0)), None)


REPERTOIRE = lambda s: FILMS / s["objet"]


def noms(s):
    lot, n = RACINE / s["lot"] if s.get("lot") else (RACINE / pages(s)[0]).parent, s["objet"] + "_fonctionnement"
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
    if s.get("chaine"): d["chaine"] = [[round(video(T, T["phrases"][i]["a"]) + k, 2), m] for i, k, m in s["chaine"]["scenes"]]
    if q:
        v, n = T["voix"], q["apres"] + dec; quand = max(v[n]["b"] + 0.28, min(video(T, T["phrases"][q["apres"] + 1]["a"]), v[n + 1]["a"]) - 0.3)
        if "arret" in q: i, c, k = q["arret"]; quand = max(v[n]["b"] + 0.28, video(T, T["phrases"][i][c]) + k)
        d["question"] = {"t": round(quand, 2), "titre": q.get("titre", "Que va-t-il se passer ?"), "q": q["q"], "c": q.get("c", [])}
        if q.get("c"): i, c, k = q["fin"]; d["question"].update({"bon": q["bon"], "fin": round(video(T, T["phrases"][i][c]) + k, 2), "dit": q["dit"]})
    return d


def vtt(T):
    h = lambda x: "%02d:%02d:%06.3f" % (x // 3600, x % 3600 // 60, x % 60)
    return "\n".join(["WEBVTT", "Kind: captions", "Language: fr", ""] + sum(([h(v["a"]) + " --> " + h(v["b"]), v["dit"], ""] for v in T["voix"]), []))


def schema(lot, s):
    """le schéma qui se construit avec le film : le SVG de son générateur, posé en ligne, ses id préfixés ; chaque morceau nommé dans `scenes` doit exister"""
    c = s.get("chaine")
    if not c: return []
    t = re.sub(r'\scontent="[^"]*"', "", (lot / c["svg"]).read_text(encoding="utf-8").strip(), count=1); t = re.sub(r'(<svg\b[^>]*?) width="\d+" height="\d+" style="[^"]*"', r"\1", t, count=1); pref = s["id"] + "-ch-"
    for i in re.findall(r' id="([^"]+)"', t): t = t.replace(' id="%s"' % i, ' id="%s%s"' % (pref, i)).replace("url(#%s)" % i, "url(#%s%s)" % (pref, i))
    t = t.replace("<svg ", '<svg data-loupe="non" ', 1)                       # toucher un bloc rejoue le film : la loupe de la page ne s'ouvre pas
    t = t.replace('aria-labelledby="t d"', 'aria-labelledby="%st %sd"' % (pref, pref)); la = set(re.findall(r'data-id="([^"]+)"', t)); dits = {m for _, _, l in c["scenes"] for m in l}
    if dits - la or la - dits: raise SystemExit("✘ %s : morceaux du schéma sans dessin %s, ou jamais montrés %s" % (s["objet"], sorted(dits - la), sorted(la - dits)))
    return ['  <figure class="f3d-chaine">', '    <div class="cel" data-cel-nom="%s">' % e(c["nom"]), "    " + t.replace("\n", " "), "    </div>", "    <figcaption>%s</figcaption>" % e(c["legende"]), "  </figure>"]


def bloc(dossier, s, page):
    T = json.loads((dossier / "temps.json").read_text(encoding="utf-8")); lot, N = noms(s); ici = (RACINE / page).parent; vers = lambda d: os.path.relpath(d, ici).replace(os.sep, "/"); com = vers(RACINE / "_ressources-communes/film3d")
    if ici != lot: N = {k: vers(lot) + "/" + v for k, v in N.items()}
    M = moments(s, T); n = len(M); sec = round(T["video"]); i = s["id"]; suite = page in s["suite"] if isinstance(s.get("suite"), list) else s.get("suite")
    vue = lambda k: '<span class="f3d-vue"><img data-loupe="non" src="%s" alt="" width="%d" height="211" loading="lazy" style="transform:translateX(-%s%%)"></span>' % (N["bande"], 300 * n, ("%.4f" % (100 * k / n)).rstrip("0").rstrip("."))
    L = [DEBUT] + ([] if suite else ['<link rel="stylesheet" href="%s/film3d.css">' % com]) + ['<details class="o3d-film f3d-volet" id="%s-film-volet"%s%s>' % (i, ' name="%s"' % s["groupe"] if s.get("groupe") else "", " open" if s.get("ouvert") else ""),
         '  <summary>%s<span>🎬 %s <small>Film en 3D, %d secondes, avec la voix.</small></span></summary>' % (vue(s.get("vignette", 0)), e(s.get("titre_volet", "Comment ça marche ?")), sec), '  <div class="f3d%s"><div class="f3d-grille">' % (" f3d-avec-chaine" if s.get("chaine") else ""), '  <figure class="o3d-film-ecran f3d-ecran">',
         '    <video id="%s-film" controls playsinline preload="none" width="1200" height="844" poster="%s"' % (i, N["affiche"]), '      aria-label="%s">' % e("Film en 3D de %d secondes, avec la voix : %s. À la fin, toutes les pièces sont nommées." % (sec, s["resume"])),
         '      <source src="%s" type="video/webm">' % N["webm"], '      <source src="%s" type="video/mp4">' % N["mp4"], '      <track kind="captions" src="data:text/vtt;charset=utf-8;base64,%s" srclang="fr" label="Français" default>' % base64.b64encode(vtt(T).encode("utf-8")).decode("ascii"), "    </video>", "  </figure>",
         '  <div class="f3d-sous" hidden>', '    <p class="f3d-texte" lang="fr"></p>', '    <div class="f3d-cote">', '    <p class="f3d-aide">👆 Touche une image : le film rejoue ce moment, puis s\'arrête.</p>', '    <ul class="f3d-bande">']
    for k, (t, a, b) in enumerate(M): L.append('      <li><button type="button" data-de="%s" data-a="%s">%s<b>%s</b></button></li>' % (a, b, vue(k), e(t)))
    L += ["    </ul>", '    <button type="button" class="f3d-raconte">🎤 À toi de raconter</button>', "    </div>"] + (['    <p class="f3d-note">ℹ️ %s</p>' % e(s["note"])] if s.get("note") else []) + ['    <p class="f3d-note">Images calculées par un ordinateur : un modèle simplifié, pas un vrai tournage. Voix de synthèse, bruits fabriqués.</p>', "  </div>", *schema(lot, s), '  <script type="application/json" class="f3d-donnees">%s</script>' % json.dumps(donnees(s, T), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"), *(["  </div>", *nombres(s), "  </div>"] if nombres(s) else ["  </div></div>"]), "</details>"] + ([] if suite else ['<script src="%s/film3d.js" defer></script>' % com]) + [FIN]
    return "\n".join(L)


def nombres(s):
    """la légende numérotée, la loupe expliquée, le même film en 2D : pour une page qui ne les porte pas déjà"""
    L = []
    if s.get("legende"): L += ['  <div class="f3d-nums">', "    <p><b>Les numéros de l'image</b></p>", '    <ol class="f3d-liste">'] + ["      <li>%s</li>" % e(x) for x in s["legende"]] + ["    </ol>"] + (["    <p>🔎 <b>Dans le rond</b> : %s</p>" % e(s["rond"])] if s.get("rond") else []) + ["  </div>"]
    if s.get("jumeau"):
        j = s["jumeau"]; L += ['  <details class="f3d-jumeau">', "    <summary>🎬 %s</summary>" % e(j["titre"]), '    <figure class="f3d-plat">', '      <video id="%s-2d" controls playsinline preload="none" width="960" height="676" poster="%s"' % (s["id"], j["affiche"]), '        aria-label="%s">' % e(j["alt"])] + ['        <source src="%s" type="video/%s">' % (f, f.rsplit(".", 1)[-1]) for f in j["films"]]
        L += ['        <track kind="captions" src="data:text/vtt;charset=utf-8;base64,%s" srclang="fr" label="Français" default>' % base64.b64encode((RACINE / pages(s)[0]).parent.joinpath(j["vtt"]).read_bytes()).decode("ascii"), "      </video>", "    </figure>", "  </details>"]
    return L


def poser_texte(t, dossier, s, page):
    """Le texte de la page avec son film. Un générateur de pages l'appelle avant d'écrire (n°283). Le film passe avant l'objet à tourner (« comment ça
    marche ? », puis « tourne-le ») : juste avant son volet ; `"place": "fin"` le laisse après la légende de l'objet."""
    b = bloc(dossier, s, page); m = bloc_de(t, s) or re.search(r"<!-- film-3d : ici « %s » -->" % re.escape(s["objet"]), t)
    if m: return t[:m.start()] + b + t[m.end():]
    k = ANCIEN.search(t); t = t[:k.start()].rstrip("\n") + "\n" + t[k.end():].lstrip("\n") if k and s.get("place") != "fin" else t
    f = t.index('id="%s"' % s["id"])
    if s.get("place") == "fin": return ANCIEN.sub(lambda _: b, t, count=1) if k else (lambda o: t[:o] + "\n" + b + t[o:])(f + re.search(r"<ol[^>]*>.*?</ol>", t[f:], re.S).end())
    v = t.rindex('<details class="o3d-volet"', 0, f); return t[:v] + b + "\n" + t[v:]


def pour_page(t, page):
    """le même geste, pour un générateur qui ne connaît que sa page"""
    page = pathlib.Path(page).resolve()
    for dossier, s in objets():
        for q in pages(s):
            if (RACINE / q).resolve() == page and (dossier / "temps.json").exists(): t = poser_texte(t, dossier, s, q)
    return t


def ecrire(dossier, s):
    change = False
    for q in pages(s):
        p = RACINE / q; t = p.read_text(encoding="utf-8"); n = poser_texte(t, dossier, s, q)
        if n != t: p.write_text(n, encoding="utf-8"); change = True
    return change


def medias(dossier, s, R):
    """film, affiche, bande d'images, sous-titres, repères à toucher ; les fichiers de l'ancien « pièce par pièce » s'en vont."""
    lot, N = noms(s); T = json.loads((R / "temps.json").read_text(encoding="utf-8")); shutil.copy(R / "temps.json", dossier / "temps.json"); (lot / "Films").mkdir(exist_ok=True); (lot / "Images").mkdir(exist_ok=True)
    (lot / N["vtt"]).write_text(vtt(T), encoding="utf-8"); ff = lambda *x: subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, x)], check=True)
    if "--tel-quel" in sys.argv: shutil.copy(R / "film.mp4", lot / N["mp4"]); shutil.copy(R / "film.webm", lot / N["webm"])
    else:      # le film calculé est presque sans perte ; celui du site pèse un tiers de moins, à l'œil le même (comparé image à image, 24/12/2026)
        ff("-i", R / "film.mp4", "-c:v", "libx264", "-preset", "slow", "-crf", "28", "-g", "50", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "copy", lot / N["mp4"])
        ff("-i", R / "film.mp4", "-i", R / "film.webm", "-map", "0:v", "-map", "1:a", "-c:v", "libvpx-vp9", "-crf", "38", "-b:v", "0", "-g", "50", "-row-mt", "1", "-cpu-used", "2", "-pix_fmt", "yuv420p", "-c:a", "copy", lot / N["webm"])
    ff("-i", R / "film.jpg", "-vf", "scale=960:676:flags=lanczos", "-q:v", "3", lot / N["affiche"]); im = [R / ("_b%d.jpg" % k) for k in range(len(s["etapes"]))]
    for f, x in zip(im, s["etapes"]): ff("-ss", "%.3f" % video(T, x["image"]), "-i", R / "film.mp4", "-frames:v", "1", "-vf", "scale=300:211:flags=lanczos", "-q:v", "2", f)
    ff(*sum((["-i", f] for f in im), []), "-filter_complex", "hstack=inputs=%d" % len(im), "-q:v", "4", lot / N["bande"]); [f.unlink() for f in im]
    D = json.loads(REPERES.read_text(encoding="utf-8")); vieux = s["objet"] + "_pieces.jpg"; D.pop(vieux, None); P = json.loads((R / "pastilles.json").read_text(encoding="utf-8"))
    if P: D[pathlib.Path(N["affiche"]).name] = {"reperes": [[n, round(x * 0.8), round(y * 0.8)] for n, x, y in P]}
    REPERES.write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for f in [lot / "Images" / vieux] + [lot / "Films" / (s["objet"] + "_pieces" + x) for x in (".mp4", ".webm", ".fr.vtt")] + list((lot / "Audio").glob("objet3d_%s_piece*" % s["objet"])):
        if f.exists(): f.unlink()
    shutil.rmtree(lot / "_generation" / ("voix_objet3d_" + s["objet"]), ignore_errors=True); credit(lot, N, s)


def ligne(s):
    """ce que SOURCES_MEDIAS.md dit du film (cinq colonnes)"""
    N = noms(s)[1]; return "| `%s` · `.mp4` · `.fr.vtt` ; `%s` (affiche = dernière image, n°176) ; `%s` (la bande d'images) | Le film « Comment ça marche ? » : %s. Voix, bruits de l'objet, mots sous le film, arrêt « Que va-t-il se passer ? » ; numéros touchables (n°392) | Création originale de ce dépôt : modèle, mouvements et caméra écrits en code (`_outils/film_3d/films/%s/`), mis en scène avec three.js 0.180.0 (licence MIT, absent de la page), images calculées avec Blender Cycles ; %s (liens et auteurs : `_outils/film_3d/SOURCES_MEDIAS.md`) ; bruits calculés (`_outils/film_3d/bruitage.py`), aucun son emprunté ; voix de synthèse « %s » (ElevenLabs, par vidIQ), choisie par Pascal le 23/12/2026 | Images et bruits : CC0, comme les images du dépôt ; voix : fabriquée pour ce site avec le compte vidIQ de Pascal, dont les conditions en permettent la publication sans crédit obligatoire |" % (N["webm"], N["affiche"], N["bande"], s["resume"], s["objet"], emprunts(REPERTOIRE(s)), json.loads((REPERTOIRE(s) / "temps.json").read_text(encoding="utf-8")).get("narrateur", "?"))


def credit(lot, N, s):
    """la ligne du film dans SOURCES_MEDIAS.md, à la place de celle de l'ancien film (ou de la sienne, si elle existe déjà)"""
    p = lot / "SOURCES_MEDIAS.md"; t = p.read_text(encoding="utf-8"); n = s["objet"] + "_fonctionnement"; neuf = ligne(s)
    r = re.compile(r"^\| `Films/(?:%s_pieces\.mp4|%s\.webm)`.*$" % (re.escape(s["objet"]), re.escape(n)), re.M)
    if r.search(t): p.write_text(r.sub(lambda _: neuf, t, count=1), encoding="utf-8"); return
    m = re.search(r"^\| `Films/%s_fonctionnement\.webm`.*\n" % re.escape(s.get("images_de", "?")), t, re.M)            # le même film sans numéros : à la suite de l'autre
    if not m: raise SystemExit("SOURCES_MEDIAS.md : aucune ligne à remplacer pour " + s["objet"] + " (l'ajouter à la main)")
    p.write_text(t[:m.end()] + neuf + "\n" + t[m.end():], encoding="utf-8")


def principal():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--verifier" in sys.argv:
        mal = lus = 0; attente = [s["objet"] for d, s in objets() if not (d / "temps.json").exists()]
        for dossier, s in objets():
            if s["objet"] in attente: continue
            lus += 1; lot, N = noms(s); manque = [f for f in N.values() if not (lot / f).exists()]
            for q in pages(s):
                m = bloc_de((RACINE / q).read_text(encoding="utf-8"), s)
                if not m or m.group(0) != bloc(dossier, s, q) or manque: mal += 1; print("✘ %s, %s : %s" % (s["objet"], q.split("/")[-1], "bloc absent" if not m else "fichier absent : " + ", ".join(manque) if manque else "bloc pas à jour (poser.py --bloc)"))
        print("%d film(s) posé(s) et relu(s), %d à revoir%s" % (lus, mal, " ; pas encore posés : " + ", ".join(attente) if attente else "")); return 2 if not lus else 1 if mal else 0
    if "--bloc" in sys.argv:
        for dossier, s in objets(a):
            if (dossier / "temps.json").exists(): print("✔" if ecrire(dossier, s) else "=", s["objet"])
        return 0
    R = pathlib.Path(a[0])
    for dossier, s in objets(a[1:]):
        r = R / s["objet"]
        if not (r / "film.webm").exists() or not (r / "pastilles.json").exists(): print("… %s : pas encore rendu" % s["objet"]); continue
        medias(dossier, s, r); ecrire(dossier, s); lot, N = noms(s); print("✔ %s : %s (%s)" % (s["objet"], ", ".join(q.split("/")[-1] for q in pages(s)), ", ".join("%.1f Mo" % ((lot / N[k]).stat().st_size / 1e6) for k in ("webm", "mp4"))))
    return 0


if __name__ == "__main__":
    sys.exit(principal())
