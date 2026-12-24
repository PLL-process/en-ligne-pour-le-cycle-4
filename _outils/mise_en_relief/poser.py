#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mise en relief d'une synthèse élève : peu de mots marqués, un rôle par signe, et le mode « Je me teste ».

    python3 _outils/mise_en_relief/poser.py marques/5e_C5.1.json      # pose (ou repose) les marques, la légende, le mode
    python3 _outils/mise_en_relief/poser.py --verifier                # chaque page de marques/ porte la dernière version
    python3 _outils/mise_en_relief/poser.py --retirer <marques>       # retire le mode et rend les mots en gras

Le choix des mots est humain : il s'écrit dans marques/<code>.json, partie par partie. L'outil tient les limites :
- au plus trois mots par encadré « À retenir », et quatorze par synthèse ;
- un mot à savoir est un mot du lexique de la page (sinon, dire pourquoi dans "hors_lexique") ;
- au plus un lien logique par encadré ; tout autre gras de l'encadré disparaît.
Les titres des cases gardent leur gras : ce sont des titres. L'encadré ⚠️ « Le piège » est le troisième signe, sans marque dedans.
"""
import html, json, pathlib, re, sys
ICI = pathlib.Path(__file__).resolve().parent; RACINE = ICI.parents[1]
DEBUT = "<!-- mise-en-relief v1 : début — source unique : _outils/mise_en_relief/ (poser.py). Ne pas le modifier dans la page. -->"; FIN = "<!-- mise-en-relief v1 : fin -->"
LEGENDE = '  <p class="mr-legende">Pour lire&nbsp;: <span><b class="mr-mot">surligné</b>, un mot à savoir</span> · <span><span class="mr-lien">souligné</span>, le lien entre deux idées</span> · <span>⚠️ une erreur à éviter</span></p>\n'
plat = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\u00a0", " ")).strip()


def motif(mot):
    """Le mot, tel qu'il est écrit dans la page : espaces, retours à la ligne et espaces insécables confondus ; jamais dans une balise."""
    return r"(?<![\w-])" + r"(?:\s|&nbsp;)+".join(re.escape(html.escape(m, quote=False)) for m in mot.split()) + r"(?![\w-])(?![^<]*>)"


def nettoyer(t):
    t = re.sub(r"\n?" + re.escape(DEBUT) + r".*?" + re.escape(FIN) + r"\n?", "\n", t, flags=re.S).replace(LEGENDE, "").replace('<p class="mr-barre" aria-live="polite"></p>', "")
    t = re.sub(r'<b class="mr-mot (sy|hy)"[^>]*>(.*?)</b>', r'<span class="\1">\2</span>', t, flags=re.S); t = re.sub(r'<b class="mr-mot"[^>]*>(.*?)</b>', r"<b>\1</b>", t, flags=re.S)
    return re.sub(r'<span class="mr-lien">(.*?)</span>', r"\1", t, flags=re.S)


def poser(spec):
    f = RACINE / spec["page"]; t = nettoyer(f.read_text(encoding="utf-8")); fautes = []; total = 0
    lexique = {plat(re.sub(r"<span.*", "", x, flags=re.S)).lower() for x in re.findall(r"<dt>(.*?)</dt>", t, flags=re.S)}
    for partie, m in spec["parties"].items():
        x = re.search(r'(<h2 id="%s".*?<p class="retenir">)(.*?)(</p>)' % re.escape(partie), t, flags=re.S)
        if not x: fautes.append("%s : pas d'encadré « À retenir »" % partie); continue
        tete, c, queue = x.groups(); debut = re.match(r"\s*🧠 <b>À retenir</b>", c)
        if not debut: fautes.append("%s : l'encadré ne commence pas par « 🧠 À retenir »" % partie); continue
        c = c[:debut.end()] + re.sub(r"</?(?:b|strong)>", "", c[debut.end():]); total += len(m["mots"])
        if len(m["mots"]) > 3: fautes.append("%s : %d mots à savoir, trois au plus" % (partie, len(m["mots"])))
        if len(m.get("liens", [])) > 1: fautes.append("%s : un seul lien logique par encadré" % partie)
        for mot in m["mots"]:
            entree = m.get("lexique", {}).get(mot, mot)
            if entree.lower() not in lexique and mot not in m.get("hors_lexique", {}): fautes.append("%s : « %s » n'est pas au lexique de la page" % (partie, entree))
            y = re.search(motif(mot), c)
            if not y: fautes.append("%s : « %s » n'est pas dans l'encadré" % (partie, mot)); continue
            code = re.search(r'<span class="(sy|hy)">\s*$', c[:y.start()]); a, b = (y.start(), y.end()) if not code else (code.start(), c.index("</span>", y.end()) + 7)
            attr = ' data-mot="%s"' % html.escape(entree) if entree != mot else ""
            c = c[:a] + '<b class="mr-mot%s"%s>%s</b>' % (" " + code.group(1) if code else "", attr, y.group(0)) + c[b:]
        for lien in m.get("liens", []):
            y = re.search(motif(lien), c)
            if not y: fautes.append("%s : le lien « %s » n'est pas dans l'encadré" % (partie, lien)); continue
            c = c[:y.start()] + '<span class="mr-lien">%s</span>' % y.group(0) + c[y.end():]
        t = t[:x.start()] + tete + c + queue + t[x.end():]
    if total > 14: fautes.append("%d mots à savoir, quatorze au plus" % total)
    if fautes: raise SystemExit("✘ " + f.name + "\n  " + "\n  ".join(fautes))
    t, n = re.subn(r'(<div class="toolbar">.*?)(</div>)', r'\1<p class="mr-barre" aria-live="polite"></p>\2', t, count=1, flags=re.S); assert n == 1, "pas de barre d'outils"
    t, n = re.subn(r'(<section class="carte".*?)(</section>)', lambda k: k.group(1) + LEGENDE + k.group(2), t, count=1, flags=re.S); assert n == 1, "pas de carte"
    bloc = DEBUT + "\n<style>\n" + (ICI / "modele.css").read_text(encoding="utf-8") + "</style>\n<script>\n" + (ICI / "modele.js").read_text(encoding="utf-8") + "</script>\n" + FIN + "\n"
    i = t.rindex("</body>"); t = t[:i].rstrip("\n") + "\n" + bloc + t[i:]
    return f, t, total


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--retirer":
        for p in a[1:]:
            f = RACINE / json.loads((ICI / p).read_text(encoding="utf-8"))["page"]; f.write_text(nettoyer(f.read_text(encoding="utf-8")), encoding="utf-8"); print("✔ retiré :", f.name)
    elif a and a[0] == "--verifier":
        rouge = 0
        for p in sorted((ICI / "marques").glob("*.json")):
            f, t, n = poser(json.loads(p.read_text(encoding="utf-8"))); ok = f.read_text(encoding="utf-8") == t; rouge += not ok; print("✔" if ok else "✘", p.stem, ":", n, "mots à savoir" if ok else "la page n'est pas à jour")
        sys.exit(1 if rouge else 0)
    else:
        for p in a:
            f, t, n = poser(json.loads((ICI / p).read_text(encoding="utf-8"))); f.write_text(t, encoding="utf-8"); print("✔ %s : %d mots à savoir" % (f.name, n))
