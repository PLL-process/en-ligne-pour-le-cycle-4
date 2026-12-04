#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""controle_chaines_en_ligne.py — règle d'or n°376 (03/12/2026) : une chaîne se lit de gauche à droite, sur tous les
écrans. Plus aucune chaîne dessinée en colonne, ni de disposition qui la range en colonne au téléphone.

Pascal, 03/12/2026 : « adopter une seule convention, la chaîne d'énergie doit être horizontale : si on leur montre des
chaînes horizontales, verticales, etc., à un moment ils ne sauront plus quoi faire ». La convention de la n°6
(l'information en haut, l'énergie en bas, l'ordre qui descend) reste : chaque chaîne, elle, se lit en ligne.

CE QU'IL LIT
  1. Les dessins fixes : chaque SVG du site (fichier, ou dessin écrit dans une page) qui porte au moins deux fonctions
     d'une même chaîne. Pour l'énergie (ALIMENTER, DISTRIBUER, CONVERTIR, TRANSMETTRE) et pour l'information
     (ACQUÉRIR, TRAITER, COMMUNIQUER), il suit les fonctions dans l'ordre et additionne les écarts : plus de hauteur
     que de largeur, la chaîne est en colonne. STOCKER n'entre pas dans le calcul : la batterie est une branche, sous
     le bloc qui la relie (n°310, piège 1). Plusieurs blocs d'une même fonction (cinq sources possibles, empilées)
     ne comptent pas comme une colonne : chaque bloc est apparié au plus proche de la fonction suivante.
  2. Les moteurs (lecteur pas à pas des chaînes, chaîne à compléter) et les dessins que les pages leur déclarent :
     aucune disposition « etroit » (la colonne du téléphone, retirée le 03/12/2026).
  3. Les chaînes écrites en HTML (synthèses : .fonctions, .ce) : aucune règle CSS ne les passe en colonne
     (flex-direction:column), et chacune est dans un cadre qui défile de côté (.cel).
  4. Le bloc « chaîne en ligne » (_outils/chaine_en_ligne/) est posé, à jour, dans chaque page qui en a besoin.

CE QU'IL NE VOIT PAS
  Une chaîne dessinée en image matricielle (PNG, JPG) ; un SVG dont les blocs sont placés par des transformations
  (translate) : il les lit à leur place écrite, sans les transformations ; une chaîne écrite en HTML sous une autre
  forme que .fonctions ou .ce. La balayeuse du navigateur (skill balayage-navigateur) reste le filet.

    python3 _outils/controle_chaines_en_ligne.py            # tout le site
    python3 _outils/controle_chaines_en_ligne.py <fichier…>  # seulement ces fichiers (SVG ou HTML)

Code de sortie (n°299) : 0 aucune chaîne en colonne · 1 au moins une · 2 rien n'a pu être lu.
"""
import re
import subprocess
import sys
from pathlib import Path

DEPOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DEPOT / "_outils" / "chaine_en_ligne"))
import poser as cel_poser  # noqa: E402

ENERGIE = {"ALIMENTER": 0, "DISTRIBUER": 1, "CONVERTIR": 2, "TRANSMETTRE": 3}
INFORMATION = {"ACQUÉRIR": 0, "TRAITER": 1, "COMMUNIQUER": 2}
TEXTE_RE = re.compile(r"<text\b([^>]*)>\s*([A-ZÉ]+)\s*</text>")
ATTR = lambda a, n: (lambda m: float(m.group(1)) if m else None)(re.search(r'\b' + n + r'="(-?[\d.]+)"', a))
SVG_RE = re.compile(r"<svg\b.*?</svg>", re.S)


def sens(points):
    """« ligne » ou « colonne » pour des points (rang, x, y) d'une chaîne ; None s'il y a moins de deux fonctions."""
    par = {}
    for r, x, y in points:
        par.setdefault(r, []).append((x, y))
    rangs = sorted(par)
    if len(rangs) < 2:
        return None
    dx = dy = 0.0
    for a, b in zip(rangs, rangs[1:]):
        for (x1, y1) in par[a]:
            x2, y2 = min(par[b], key=lambda q: abs(q[0] - x1) + abs(q[1] - y1))
            dx += abs(x2 - x1)
            dy += abs(y2 - y1)
    return ("colonne" if dy > dx else "ligne"), round(dx), round(dy)


def chaines_du_svg(svg):
    """Les chaînes en colonne d'un dessin SVG : [(nom de la chaîne, dx, dy)]."""
    pts = {"énergie": [], "information": []}
    for attrs, mot in TEXTE_RE.findall(svg):
        x, y = ATTR(attrs, "x"), ATTR(attrs, "y")
        if x is None or y is None:
            continue
        if mot in ENERGIE:
            pts["énergie"].append((ENERGIE[mot], x, y))
        elif mot in INFORMATION:
            pts["information"].append((INFORMATION[mot], x, y))
    fautes = []
    for nom, p in pts.items():
        s = sens(p)
        if s and s[0] == "colonne":
            fautes.append((nom, s[1], s[2]))
    return fautes


ETROIT_MOTEUR = re.compile(r'dispo === "etroit"|DEFAUT\.etroit|\betroit:\s*\{(?:h|tailles|vue)\b|"etroit"\s*:\s*"etroit"')
ETROIT_DECL = re.compile(r'(?<![\w$.])etroit\s*:\s*[\{\[]')
COLONNE_CSS = re.compile(r'\.(fonctions|ce)\b[^{}]*\{[^}]*flex-direction:\s*column')
BALISE_CHAINE = re.compile(r'<div class="([^"]*)"')


def controle_page(chemin, html):
    fautes = []
    # 1. les dessins écrits dans la page
    for m in SVG_RE.finditer(html):
        for nom, dx, dy in chaines_du_svg(m.group(0)):
            ligne = html.count("\n", 0, m.start()) + 1
            fautes.append(f"ligne {ligne} : un dessin où la chaîne d'{nom} est en colonne (écarts : {dx} en largeur, {dy} en hauteur)")
    # 2. les déclarations des moteurs (hors des blocs posés, qui sont lus à leur source)
    sans_blocs = re.sub(r"<!-- chaine-(?:pas-a-pas|a-completer|en-ligne) [^ ]+ : début.*?<!-- chaine-(?:pas-a-pas|a-completer|en-ligne) [^ ]+ : fin -->", "", html, flags=re.S)
    sans_blocs = re.sub(r"<!-- chaine-en-ligne [^ ]+ : début.*?<!-- chaine-en-ligne : fin -->", "", sans_blocs, flags=re.S)
    if "CAC_DESSINS" in sans_blocs or "ChainePasAPas(" in sans_blocs:
        for m in ETROIT_DECL.finditer(sans_blocs):
            ligne = sans_blocs.count("\n", 0, m.start()) + 1
            fautes.append(f"vers la ligne {ligne} : une géométrie « etroit » (la colonne du téléphone) dans un dessin déclaré au moteur")
            break
    for nom, rx in (("chaîne pas à pas", r"<!-- chaine-pas-a-pas [^ ]+ : début.*?<!-- chaine-pas-a-pas [^ ]+ : fin -->"),
                    ("chaîne à compléter", r"<!-- chaine-a-completer [^ ]+ : début.*?<!-- chaine-a-completer [^ ]+ : fin -->")):
        for m in re.finditer(rx, html, re.S):
            if ETROIT_MOTEUR.search(m.group(0)):
                fautes.append(f"le bloc « {nom} » de la page est une version qui range la chaîne en colonne au téléphone : reposer le moteur")
    # 3. les chaînes écrites en HTML
    if COLONNE_CSS.search(re.sub(r"@media\s+print\s*\{(?:[^{}]|\{[^{}]*\})*\}", "", html)):
        fautes.append("une règle CSS passe une chaîne écrite en HTML (.fonctions, .ce) en colonne")
    for m in BALISE_CHAINE.finditer(html):
        cl = m.group(1).split()
        if "fonctions" in cl and "cel" not in cl:
            fautes.append(f"ligne {html.count(chr(10), 0, m.start()) + 1} : une chaîne .fonctions sans cadre qui défile (.cel)")
        if cl == ["ce"] and not html.startswith('<div class="cel ce-cadre"', html.rfind("<div", 0, m.start())):
            fautes.append(f"ligne {html.count(chr(10), 0, m.start()) + 1} : une chaîne .ce sans cadre qui défile (.cel)")
    # 4. le bloc commun
    if cel_poser.a_besoin(html):
        try:
            if cel_poser.poser_page(html) != html:
                fautes.append("le bloc « chaîne en ligne » manque ou n'est pas à jour : python3 _outils/chaine_en_ligne/poser.py --site")
        except ValueError as e:
            fautes.append("bloc « chaîne en ligne » : " + str(e))
    return fautes


def controle_moteurs():
    fautes = []
    for src in ("theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/5e/5e_C4.1/_generation/chaine_pas_a_pas/moteur_chaine.js",
                "_outils/chaine_a_completer/chaine.js"):
        p = DEPOT / src
        if p.exists() and ETROIT_MOTEUR.search(p.read_text(encoding="utf-8")):
            fautes.append((src, "le moteur garde une disposition « etroit » (la chaîne en colonne au téléphone)"))
    return fautes


def fichiers_du_site():
    r = subprocess.run(["git", "-C", str(DEPOT), "-c", "core.quotepath=false", "ls-files", "*.html", "*.svg"],
                       capture_output=True, text=True)
    return [DEPOT / f for f in r.stdout.splitlines() if f and not f.startswith("_archive") and "/_archive" not in f]


def principal(args):
    fichiers = [Path(a).resolve() for a in args] if args else fichiers_du_site()
    fichiers = [f for f in fichiers if f.exists()]
    if not fichiers:
        print("PANNE — aucun fichier à lire (code 2)", file=sys.stderr)
        return 2
    toutes, lus, dessins = [], 0, 0
    if not args:
        toutes += controle_moteurs()
    for f in fichiers:
        texte = f.read_text(encoding="utf-8", errors="replace")
        if not re.search(r"DISTRIBUER|CONVERTIR|ACQU[ÉE]RIR|COMMUNIQUER|data-cac=|ChainePasAPas\(|class=\"[^\"]*\b(?:fonctions|ce|cel)\b", texte):
            continue
        lus += 1
        if f.suffix == ".svg":
            dessins += 1
            for nom, dx, dy in chaines_du_svg(texte):
                toutes.append((str(f.relative_to(DEPOT)), f"la chaîne d'{nom} est en colonne (écarts : {dx} en largeur, {dy} en hauteur)"))
        else:
            for m in controle_page(f, texte):
                toutes.append((str(f.relative_to(DEPOT)), m))
    if not lus:
        print("PANNE — aucun fichier ne porte de chaîne : rien n'a été vérifié (code 2)", file=sys.stderr)
        return 2
    for f, m in toutes:
        print("✘", f, "—", m)
    print(f"{lus} fichier(s) qui portent une chaîne lus ({dessins} SVG) · {len(toutes)} chaîne(s) ou disposition(s) en colonne")
    if not toutes:
        print("✅ toutes les chaînes se lisent en ligne, de gauche à droite (n°376)")
    return 1 if toutes else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(principal(sys.argv[1:]))
