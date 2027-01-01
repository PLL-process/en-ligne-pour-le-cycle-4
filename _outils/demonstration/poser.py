#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Règle d'or n°394 : la correction démontre, la manipulation est guidée — le poseur.

Pascal, 22/12/2026 : « les corrections doivent justifier la réponse car bien souvent on a la correction sans savoir la
raison […] démontrer un résultat comme pour un exercice de maths bien corrigé » ; « on demande d'entrer des IP, sans
donner la méthode avec captures d'écran à l'appui ou courte vidéo didactique » ; « valable pour n'importe quel logiciel
ou site comme Vittascience ».

La donnée est à côté de la page : `demonstrations_<lot>.json`.

  "page"            : le nom du fichier HTML
  "demonstrations"  : [ { "id", "correction": "<valeur de data-check>" | "place": {"avant"|"apres": "<extrait unique>"},
                          "titre", "cherche", "sait": [..], "etapes": [ {"fait", "calcul"?, "pourquoi", "image"?} ],
                          "resultat", "verifie" } ]
  "methodes"        : [ { "id", "logiciel", "place": {...}, "titre", "film"? : {"src","affiche","sous_titres","duree","credit"},
                          "etapes": [ {"fais", "vois", "pourquoi"?, "image"?} ], "bloque"?: [..], "credit"? } ]
  image             : { "src", "alt", "legende"?, "repere"?, "vise"? et "zoom"? : [x, y, largeur, hauteur] en % de l'image entière } — le cadre jaune est posé par la
                      page : la capture n'est jamais retouchée (n°389).
                      "repere" : SVG local dérivé <nom-original>_repere_bNN.svg ; src reste la preuve ouverte en grand.
                      Le repère porte déjà cadrage et annotations : ne pas superposer les cadres ou le zoom anciens.

Les textes acceptent le HTML en ligne (<b>, <br>, <code>). Le bloc est écrit entre deux repères et se rejoue sans dérive.

    python3 _outils/demonstration/poser.py <demonstrations_….json> [--verifier]
    python3 _outils/demonstration/poser.py --verifier-tout
Sortie : 0 à jour ou écrit · 1 pas à jour (--verifier) ou donnée refusée · 2 rien pu lire.
"""
import html, json, pathlib, re, subprocess, sys
from xml.etree import ElementTree

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
sys.path.insert(0, str(RACINE / "_outils"))
from couches_posees import nu  # noqa: E402
CSS = (ICI / "demonstration.css").read_text(encoding="utf-8").strip()
STYLE = '<style id="demonstration-394">\n%s\n</style>'


def att(t):
    return html.escape(re.sub(r"<[^>]+>", "", t), quote=True)


UNITES = r"%|€|°C|k?Wh?|m?Ah?|[hkM]?Pa|N(?:·m)?|Ω|[kcm]?m[²³]?|km/h|m/s|kg/m³|[km]?g|Mt|[tVh]|ms|µ[sgm]|min|s"


def typo(t):
    """Espace insécable devant : ; ? ! », après «, entre un nombre et son unité, après = ≈ → (hors balises)."""
    bouts = re.split(r"(<[^>]+>|&[a-z#0-9]+;)", t)
    for i, b in enumerate(bouts):
        if not b.startswith("<") and not b.startswith("&"):
            b = re.sub(r" ([:;?!»])", "\u00a0\\1", b); b = re.sub(r"« ", "«\u00a0", b)
            b = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0", b)  # « 1 980 000 » ne se coupe pas en fin de ligne
            b = re.sub(r"(?<=\d) (?=(?:%s)(?![\w/·]))" % UNITES, "\u00a0", b); bouts[i] = re.sub(r"(?<=[=≈→]) ", "\u00a0", b)
    return "".join(bouts).replace("\u00a0", "&nbsp;")


def figure(im, dossier, ou):
    p = dossier / im["src"]
    if not p.exists(): raise SystemExit("✘ %s : image absente %s" % (ou, im["src"]))
    if len(im.get("alt", "")) < 30: raise SystemExit("✘ %s : alternative trop courte pour %s" % (ou, im["src"]))
    dim = haut = ""
    if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
        from PIL import Image
        with Image.open(p) as original:
            w, h = original.size
        dim = ' width="%d" height="%d"' % (w, h)
        if h > 0.7 * w: haut = ' style="max-width:%dpx"' % round(min(420, 330 * w / h))      # une image haute ne prend pas tout l'écran
    if "repere" in im:
        # Le SVG affiche le repère déjà validé ; le lien reste le PNG authentique.
        rep = im["repere"]
        if not isinstance(rep, str):
            raise SystemExit("✘ %s : repère non textuel" % ou)
        chemin = pathlib.PurePosixPath(rep)
        source = pathlib.PurePosixPath(im["src"])
        marque = re.fullmatch(re.escape(source.stem) + r"_repere_(b[0-9]+)\.svg", chemin.name)
        fichier = dossier / rep
        if (chemin.is_absolute() or chemin.parent != source.parent or marque is None
                or not fichier.is_file() or dossier.resolve() not in fichier.resolve().parents):
            raise SystemExit("✘ %s : repère absent ou incompatible avec la preuve %s" % (ou, rep))
        try:
            svg = ElementTree.parse(fichier).getroot()
            rw, rh = (int(svg.attrib[k]) for k in ("width", "height"))
            if svg.tag != "{http://www.w3.org/2000/svg}svg" or min(rw, rh) <= 0:
                raise ValueError("dimensions ou racine SVG invalides")
        except (ElementTree.ParseError, OSError, KeyError, ValueError) as err:
            raise SystemExit("✘ %s : repère SVG invalide %s (%s)" % (ou, rep, err)) from err
        if im.get("zoom"): haut = ""  # Le cadrage est déjà inclus dans le SVG.
        leg = "<figcaption>%s</figcaption>" % typo(im["legende"]) if im.get("legende") else ""
        return ('<figure class="dm-fig"><a class="dm-cadre" href="%s" target="_blank" rel="noopener" title="Ouvrir l’image en grand"%s>'
                '<img src="%s" width="%d" height="%d" loading="lazy" alt="%s" style="display:block;width:100%%;height:auto;max-width:100%%;" data-%s-repere="1"></a>%s</figure>'
                % (im["src"], haut, rep, rw, rh, att(im["alt"]), marque.group(1), leg))
    vise, taille = "", ""
    z = im.get("zoom")                                    # [x, y, largeur, hauteur] en % : on ne montre que cette zone, le fichier reste entier
    if z:
        haut = ' style="aspect-ratio:%d/%d"' % (round(w * z[2] / 10), round(h * z[3] / 10))
        taille = ' style="position:absolute;max-width:none;width:%.2f%%;left:%.2f%%;top:%.2f%%"' % (1e4 / z[2], -100 * z[0] / z[2], -100 * z[1] / z[3])
    if im.get("vise"):
        for v in (im["vise"] if isinstance(im["vise"][0], list) else [im["vise"]]):
            if z: v = [round(q, 2) for q in ((v[0] - z[0]) * 100 / z[2], (v[1] - z[1]) * 100 / z[3], v[2] * 100 / z[2], v[3] * 100 / z[3])]
            vise += '<span class="dm-vise" aria-hidden="true" style="left:%s%%;top:%s%%;width:%s%%;height:%s%%"></span>' % tuple(v)
    leg = "<figcaption>%s</figcaption>" % typo(im["legende"]) if im.get("legende") else ""
    return '<figure class="dm-fig"><a class="dm-cadre" href="%s" target="_blank" rel="noopener" title="Ouvrir l’image en grand"%s><img src="%s"%s%s loading="lazy" alt="%s">%s</a>%s</figure>' % (im["src"], haut, im["src"], dim, taille, att(im["alt"]), vise, leg)


def exiger(d, champs, ou):
    for c in champs:
        if not d.get(c): raise SystemExit("✘ %s : « %s » manque" % (ou, c))


def demo(d, dossier):
    ou = "démonstration « %s »" % d.get("id"); exiger(d, ["id", "titre", "cherche", "sait", "etapes", "resultat", "verifie"], ou)
    L = ['<section class="demo" id="%s" aria-label="%s">' % (d["id"], att("La réponse démontrée : " + d["titre"])),
         '<p class="demo-titre">🧭 %s</p>' % typo(d["titre"]),
         '<p class="demo-cherche"><b>On cherche&nbsp;:</b> %s</p>' % typo(d["cherche"]),
         # trois temps, comme en mathématiques (Pascal, 22/12/2026) : hypothèses, démonstration, conclusion encadrée à droite
         '<div class="demo-sait"><p class="demo-temps">Hypothèses <span>ce qu\'on sait déjà</span></p><ul>%s</ul></div>' % "".join("<li>%s</li>" % typo(x) for x in d["sait"]),
         '<p class="demo-temps">Démonstration <span>étape par étape</span></p>', '<ol class="demo-etapes">']
    for i, e in enumerate(d["etapes"], 1):
        exiger(e, ["fait", "pourquoi"], ou + ", étape %d" % i)
        t = "<p>%s</p>" % typo(e["fait"])
        if e.get("calcul"): t += '<p class="demo-calcul">%s</p>' % typo(e["calcul"])
        t += '<p class="demo-pq"><b>Pourquoi&nbsp;?</b> %s</p>' % typo(e["pourquoi"])
        f = figure(e["image"], dossier, ou) if e.get("image") else ""
        L.append('<li%s><div>%s</div>%s</li>' % (' class="avec-image"' if f else "", t, f))
    L += ["</ol>", '<p class="demo-temps">Conclusion <span>le résultat</span></p>', '<p class="demo-res">%s</p>' % typo(re.sub(r"^[a-zà-ÿ](?![A-Z])", lambda m: m[0].upper(), d["resultat"])),
          '<p class="demo-verif">🔁 <b>On vérifie&nbsp;:</b> %s</p>' % typo(d["verifie"])]
    if d.get("credit"): L.append('<p class="dm-credit">%s</p>' % typo(d["credit"]))
    L.append("</section>")
    return "\n".join(L)


def methode(m, dossier):
    ou = "méthode « %s »" % m.get("id"); exiger(m, ["id", "logiciel", "titre", "etapes"], ou)
    L = ['<section class="methode" id="%s" data-logiciel="%s" aria-label="%s">' % (m["id"], att(m["logiciel"]), att("La méthode pas à pas : " + m["titre"])),
         '<p class="methode-titre">🖱 %s</p>' % typo(m["titre"])]
    if m.get("film"):
        f = m["film"]
        for k in ("src", "affiche", "sous_titres"):
            if not (dossier / f[k]).exists(): raise SystemExit("✘ %s : film, fichier absent %s" % (ou, f[k]))
        webm = f["src"].replace(".mp4", ".webm")
        L.append('<details><summary>🎬 Voir le geste en film (%s, avec la voix)</summary><video controls preload="none" poster="%s">%s<source src="%s" type="video/mp4"><track kind="captions" srclang="fr" label="Français" src="%s"></video><p class="dm-credit">%s</p></details>'
                 % (typo(f["duree"]), f["affiche"], '<source src="%s" type="video/webm">' % webm if (dossier / webm).exists() else "", f["src"], f["sous_titres"], typo(f.get("credit", ""))))
    L.append('<ol class="methode-etapes">')
    for i, e in enumerate(m["etapes"], 1):
        exiger(e, ["fais", "vois"], ou + ", étape %d" % i)
        t = "<p>%s</p>" % typo(e["fais"]) + '<p class="methode-vois">👀 <b>Tu dois voir&nbsp;:</b> %s</p>' % typo(e["vois"])
        if e.get("pourquoi"): t += '<p class="methode-pq"><b>Pourquoi&nbsp;?</b> %s</p>' % typo(e["pourquoi"])
        f = figure(e["image"], dossier, ou) if e.get("image") else ""
        L.append('<li%s><div>%s</div>%s</li>' % (' class="avec-image"' if f else "", t, f))
    L.append("</ol>")
    if m.get("bloque"): L.append('<div class="methode-bloque"><b>🧯 Si ça bloque&nbsp;:</b><ul>%s</ul></div>' % "".join("<li>%s</li>" % typo(x) for x in m["bloque"]))
    if m.get("credit"): L.append('<p class="dm-credit">%s</p>' % typo(m["credit"]))
    L.append("</section>")
    return "\n".join(L)


def comparer_bloc(bloc):
    """Comme nu(), mais espace insécable HTML et espace typographique sont équivalents dans le texte.

    Ne touche pas aux attributs (src, href, alt…), ni aux mots ; garde le HTML déjà publié
    si seule cette convention typographique change.
    """
    morceaux = re.split(r"(<[^>]+>)", bloc)
    return nu("".join(m if m.startswith("<") else m.replace("&nbsp;", " ") for m in morceaux))


def placer(s, d, bloc, ou):
    deb, fin = "<!-- demonstration-394 « %s » : début (poser.py, donnée demonstrations_*.json) -->" % d["id"], "<!-- demonstration-394 « %s » : fin -->" % d["id"]
    entier = deb + "\n" + bloc + "\n" + fin
    if deb in s:
        i = s.index(deb); j = s.index(fin, i) + len(fin)
        # mêmes mots : le bloc reste, avec les sigles expliqués et les reliefs qu'il a reçus depuis (24/12/2026)
        return s if comparer_bloc(s[i:j]) == comparer_bloc(entier) else s[:i] + entier + s[j:]
    if d.get("correction") is not None:
        m = re.search(r'data-check="%s"' % re.escape(str(d["correction"])), s)
        if not m: raise SystemExit("✘ %s : aucun data-check=%s" % (ou, d["correction"]))
        c = re.compile(r'<details class="[^"]*\bcorrection\b[^"]*"[^>]*>\s*<summary[^>]*>.*?</summary>', re.S).search(s, m.end())
        if not c: raise SystemExit("✘ %s : aucune correction après data-check=%s" % (ou, d["correction"]))
        i = c.end()
        while True:                      # après « Les réponses, une par une » (questions.py) et les démonstrations déjà posées ici
            n = re.match(r'\s*<!-- (demonstration|questions)-394 « ([^»]+) » : début.*?<!-- \1-394 « \2 » : fin -->', s[i:], re.S)
            if not n: break
            i += n.end()
        return s[:i] + "\n" + entier + s[i:]
    pl = d.get("place") or {}
    for sens in ("avant", "apres"):
        if sens in pl:
            k = s.count(pl[sens])
            if k != 1: raise SystemExit("✘ %s : l'extrait de placement apparaît %d fois" % (ou, k))
            i = s.index(pl[sens]) + (len(pl[sens]) if sens == "apres" else 0)
            return s[:i] + ("\n" if sens == "apres" else "") + entier + ("\n" if sens == "avant" else "") + s[i:]
    raise SystemExit("✘ %s : ni « correction » ni « place »" % ou)


def poser_style(s):
    """La feuille de style, une seule fois. Une page sans balise </head> (elle est facultative en HTML) la reçoit après sa première
    feuille : avant le 23/12/2026, elle n'en recevait aucune, sans que rien ne le dise."""
    st = STYLE % CSS; m = re.search(r'<style id="demonstration-394">.*?</style>', s, re.S)
    if m: return s[:m.start()] + st + s[m.end():]
    for repere, apres in (("</head>", False), ("</style>", True)):
        i = s.find(repere)
        if i >= 0: i += len(repere) * apres; return s[:i] + "\n" * apres + st + "\n" + s[i:] if apres else s[:i] + st + "\n" + s[i:]
    raise SystemExit("✘ ni </head> ni </style> dans la page : où poser la feuille de style ?")


def rendre(fiche):
    j = json.loads(fiche.read_text(encoding="utf-8")); dossier = fiche.parent; page = dossier / j["page"]
    s = avant = page.read_text(encoding="utf-8")
    s = poser_style(s)
    voulus = [x["id"] for x in j.get("demonstrations", []) + j.get("methodes", [])]
    if len(set(voulus)) != len(voulus): raise SystemExit("✘ %s : identifiant en double" % fiche.name)
    for x in re.findall(r"<!-- demonstration-394 « ([^»]+) » : début", s):
        if x not in voulus: s = re.sub(r"\n?<!-- demonstration-394 « %s » : début.*?<!-- demonstration-394 « %s » : fin -->" % (re.escape(x), re.escape(x)), "", s, flags=re.S)
    for d in j.get("demonstrations", []): s = placer(s, d, demo(d, dossier), "démonstration « %s »" % d["id"])
    for d in j.get("methodes", []): s = placer(s, d, methode(d, dossier), "méthode « %s »" % d["id"])
    return page, avant, s, len(j.get("demonstrations", [])), len(j.get("methodes", []))


def main(a):
    tout = "--verifier-tout" in a; verif = tout or "--verifier" in a
    fiches = [pathlib.Path(x) for x in a if not x.startswith("--")]
    if tout:
        fiches = [RACINE / x for x in subprocess.check_output(["git", "-C", str(RACINE), "ls-files", "-z", "--cached", "--others", "--exclude-standard", "*demonstrations_*.json"]).decode().split("\0") if x and "_archive" not in x and (RACINE / x).is_file()]   # une donnée retirée, pas encore indexée, n'est plus à poser
    if not fiches: print("⛔ aucune donnée lue"); return 2
    ko = 0
    for f in fiches:
        page, avant, s, nd, nm = rendre(f)
        if verif:
            if s != avant: ko += 1; print("✘ %s : pas à jour avec %s" % (page.name, f.name))
        elif s != avant: page.write_text(s, encoding="utf-8")
        if not (verif and s != avant): print("✅ %s : %d démonstration(s), %d méthode(s)" % (page.name, nd, nm))
    return 1 if ko else 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
