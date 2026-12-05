# -*- coding: utf-8 -*-
"""Pose (ou met à jour) une animation « par scènes » dans sa page, à partir de sa fiche.

    python3 _outils/animation_scenes/poser.py <dossier de l'animation> [<dossier> …]
    python3 _outils/animation_scenes/poser.py --verifier [racine]

Un dossier d'animation (dans le `_generation/` de son lot) contient :
  · `animation.json` — la fiche : id du bloc (« …-pas-a-pas »), page (chemin depuis ce dossier), phrase d'accueil,
    cadre du dessin, étapes (titre `t`, phrase `p`, description lue par un lecteur d'écran `d`), prédiction, trajets,
    textes qui changent, tâche finale, source des nombres, voix (préfixe des fichiers `Audio/…`) ;
  · `dessin.svg` — l'intérieur du dessin (sans la balise <svg>) : chaque partie dit de quelle étape à quelle étape
    elle se montre (`data-de`, `data-a`), comme dans toutes les animations du lecteur pas à pas commun.

Ce que fait la pose :
  1. le moteur (`moteur.css`, `moteur.js`, ce dossier) entre une fois dans le <head>, entre deux marqueurs ;
  2. le bloc entre dans la page à la place du repère `<!-- animation-scenes « id » : ici -->`, ou de l'ancien bloc ;
  3. le lecteur pas à pas commun est posé ou mis à jour (`_outils/lecteur_pas_a_pas/poser.py`).

`--verifier` relit chaque page du dépôt qui porte un bloc et le compare à ce que sa fiche engendre.
Sortie 0 : tout est à jour ; 1 : une page refusée, nommée ; 2 : aucun bloc lu (règle n°299 : un contrôle qui
n'a rien vérifié est en panne). Ce qu'il ne juge pas : la justesse des phrases, des nombres et des dessins.
"""
import html
import importlib.util
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
DEPOT = ICI.parents[1]
VERSION = "v1"
POLICE = "Segoe UI, system-ui, -apple-system, Helvetica Neue, Arial, sans-serif"

M_DEBUT = "<!-- animation-scenes moteur %s : début — moteur commun des animations par scènes ; source unique : " \
          "_outils/animation_scenes/ (poser.py). Ne pas le modifier dans la page. -->" % VERSION
M_FIN = "<!-- animation-scenes moteur %s : fin -->" % VERSION
_MOTEUR_RE = re.compile(r"<!-- animation-scenes moteur [^ ]+ : début.*?<!-- animation-scenes moteur [^ ]+ : fin -->", re.S)

_spec = importlib.util.spec_from_file_location("poser_lpp", ICI.parent / "lecteur_pas_a_pas" / "poser.py")
lecteur = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lecteur)


def moteur():
    css = (ICI / "moteur.css").read_text(encoding="utf-8")
    js = (ICI / "moteur.js").read_text(encoding="utf-8")
    return M_DEBUT + "\n<style>\n" + css + "</style>\n<script>\n" + js + "</script>\n" + M_FIN


def bornes(ident):
    return ("<!-- animation-scenes « %s » : début" % ident, "<!-- animation-scenes « %s » : fin -->" % ident)


def lire(dossier):
    dossier = pathlib.Path(dossier).resolve()
    fiche = json.loads((dossier / "animation.json").read_text(encoding="utf-8"))
    dessin = (dossier / "dessin.svg").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[a-z0-9-]+-pas-a-pas", fiche["id"]):
        raise ValueError("id « %s » : attendu « …-pas-a-pas »" % fiche["id"])
    if re.search(r"<(b|br|p|i|span)\b", dessin):
        raise ValueError("balise HTML dans dessin.svg (règle n°315)")
    for n, s in enumerate(fiche["scenes"], 1):
        for cle in ("t", "p", "d"):
            if not s.get(cle, "").strip():
                raise ValueError("étape %d : « %s » manque" % (n, cle))
    return dossier, fiche, dessin


