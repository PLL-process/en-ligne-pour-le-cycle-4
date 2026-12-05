#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Densité de lecture d'une page élève : combien de mots l'élève a sous les yeux, par écran et par séance, combien de
minutes de lecture cela demande, et quels écrans parlent sans rien montrer.
Clé de voûte n°378 « Moins à lire, plus à voir et à entendre » (en essai depuis le 05/12/2026) : règles n°377
(150 mots par écran) et n°380 (l'écran montre ce dont il parle) ; skills `densite-lecture` et `un-visuel-par-ecran`.

    python3 _outils/audit_densite_lecture.py                     # les séquences des trois thèmes, page par page
    python3 _outils/audit_densite_lecture.py --muet              # le résumé seul (audit hebdomadaire)
    python3 _outils/audit_densite_lecture.py <page.html> --blocs 8
    python3 _outils/audit_densite_lecture.py <dossier> --motif 'synthese*.html' --json
    python3 _outils/audit_densite_lecture.py <page.html> --strict   # code 1 au-delà des repères

CE QUE LE SCRIPT COMPTE (Python 3, bibliothèque standard seulement, aucun réseau)
  · Texte VISIBLE d'emblée : ce que l'élève a sous les yeux sans rien ouvrir.
  · Texte REPLIÉ : <details> fermés, [hidden], corrigés — compté à part, il ne pèse pas sur la première lecture.
  · Ni le code (pre, code, textarea de l'éditeur Python) ni les SVG ne comptent.
  · Découpage : page → séance (`.seance-panel` ou `role="tabpanel"`) → bloc (section, article, .card, .exercice) ; en mode mission,
    un bloc correspond à peu près à un écran.
  · Par unité : mots, phrases (un choix de QCM, une cellule, une ligne de liste ferment une phrase), mots par phrase,
    phrases de plus de 20 mots (plafond d'une consigne) et de plus de 25 (plafond d'une explication), comme dans le
    skill `texte-clair-et-aere` ; un indice de Flesch adapté au français (Kandel et Moles), repère seulement.
  · Repères : 150 mots visibles par bloc (n°377, en essai) ; 1 200 par séance, le repère du 08/11/2026 que mesure
    aussi `mesurer_charge.mjs` dans Chromium — cet outil-ci, statique et rapide, ajoute la mesure par écran.
  · Minutes de lecture pure (n°378) : mots visibles ÷ 128, la fluence moyenne à l'entrée en 6e (DEPP, note 2026-31).
    1 200 mots ≈ 9 min 23 s sur une séance de 55 min.
  · Visuels (n°380, en essai) : dans chaque bloc, les images, schémas, animations VISIBLES d'emblée — <img> (sauf
    alt="" ou 32 px et moins), <svg> d'au moins 64 unités de large ou role="img" (une icône de 24 ne compte pas),
    <canvas>, <video>, <iframe>, <object>, et le conteneur d'un visuel dessiné par script ou en HTML (classe
    `schema`, `chaine`, `vpp`, `relais-anime`, `simulateur`, `objet3d`… : CONTENEURS_VISUELS). Un visuel replié ou
    aria-hidden ne compte pas. Un bloc de 60 mots et plus
    sans visuel est relevé ; la mesure dit aussi combien n'en ont pas non plus dans le bloc d'avant de la même séance
    (un schéma posé plus haut peut servir à deux écrans : à juger à l'œil). L'épinglé du contexte (n°375) et le
    contexte que le mode mission recopie sont posés par script : ce relevé statique ne les voit pas.

CODES DE SORTIE : 0 mesure faite · 1 repère dépassé (avec --strict seulement) · 2 erreur d'usage ou de lecture.
Règle en essai : sans --strict, le script ne refuse rien (n°277 : un contrôle se trompe dans les deux sens).
"""
import argparse
import fnmatch
import html.parser
import json
import os
import re
import statistics
import sys

BALISES_MUETTES = {"script", "style", "template", "noscript", "svg", "code", "pre", "textarea", "head", "title"}
BALISES_VIDES = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# Jetons de classe EXACTS d'un contenu caché tant que l'élève ne le demande pas (« rappel-cdc » ou « rappel-spiralaire »
# sont des exercices visibles : seul le jeton exact compte). Les volets <details> fermés et [hidden] sont repérés à part.
JETONS_REPLIES = {"corrige", "corrigé", "correction", "corrections", "solution", "solutions", "reponse-cachee",
                  "prof-only", "enseignant", "aide-cachee", "indices"}
CLASSES_BLOC = re.compile(r"\b(card|exercice|activite|activité|mission-ecran|etape|étape)\b", re.I)
VOYELLES = re.compile(r"[aeiouyàâäéèêëîïôöûùüÿœæ]+", re.I)
SEUIL_SURVEILLER, SEUIL_LONGUE = 20, 25  # consigne, explication (texte-clair-et-aere)
REPERE_BLOC = 150      # n°377, en essai : un écran du mode mission
REPERE_SEANCE = 1200   # repère du 08/11/2026 (skill revision-sequence, mesurer_charge.mjs)
FLUENCE = 128          # mots lus par minute à l'entrée en 6e, moyenne nationale (DEPP, note d'information 2026-31)
REPERE_MINUTES = 10    # n°378 : une séance de 55 min ne demande pas plus de 10 min de lecture pure
SEUIL_VISUEL = 60      # n°380 : un bloc de 60 mots et plus qui ne montre rien est relevé
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMES = ("theme-1-objets-systemes-usages-interactions", "theme-2-structure-fonctionnement-comportement",
          "theme-3-creation-conception-realisation-innovations")
# Une fin d'élément de ce type termine une unité de lecture (choix de QCM, cellule, ligne de liste, légende…).
BALISES_COUPURE = {"p", "li", "label", "option", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6", "div", "section",
                   "article", "figcaption", "summary", "button", "dt", "dd", "br", "tr", "blockquote", "caption", "legend"}
COUPURE = " \u00b6 "


def syllabes(mot):
    m = mot.lower()
    if len(m) > 3 and m.endswith(("es", "ent")) and not m.endswith(("ées", "ies")):
        m = m[:-2] if m.endswith("es") else m[:-3]
    elif len(m) > 2 and m.endswith("e") and not m.endswith(("ée", "ie")):
        m = m[:-1]
    return max(1, len(VOYELLES.findall(m)))


def stats_texte(txt):
    txt = re.sub(r"\s+", " ", txt).strip()
    mots = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿœŒæÆ0-9][\wÀ-ÖØ-öø-ÿœŒæÆ'’-]*", txt)
    phrases = [p.strip(" ¶") for p in re.split(r"(?<=[.!?…:;])\s+|\s[•·¶]\s", txt) if len(p.split()) >= 3]
    txt = txt.replace("¶", " ")
    longueurs = [len(p.split()) for p in phrases] or [0]
    n_mots = len(mots)
    n_syl = sum(syllabes(m) for m in mots) or 1
    flesch = None
    if n_mots >= 30 and phrases:
        flesch = round(207 - 1.015 * (n_mots / len(phrases)) - 73.6 * (n_syl / n_mots), 1)
    return {
        "mots": n_mots,
        "phrases": len(phrases),
        "mots_par_phrase": round(statistics.mean(longueurs), 1),
        "phrases_a_surveiller": sum(1 for x in longueurs if SEUIL_SURVEILLER < x <= SEUIL_LONGUE),
        "phrases_longues": sum(1 for x in longueurs if x > SEUIL_LONGUE),
        "flesch_fr": flesch,
        "plus_longue": max(phrases, key=lambda p: len(p.split()))[:220] if phrases else "",
    }


def _nombre(v):
    m = re.match(r"\s*([0-9]+(?:\.[0-9]+)?)", v or "")
    return float(m.group(1)) if m else None


# Conteneurs d'un visuel dessiné par script ou en HTML (schéma à menus, chaîne en blocs, lecteur pas à pas, relais
# animé, simulateur, objet 3D) : jetons de classe EXACTS relevés sur les séquences le 05/12/2026.
CONTENEURS_VISUELS = {"schema", "schema-sous-les-yeux", "schema-vivant", "schema3", "menus-schema", "ep-scene", "scene",
                      "relais-anime", "flux-anime", "simulateur", "chaine", "chaines-completes", "vpp", "lpp",
                      "objet3d", "o3d"}


def est_visuel(tag, a):
    """Une image qui se regarde (n°380) : pas une icône, pas un ornement."""
    if CONTENEURS_VISUELS & set((a.get("class") or "").lower().split()):
        return True
    if tag in ("canvas", "video", "iframe", "object"):
        largeur = _nombre(a.get("width"))
        return largeur is None or largeur > 32
    if tag == "img":
        if a.get("alt") == "" or a.get("role") == "presentation":
            return False
        tailles = [x for x in (_nombre(a.get("width")), _nombre(a.get("height"))) if x is not None]
        return not tailles or min(tailles) > 32
    if tag == "svg":
        if (a.get("role") or "").lower() == "img":
            return True
        vb = (a.get("viewbox") or "").replace(",", " ").split()
        largeur = float(vb[2]) if len(vb) == 4 and _nombre(vb[2]) is not None else _nombre(a.get("width"))
        return largeur is not None and largeur >= 64
    return False


class Lecteur(html.parser.HTMLParser):
    """Parcourt la page en gardant une pile d'éléments ; chaque morceau de texte est rangé dans la séance et le
    bloc ouverts, et marqué visible ou replié."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile = []          # (balise, muet, replie, seance, bloc)
        self.n_seance = 0
        self.n_bloc = 0
        self.titres = {}        # clé de bloc -> premier titre rencontré
        self.textes = []        # (seance, bloc, replie, texte)
        self.visuels = {}       # (seance, bloc) -> nombre de visuels visibles d'emblée (n°380)
        self.ordre = []         # (seance, bloc) dans l'ordre de la page
        self._titre_en_cours = None

    def _couper(self):
        haut = self.pile[-1] if self.pile else ("racine", False, False, None, None)
        if not haut[1]:
            self.textes.append((haut[3] or "hors séance", haut[4] or "hors bloc", haut[2], COUPURE))

    def handle_starttag(self, tag, attrs):
        if tag == "body":  # </head> peut manquer : le corps ne doit pas hériter du « muet » de l'en-tête
            for i, e in enumerate(self.pile):
                if e[0] == "head":
                    del self.pile[i:]
                    break
        if tag in BALISES_COUPURE:
            self._couper()
        a = dict(attrs)
        cls = a.get("class", "") or ""
        parent = self.pile[-1] if self.pile else ("racine", False, False, None, None)
        muet = parent[1] or tag in BALISES_MUETTES or a.get("aria-hidden") == "true"
        replie = parent[2] or "hidden" in a or (tag == "details" and "open" not in a) or bool(JETONS_REPLIES & set(cls.lower().split())) \
            or "display:none" in (a.get("style", "") or "").replace(" ", "")
        seance, bloc = parent[3], parent[4]
        # Un panneau de séance : `.seance-panel` sur un div OU une section, ou `role="tabpanel"` (Book Train…) —
        # correction du 05/12/2026 : seuls les div étaient lus, 23 séquences comptaient une seule « séance ».
        est_seance = (re.search(r"\bseance-panel\b", cls) or a.get("role") == "tabpanel") and parent[3] is None
        if est_seance:
            self.n_seance += 1
            seance = "séance %d" % self.n_seance
            bloc = None
            replie = parent[2]  # un onglet non actif reste « visible » : l'élève l'ouvre pour travailler
        elif tag in ("section", "article") or (tag == "div" and CLASSES_BLOC.search(cls)):
            if bloc is None or tag in ("section", "article"):
                self.n_bloc += 1
                bloc = "bloc %d" % self.n_bloc
        if tag == "summary":  # le titre d'un volet replié se lit : il prend l'état d'avant le <details>
            for i in range(len(self.pile) - 1, -1, -1):
                if self.pile[i][0] == "details":
                    replie = self.pile[i - 1][2] if i else False
                    break
        if bloc and (seance, bloc) not in self.ordre:
            self.ordre.append((seance or "hors séance", bloc))
        if est_visuel(tag, a) and not parent[1] and not replie and a.get("aria-hidden") != "true":
            cle = (seance or "hors séance", bloc or "hors bloc")
            self.visuels[cle] = self.visuels.get(cle, 0) + 1
        if tag in ("h2", "h3", "h4") and bloc and bloc not in self.titres:
            self._titre_en_cours = bloc
            self.titres[bloc] = ""
        if tag not in BALISES_VIDES:
            self.pile.append((tag, muet, replie, seance, bloc))

    def handle_endtag(self, tag):
        if tag in BALISES_COUPURE:
            self._couper()
        if tag in ("h2", "h3", "h4"):
            self._titre_en_cours = None
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                break

    def handle_data(self, data):
        if not data.strip():
            return
        haut = self.pile[-1] if self.pile else ("racine", False, False, None, None)
        if haut[1]:
            return
        if self._titre_en_cours:
            self.titres[self._titre_en_cours] += data
        self.textes.append((haut[3] or "hors séance", haut[4] or "hors bloc", haut[2], data))


def mesurer(chemin):
    with open(chemin, encoding="utf-8", errors="replace") as f:
        source = f.read()
    lecteur = Lecteur()
    lecteur.feed(source)
    visible = " ".join(t for _, _, r, t in lecteur.textes if not r)
    replie = " ".join(t for _, _, r, t in lecteur.textes if r)
    blocs = {}
    for seance, bloc, r, t in lecteur.textes:
        if r or (t == COUPURE and (seance, bloc) not in blocs):
            continue
        blocs.setdefault((seance, bloc), []).append(t)
    seances = {}
    for (seance, _), morceaux in blocs.items():
        seances.setdefault(seance, []).extend(morceaux)
    res_blocs = []
    precedent = {}
    for i, cle in enumerate(lecteur.ordre):
        if i and lecteur.ordre[i - 1][0] == cle[0]:
            precedent[cle] = lecteur.ordre[i - 1]
    for (seance, bloc), morceaux in blocs.items():
        s = stats_texte(" ".join(morceaux))
        if s["mots"] < 15:
            continue
        voisin = precedent.get((seance, bloc))
        s.update({"seance": seance, "bloc": bloc, "titre": re.sub(r"\s+", " ", lecteur.titres.get(bloc, "")).strip()[:90],
                  "visuels": lecteur.visuels.get((seance, bloc), 0),
                  "visuel_avant": lecteur.visuels.get(voisin, 0) if voisin else 0})
        res_blocs.append(s)
    res_blocs.sort(key=lambda b: (-b["phrases_longues"], -b["mots"]))
    res_seances = {}
    for k, v in sorted(seances.items()):
        st = stats_texte(" ".join(v))
        st["minutes"] = round(st["mots"] / FLUENCE, 1)
        res_seances[k] = st
    vis = stats_texte(visible)
    vis["minutes"] = round(vis["mots"] / FLUENCE, 1)
    return {
        "fichier": chemin,
        "visible": vis,
        "replie": {"mots": stats_texte(replie)["mots"]},
        "seances": res_seances,
        "blocs": res_blocs,
    }


def lisible(r, n_blocs):
    v = r["visible"]
    lignes = [
        "📄 " + r["fichier"],
        "   Visible d'emblée : %d mots · %d phrases · %.1f mots/phrase · %d phrases > %d mots · Flesch-FR %s"
        % (v["mots"], v["phrases"], v["mots_par_phrase"], v["phrases_longues"], SEUIL_LONGUE, v["flesch_fr"]),
        "   Replié (corrigés, aides, rappels) : %d mots" % r["replie"]["mots"],
    ]
    for nom, s in r["seances"].items():
        if nom == "hors séance" and s["mots"] < 50:
            continue
        lignes.append("   · %s : %d mots (%.1f min de lecture pure à %d mots/min), %d phrases longues"
                      % (nom, s["mots"], s["minutes"], FLUENCE, s["phrases_longues"]))
    muets = [b for b in r["blocs"] if b["mots"] >= SEUIL_VISUEL and not b["visuels"]]
    if muets:
        lignes.append("   Blocs de %d mots et plus sans visuel (n°380, à juger) : %d sur %d — dont %d sans visuel non plus "
                      "dans le bloc d'avant" % (SEUIL_VISUEL, len(muets), sum(b["mots"] >= SEUIL_VISUEL for b in r["blocs"]),
                                                sum(1 for b in muets if not b["visuel_avant"])))
    if r["blocs"]:
        lignes.append("   Blocs les plus lourds :")
        for b in r["blocs"][:n_blocs]:
            lignes.append("     – %s / %s « %s » : %d mots, %d phrases > %d mots, %.1f mots/phrase, %s"
                          % (b["seance"], b["bloc"], b["titre"] or "sans titre", b["mots"], b["phrases_longues"],
                             SEUIL_LONGUE, b["mots_par_phrase"],
                             "%d visuel(s)" % b["visuels"] if b["visuels"] else "⚠ aucun visuel (n°380)"))
            if b["phrases_longues"]:
                lignes.append("       phrase la plus longue : « %s… »" % b["plus_longue"][:160])
    return "\n".join(lignes)


def resume(resultats):
    """Les chiffres que l'audit hebdomadaire reporte d'une semaine à l'autre."""
    def mediane(v):
        return statistics.median(v) if v else 0
    seances = [s["mots"] for r in resultats for k, s in r["seances"].items() if k != "hors séance"]
    blocs = [b["mots"] for r in resultats for b in r["blocs"]]
    phrases = sum(r["visible"]["phrases"] for r in resultats) or 1
    longues = sum(r["visible"]["phrases_longues"] for r in resultats)
    pc = lambda n, d: round(100 * n / d) if d else 0
    lignes = [
        "Densité de lecture (n°377 en essai : %d mots par écran) — %d pages" % (REPERE_BLOC, len(resultats)),
        "  mots visibles par séance : médiane %d · %d séances sur %d au-delà de %d (repère du 08/11/2026)"
        % (mediane(seances), sum(x > REPERE_SEANCE for x in seances), len(seances), REPERE_SEANCE),
        "  mots visibles par bloc : médiane %d · %d %% au-delà de %d · %d %% au-delà de 300"
        % (mediane(blocs), pc(sum(x > REPERE_BLOC for x in blocs), len(blocs)), REPERE_BLOC,
           pc(sum(x > 300 for x in blocs), len(blocs))),
        "  phrases visibles de plus de %d mots : %d sur %d (%.1f %%)" % (SEUIL_LONGUE, longues, phrases, 100 * longues / phrases),
    ]
    grands = [b for r in resultats for b in r["blocs"] if b["mots"] >= SEUIL_VISUEL]
    muets = [b for b in grands if not b["visuels"]]
    muets_seuls = [b for b in muets if not b["visuel_avant"]]
    minutes = [s["minutes"] for r in resultats for k, s in r["seances"].items() if k != "hors séance"]
    lignes += [
        "  lecture pure par séance à %d mots/min (DEPP) : médiane %.1f min · %d séances sur %d au-delà de %d min"
        % (FLUENCE, mediane(minutes), sum(x > REPERE_MINUTES for x in minutes), len(minutes), REPERE_MINUTES),
        "  blocs de %d mots et plus sans visuel visible (n°380, en essai) : %d %% (%d sur %d) ; sans visuel non plus "
        "dans le bloc d'avant : %d %% (%d)" % (SEUIL_VISUEL, pc(len(muets), len(grands)), len(muets), len(grands),
                                              pc(len(muets_seuls), len(grands)), len(muets_seuls)),
    ]
    lourdes = sorted(((s["mots"], os.path.basename(r["fichier"]), k) for r in resultats
                      for k, s in r["seances"].items() if k != "hors séance"), reverse=True)[:5]
    if lourdes:
        lignes.append("  séances les plus lourdes : " + " ; ".join("%s %s (%d)" % (f, k, m) for m, f, k in lourdes))
    # Dernière ligne : celle que reporte l'audit hebdomadaire (`rapport_audit.py` garde la dernière ligne d'un contrôle).
    lignes.append("Bilan n°378 (en essai) : séances > %d mots %d/%d · blocs > %d mots %d %% · blocs ≥ %d mots sans visuel %d %%"
                  % (REPERE_SEANCE, sum(x > REPERE_SEANCE for x in seances), len(seances), REPERE_BLOC,
                     pc(sum(x > REPERE_BLOC for x in blocs), len(blocs)), SEUIL_VISUEL, pc(len(muets), len(grands))))
    return "\n".join(lignes)


def main():
    ap = argparse.ArgumentParser(description="Charge de lecture d'une page élève (texte visible, séances, blocs).")
    ap.add_argument("cibles", nargs="*", help="fichiers .html ou dossiers (défaut : les séquences des trois thèmes)")
    ap.add_argument("--motif", default=None, help="motif des fichiers dans un dossier (défaut *.html, sequence*.html sans cible)")
    ap.add_argument("--json", action="store_true", help="sortie JSON")
    ap.add_argument("--muet", action="store_true", help="le résumé seul")
    ap.add_argument("--blocs", type=int, default=5, help="nombre de blocs lourds à afficher (défaut 5)")
    ap.add_argument("--strict", action="store_true", help="code 1 si un bloc ou une séance dépasse son repère, ou si une phrase dépasse 25 mots")
    ap.add_argument("--max-mots-bloc", type=int, default=REPERE_BLOC, help="repère de mots visibles par bloc (défaut 150)")
    ap.add_argument("--max-mots-seance", type=int, default=REPERE_SEANCE, help="repère de mots visibles par séance (défaut 1 200)")
    a = ap.parse_args()

    cibles = a.cibles or [os.path.join(RACINE, t) for t in THEMES]
    motif = a.motif or ("*.html" if a.cibles else "sequence*.html")
    fichiers = []
    for c in cibles:
        if os.path.isdir(c):
            for d, _, fs in os.walk(c):
                if ".git" in d or "_archive" in d:
                    continue
                fichiers += [os.path.join(d, f) for f in sorted(fs) if fnmatch.fnmatch(f, motif)]
        elif os.path.isfile(c):
            fichiers.append(c)
        else:
            print("Introuvable : " + c, file=sys.stderr)
            return 2
    if not fichiers:
        print("Aucune page à mesurer.", file=sys.stderr)
        return 2
    try:
        resultats = [mesurer(f) for f in fichiers]
    except (OSError, ValueError) as e:
        print("Lecture impossible : %s" % e, file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(resultats, ensure_ascii=False, indent=1))
    elif a.muet:
        print(resume(resultats))
    else:
        print("\n\n".join(lisible(r, a.blocs) for r in resultats))
        if len(resultats) > 1:
            print("\n" + resume(resultats))
    depasse = any(b["mots"] > a.max_mots_bloc or b["phrases_longues"] for r in resultats for b in r["blocs"]) or \
        any(s["mots"] > a.max_mots_seance for r in resultats for k, s in r["seances"].items() if k != "hors séance")
    return 1 if (a.strict and depasse) else 0


if __name__ == "__main__":
    sys.exit(main())