def bloc(dossier, fiche, dessin):
    """Le bloc de l'animation, tel qu'il s'écrit dans la page."""
    ident, n = fiche["id"], len(fiche["scenes"])
    source = dossier.relative_to(DEPOT).as_posix()
    debut, fin = bornes(ident)
    vue = " ".join(str(v) for v in fiche["vue"])
    moteur_js = {"scenes": fiche["scenes"]}
    for cle in ("trajets", "textes", "onglet", "voix"):
        if fiche.get(cle):
            moteur_js[cle] = fiche[cle]
    lignes = [debut + " — %s Fiche et dessin : %s/ ; moteur : _outils/animation_scenes/ ; lecteur : "
              "_outils/lecteur_pas_a_pas/. Ne pas modifier dans la page : modifier la fiche, puis relancer poser.py. -->"
              % (fiche.get("note", ""), source)]
    lignes.append('<div class="asc" id="%s" data-lpp-racine>' % ident)
    lignes.append('  <p class="asc-intro">%s</p>' % fiche["intro"])
    lignes.append('  <svg class="asc-dessin" data-lpp="dessin" viewBox="%s" role="img" aria-label="%s" data-loupe="non" '
                  'font-family="%s">' % (vue, html.escape(fiche["scenes"][0]["d"], quote=True), POLICE))
    lignes.append(dessin)
    lignes.append("  </svg>")
    lignes.append('  <p class="asc-titre" data-lpp="titre"></p>')
    lignes.append('  <div class="asc-texte" data-lpp="texte" aria-live="polite"></div>')
    pred = fiche.get("prediction")
    if pred:
        moteur_js["prediction"] = {"etape": pred["etape"],
                                   "choix": {k: {"juste": bool(c.get("juste")), "retour": c["retour"]} for k, c in pred["choix"].items()}}
        lignes.append('  <div class="asc-prediction" data-asc="prediction" hidden>')
        lignes.append("    <p>%s</p>" % pred.get("titre", "Ma prédiction&nbsp;:"))
        lignes.append('    <div class="asc-choix">')
        for k, c in pred["choix"].items():
            lignes.append('      <button type="button" class="asc-b sec" data-choix="%s">%s</button>' % (k, c["texte"]))
        lignes.append("    </div>")
        lignes.append("  </div>")
        lignes.append('  <p class="asc-retour" data-asc="retour" aria-live="polite" hidden></p>')
    if fiche.get("tache"):
        lignes.append('  <div class="asc-tache" data-asc="tache" hidden>%s</div>' % fiche["tache"])
    lignes.append('  <div class="asc-nav pas" data-lpp="controles">')
    lignes.append('    <button type="button" class="asc-b sec" data-lpp="prec">◀ Précédent</button>')
    lignes.append('    <span class="asc-compte" data-lpp="compte">Étape 1 / %d</span>' % n)
    lignes.append('    <button type="button" class="asc-b" data-lpp="suiv">Suivant ▶</button>')
    lignes.append("  </div>")
    lignes.append('  <div class="asc-nav" data-lpp="controles">')
    lignes.append('    <button type="button" class="asc-b" data-lpp="regarder">▶ Regarder</button>')
    lignes.append('    <button type="button" class="asc-b sec" data-lpp="ecouter" hidden>🔊 Écouter</button>')
    lignes.append('    <button type="button" class="asc-b sec" data-lpp="zero">↺ Recommencer</button>')
    lignes.append("  </div>")
    lignes.append('  <p class="asc-sansvoix" data-lpp="sansvoix" hidden>Pas de voix française installée sur cet appareil&nbsp;: '
                  "lis les phrases. «&nbsp;▶&nbsp;Regarder&nbsp;» les enchaîne au rythme de la lecture.</p>")
    if fiche.get("voix"):                             # la voix SIWIS est sous CC BY 4.0 : son crédit se lit sous l'animation
        lignes.append('  <p class="asc-credit">Voix de synthèse&nbsp;: SIWIS (CC BY 4.0)</p>')
    if fiche.get("source"):
        lignes.append('  <details class="asc-source"><summary>ℹ D\'où viennent les nombres&nbsp;?</summary><p>%s</p></details>' % fiche["source"])
    lignes.append('  <script type="application/json" data-asc="fiche">%s</script>'
                  % json.dumps(moteur_js, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    lignes.append("</div>")
    lignes.append('<script>AnimationScenes(document.getElementById("%s"));</script>' % ident)
    lignes.append(fin)
    return "\n".join(lignes)


def poser_moteur(page_html):
    b = moteur()
    trouves = _MOTEUR_RE.findall(page_html)
    if len(trouves) > 1:
        raise ValueError("%d moteurs dans la page" % len(trouves))
    if trouves:
        return _MOTEUR_RE.sub(lambda _m: b, page_html, count=1)
    if page_html.count("</head>") != 1:
        raise ValueError("pas de </head> unique où poser le moteur")
    return page_html.replace("</head>", b + "\n</head>", 1)


def poser(dossier):
    dossier, fiche, dessin = lire(dossier)
    page = (dossier / fiche["page"]).resolve()
    avant = page.read_text(encoding="utf-8")
    debut, fin = bornes(fiche["id"])
    repere = "<!-- animation-scenes « %s » : ici -->" % fiche["id"]
    nouveau = bloc(dossier, fiche, dessin)
    if debut in avant:
        i = avant.index(debut); j = avant.index(fin, i) + len(fin)
        apres = avant[:i] + nouveau + avant[j:]
    elif repere in avant:
        apres = avant.replace(repere, nouveau, 1)
    else:
        raise ValueError("ni bloc ni repère « %s » dans %s" % (repere, page.name))
    apres = lecteur.poser(poser_moteur(apres))
    if apres != avant:
        page.write_text(apres, encoding="utf-8")
    return page, apres != avant


_SOURCE_RE = re.compile(r"<!-- animation-scenes « ([a-z0-9-]+) » : début.*?Fiche et dessin : ([^ ]+)/ ;", re.S)


def verifier(racine):
    racine = pathlib.Path(racine).resolve()
    lues, refus = 0, []
    for page in sorted(racine.rglob("*.html")):
        if "_archive-anciennes-versions" in page.parts or ".git" in page.parts:
            continue
        texte = page.read_text(encoding="utf-8", errors="replace")
        blocs = _SOURCE_RE.findall(texte)
        if not blocs:
            continue
        if _MOTEUR_RE.findall(texte) != [moteur()]:
            refus.append((page, "moteur absent, en double ou différent de la source (relancer poser.py)"))
        for ident, source in blocs:
            lues += 1
            try:
                dossier, fiche, dessin = lire(DEPOT / source)
                attendu = bloc(dossier, fiche, dessin)
            except (OSError, ValueError, KeyError) as e:
                refus.append((page, "#%s — fiche illisible : %s" % (ident, e))); continue
            debut, fin = bornes(ident)
            i = texte.index(debut); j = texte.index(fin, i) + len(fin)
            if texte[i:j] != attendu:
                refus.append((page, "#%s — bloc différent de sa fiche (relancer poser.py %s)" % (ident, source)))
            if (dossier / fiche["page"]).resolve() != page.resolve():
                refus.append((page, "#%s — la fiche nomme une autre page" % ident))
    if not lues:
        print("⛔ aucune animation par scènes lue sous %s : rien n'a été vérifié" % racine)
        return 2
    print("%d animation(s) par scènes lue(s)" % lues)
    for page, quoi in refus:
        print("  ✘ %s — %s" % (page.relative_to(DEPOT) if DEPOT in page.parents else page, quoi))
    print("\nPÉRIMÈTRE : pages .html hors archives. Vérifié : chaque bloc est celui que sa fiche engendre, le moteur "
          "est posé une fois, à jour. NON vu : la justesse des phrases, des nombres et des dessins ; le jeu de "
          "l'animation (banc du lecteur pas à pas).")
    if refus:
        return 1
    print("✅ chaque animation par scènes est à jour de sa fiche et du moteur")
    return 0


def main(args):
    if not args:
        print(__doc__); return 2
    if args[0] == "--verifier":
        return verifier(args[1] if len(args) > 1 else DEPOT)
    code = 0
    for d in args:
        try:
            page, change = poser(d)
        except (OSError, ValueError, KeyError) as e:
            print("  ✘ %s — %s" % (d, e)); code = 1; continue
        print("  %s %s — %s" % ("✔" if change else "·", page.relative_to(DEPOT), "animation posée ou mise à jour" if change else "déjà à jour"))
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
