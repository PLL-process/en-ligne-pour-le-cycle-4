# -*- coding: utf-8 -*-
"""construire.py — le catalogue des ressources du site et les données de la recherche de l'index.

NÉ LE 11/12/2026 — audit Copilot « Audit approfondi et backlog technique — Cycle 4 », EPIC-01 « Recherche pédagogique
globale ». Pascal : « tout devra être fait ». Constat vérifié dans le dépôt le jour même : l'index porte 1 404 liens et
aucun champ de recherche ; Pascal lui-même disait le 08/11/2026 avoir « toujours du mal à [les] retrouver ».

CE QUE FAIT CE MODULE
---------------------
`make_index.py` l'appelle à la fin de sa génération, avec la liste des ressources qu'il vient de poser dans l'index
(une entrée par lien de ressource pédagogique : dossier du repère, « rangée ailleurs », renvoi de mutualisation, accès
rapide, repère pour l'enseignant). Le catalogue est donc EXACTEMENT l'index : mêmes ressources, mêmes titres, mêmes
types ; rien n'est classé deux fois de deux façons.

Il lit ensuite chaque page HTML pour l'enrichir — jamais deviner, lire (règle n°37) :
  · `<title>`, `<meta name="description">`, les intertitres h2/h3/h4 (avec leur `id` quand ils en ont un) ;
  · les codes que la page dit travailler (nom de fichier, titre, description : « 5e_C2.1 · C2.2 », « C3.1-C3.4 ») ;
  · les mots du vocabulaire de son lot (`vocabulaire_<lot>.json`, skill lexique-sequence) ;
  · le texte visible, mot par mot, pour la recherche plein texte (et l'énoncé des questions des QCM).

Il écrit cinq fichiers ENGENDRÉS (jamais à la main ; `resoudre_conflits_communs.py` les régénère après une fusion) :
  catalogue_ressources.json                        le catalogue lisible (l'« index.json » du backlog), une ressource
                                                   par ligne : titre, niveau, thème, compétences, codes, type, url,
                                                   description, intertitres, mots-clés ;
  _ressources-communes/recherche/catalogue.js      le même, compact, pour la page (un <script src>, donc lisible en
                                                   file:// et hors ligne, sans fetch — règle d'or n°384) ;
  _ressources-communes/recherche/plein_texte.js    l'index inversé des mots du texte des pages (chargé à la première
                                                   frappe seulement : 500 Ko bruts, 160 Ko compressés) ;
  _ressources-communes/recherche/lexique.js        les définitions des lexiques de séquence, pour répondre « ce mot
                                                   veut dire… » en tête des résultats ;
  (les pages de la carte des compétences, du tableau de bord et du parcours ont leurs propres générateurs).

Le moteur et l'interface vivent à côté, écrits à la main : `_ressources-communes/recherche/recherche.js` et `.css`.

Tout est déterministe (ordre stable, pas de date) : deux générations sur le même dépôt donnent les mêmes octets, pour
que deux sessions parallèles ne se disputent pas un fichier engendré.

Banc : python3 _outils/catalogue/banc_catalogue.py      Mode d'emploi : _outils/catalogue/LISEZMOI.md
"""
import hashlib
import html
import json
import os
import re
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
DEPOT = os.path.dirname(os.path.dirname(ICI))
SORTIE_JSON = "catalogue_ressources.json"
DOSSIER_JS = "_ressources-communes/recherche"

# L'ordre des types dans les résultats, à score égal : ce que l'élève ouvre d'abord.
TYPES_ORDRE = ["Séquence", "Séquence mutualisée", "QCM", "Synthèse élève", "Entraînement", "Travaux pratiques",
               "Activité", "Évaluation", "Synthèse professeur", "Fiche pédagogique", "EPI", "Repère enseignant",
               "Jeu de données", "Classeur tableur", "Fichier Packet Tracer", "Fichier draw.io", "Ressource"]

# Un intertitre présent dans plus de pages que ce seuil est du gabarit (« 🎯 Avant de commencer », « Correction ») :
# il ne dit rien de la page, on ne le garde pas.
SEUIL_INTERTITRE_GABARIT = 12
# Un mot présent dans plus de cette part des pages ne distingue rien : il sort de l'index plein texte.
PART_MOT_TROP_COMMUN = 0.6

MOTS_VIDES = set("""
les des une est par pas que qui sur son ses aux ces mes tes ton tous tout toute toutes avec dans pour plus sans sont
cette elle elles ils nous vous leur leurs mais donc comme quel quelle quels quelles entre aussi encore etre avoir fait
faire peut peux doit dois chaque deux trois quand alors apres avant sous vers chez ceci cela celui celle ceux selon
puis tres bien meme autre autres votre notre lui moi toi eux ont avait sera seront etait etaient ete dont car ainsi
ici non oui une cet ceux the and you for est elle soit sinon cas fois tant peu trop deja
""".split())


# ───────────────────────────────────────────────────────────────── outils de texte
def sans_accents(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.replace("œ", "oe").replace("æ", "ae").replace("’", "'")


def texte_nu(fragment):
    t = html.unescape(re.sub(r"<[^>]+>", " ", fragment))
    return re.sub(r"\s+", " ", t.replace(" ", " ")).strip()


def sans_emoji_de_tete(t):
    return re.sub(r"^[^\w«(]+", "", t).strip()


TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
DESC_RE = re.compile(r'<meta\s+name="description"\s+content="([^"]*)"', re.I)
INTERTITRE_RE = re.compile(r"<h([234])([^>]*)>(.*?)</h\1>", re.S | re.I)
ID_RE = re.compile(r'\sid="([^"]+)"')
CODE_PLEIN_RE = re.compile(r"(?<![A-Za-z0-9])([345]e)_C(\d)\.(\d+)(?:\s*(?:[-–]|à)\s*C(\d)\.(\d+))?")
CODE_NU_RE = re.compile(r"(?<![\w.])C(\d)\.(\d+)(?:\s*(?:[-–]|à)\s*C(\d)\.(\d+))?")
BLOCS_MUETS = re.compile(r"<(script|style|svg|noscript|template)\b[\s\S]*?</\1>", re.I)
HORS_LIGNE_BLOC = re.compile(r"<!-- hors-ligne [^ ]+ : début.*?<!-- hors-ligne [^ ]+ : fin -->", re.S)
QUESTIONS_RE = re.compile(r"const QUESTIONS\s*=\s*\[([\s\S]*?)\n\];")
CHAMP_TEXTE_QCM = re.compile(r'\b(?:q|ret|n):"((?:[^"\\]|\\.)*)"')
MOT_RE = re.compile(r"[a-z0-9]+")


def niveau_du_chemin(chemin):
    for seg in chemin.split("/"):
        if re.fullmatch(r"[345]e", seg):
            return seg
    m = re.search(r"(?:^|[/_])([345]e)_C\d", chemin)
    return m.group(1) if m else ""


def theme_du_chemin(chemin):
    m = re.match(r"theme-(\d)-", chemin)
    return int(m.group(1)) if m else 0


def codes_lus(niveau, nom, titre, description, codes_valides):
    """Les codes qu'une page dit travailler — lus dans son nom, son titre, sa description ; jamais devinés."""
    trouves = []

    def ajouter(niv, c, a, c2=None, b=None):
        a, b = int(a), int(b) if b is not None else None
        fin = b if (b is not None and (c2 is None or c2 == c) and b >= a) else a
        for k in range(a, fin + 1):
            code = f"{niv}_C{c}.{k}"
            if code in codes_valides and code not in trouves:
                trouves.append(code)

    for source in (nom, titre, description):
        for niv, c, a, c2, b in CODE_PLEIN_RE.findall(source):
            if niveau and niv != niveau:
                continue   # « reprend 4e_C1.1 » dans une page de 3e : un rappel, pas ce que la page travaille
            ajouter(niv, c, a, c2 or None, b or None)
    if niveau:
        for source in (nom, titre):   # la description cite d'autres niveaux en clair ; le nom et le titre, non
            source = CODE_PLEIN_RE.sub(" ", source)   # « 5e_C1.1-C1.6 » est déjà lu : ses morceaux ne se relisent pas
            for c, a, c2, b in CODE_NU_RE.findall(source):
                ajouter(niveau, c, a, c2 or None, b or None)
    return trouves


def lire_page(chemin_abs):
    try:
        with open(chemin_abs, encoding="utf-8", errors="ignore") as f:
            return f.read()
    except OSError:
        return ""


def intertitres_de(src):
    out = []
    for _niv, attrs, corps in INTERTITRE_RE.findall(src):
        t = sans_emoji_de_tete(texte_nu(corps))
        if not (3 <= len(t) <= 140):
            continue
        m = ID_RE.search(attrs)
        out.append((t, m.group(1) if m else ""))
    vus, uniques = set(), []
    for t, i in out:
        if t in vus:
            continue
        vus.add(t)
        uniques.append((t, i))
    return uniques


def mots_du_texte(src):
    """Les mots distincts que l'élève lit dans la page (et les énoncés des QCM), normalisés."""
    corps = HORS_LIGNE_BLOC.sub(" ", src)
    questions = " ".join(" ".join(CHAMP_TEXTE_QCM.findall(m)) for m in QUESTIONS_RE.findall(corps))
    corps = BLOCS_MUETS.sub(" ", corps)
    corps = re.sub(r'<p class="licence-cc"[\s\S]*?</p>', " ", corps)
    texte = sans_accents(texte_nu(corps) + " " + questions.replace('\\"', '"'))
    mots = set()
    for w in MOT_RE.findall(texte):
        if w in MOTS_VIDES:
            continue
        if w.isdigit():
            continue
        a_chiffre = any(ch.isdigit() for ch in w)
        if len(w) >= 3 or (a_chiffre and len(w) >= 2):
            mots.add(w)
    return mots


def vocabulaire_du_dossier(dossier_abs, cache):
    """[(mot, formes, définition, séance, fichier lexique)] des vocabulaires du dossier du lot."""
    if dossier_abs in cache:
        return cache[dossier_abs]
    out = []
    try:
        noms = sorted(os.listdir(dossier_abs))
    except OSError:
        noms = []
    for nom in noms:
        if not (nom.startswith("vocabulaire_") and nom.endswith(".json")):
            continue
        lot = nom[len("vocabulaire_"):-len(".json")]
        lexique = f"lexique_{lot}.html" if os.path.isfile(os.path.join(dossier_abs, f"lexique_{lot}.html")) else ""
        try:
            with open(os.path.join(dossier_abs, nom), encoding="utf-8") as f:
                donnees = json.load(f)
        except (OSError, ValueError):
            continue
        if isinstance(donnees, dict):
            donnees = donnees.get("mots") or donnees.get("vocabulaire") or []
        for e in donnees:
            if isinstance(e, dict) and e.get("mot"):
                out.append((e["mot"], e.get("formes") or [e["mot"]], e.get("definition", ""), e.get("seance", ""), lexique))
    cache[dossier_abs] = out
    return out


# ───────────────────────────────────────────────────────────────── le catalogue
def fusionner(entrees):
    """Une ressource par adresse : un même fichier rangé sous un code et cité en renvoi d'un autre n'est qu'une
    ressource, qui travaille les deux codes."""
    par_chemin, ordre = {}, []
    for e in entrees:
        chemin = e["chemin"].split("#")[0]
        ancre = e.get("ancre") or (e["chemin"].split("#", 1)[1] if "#" in e["chemin"] else "")
        r = par_chemin.get(chemin)
        if r is None:
            r = {"chemin": chemin, "titre": e["titre"], "type": e["type"], "emoji": e.get("emoji", "📄"),
                 "niveau": e.get("niveau", ""), "codes_index": [], "ancres": {}, "origines": [],
                 "heritee": False, "acces_rapide": []}
            par_chemin[chemin] = r
            ordre.append(chemin)
        if e.get("origine") == "dossier" or (r["type"] == "Ressource" and e["type"] != "Ressource"):
            # le titre et le type que lui donne son propre dossier priment sur ceux d'un renvoi
            r["titre"], r["type"], r["emoji"] = e["titre"], e["type"], e.get("emoji", r["emoji"])
        if e.get("code") and e["code"] not in r["codes_index"]:
            r["codes_index"].append(e["code"])
            if ancre:
                r["ancres"][e["code"]] = ancre
        if not r["niveau"] and e.get("niveau"):
            r["niveau"] = e["niveau"]
        if e.get("origine") and e["origine"] not in r["origines"]:
            r["origines"].append(e["origine"])
        r["heritee"] = r["heritee"] or bool(e.get("heritee"))
        if e.get("groupe") and e["groupe"] not in r["acces_rapide"]:
            r["acces_rapide"].append(e["groupe"])
    return [par_chemin[c] for c in ordre]


def construire(entrees, comp_by_level, c_parent, theme_titles, statut_par_code=None, racine=DEPOT):
    """Le catalogue enrichi (liste de dicts) et l'index plein texte {mot: [indices]}, et le lexique."""
    codes_valides = {}
    for niv, comps in comp_by_level.items():
        for cnum, liste in comps.items():
            for code, texte, socle in liste:
                codes_valides[f"{niv}_{code}"] = texte
    ressources = fusionner(entrees)
    sources, cache_vocab = {}, {}
    frequence_intertitre = {}
    for r in ressources:
        src = lire_page(os.path.join(racine, r["chemin"])) if r["chemin"].lower().endswith(".html") else ""
        sources[r["chemin"]] = src
        for t, _i in intertitres_de(src):
            frequence_intertitre[t] = frequence_intertitre.get(t, 0) + 1

    mots_par_ressource = []
    for r in ressources:
        src = sources[r["chemin"]]
        nom = r["chemin"].rsplit("/", 1)[-1]
        if not r["niveau"]:
            r["niveau"] = niveau_du_chemin(r["chemin"])
        r["theme"] = theme_du_chemin(r["chemin"])
        m = TITLE_RE.search(src)
        r["titre_page"] = texte_nu(m.group(1)) if m else ""
        m = DESC_RE.search(src)
        r["description"] = html.unescape(m.group(1)).strip() if m else ""
        generique = r["titre"] == r["type"] or re.fullmatch(re.escape(r["type"]) + r" — (Lexique|Documents?|Fiche)", r["titre"])
        if generique and r["titre_page"]:
            # « Synthèse élève » tout court (le fichier s'appelle synthese_eleve.html) : dans une liste de résultats, il
            # ne dit pas laquelle. La page, elle, se nomme : « Synthèse élève — Chengdu, le collège qui mesure son air ».
            r["titre"] = re.split(r"\s+[|·]\s+Technologie", r["titre_page"])[0].strip()
        lus = codes_lus(r["niveau"], nom, r["titre_page"] or r["titre"], r["description"], codes_valides)
        codes = list(r["codes_index"]) + [c for c in lus if c not in r["codes_index"]]
        r["codes"] = codes
        if not r["theme"] and codes:
            cnum = codes[0].split("_")[1].split(".")[0]
            r["theme"] = c_parent[cnum][2]
        r["competences"] = sorted({c.split("_")[1].split(".")[0] for c in codes}, key=lambda x: int(x[1:]))
        r["intertitres"] = [(t, i) for t, i in intertitres_de(src) if frequence_intertitre.get(t, 0) <= SEUIL_INTERTITRE_GABARIT][:40]
        vocab = vocabulaire_du_dossier(os.path.dirname(os.path.join(racine, r["chemin"])), cache_vocab) \
            if r["type"] in ("Séquence", "Séquence mutualisée") else []
        r["mots_cles"] = sorted({v[0] for v in vocab}, key=sans_accents)
        mots_par_ressource.append(mots_du_texte(src) if src else set())

    # l'index plein texte : mot → ressources (sans les mots qui sont partout)
    inverse = {}
    for i, mots in enumerate(mots_par_ressource):
        for w in mots:
            inverse.setdefault(w, []).append(i)
    limite = PART_MOT_TROP_COMMUN * max(1, len(ressources))
    inverse = {w: ids for w, ids in inverse.items() if len(ids) <= limite}

    # le lexique : un mot, ses définitions (une par lot qui le définit)
    lexique = {}
    for dossier, vocab in sorted(cache_vocab.items()):
        rel = os.path.relpath(dossier, racine).replace(os.sep, "/")
        niveau = niveau_du_chemin(rel + "/")
        for mot, formes, definition, seance, fichier_lexique in vocab:
            cle = sans_accents(mot)
            lien = (rel + "/" + fichier_lexique + (f"#seance-{seance}" if seance else "")) if fichier_lexique else ""
            lexique.setdefault(cle, {"mot": mot, "formes": [], "definitions": []})
            e = lexique[cle]
            for f in formes:
                fn = sans_accents(f)
                if fn not in e["formes"]:
                    e["formes"].append(fn)
            if definition and all(d["texte"] != definition for d in e["definitions"]):
                e["definitions"].append({"texte": definition, "niveau": niveau, "lien": lien})
    return ressources, inverse, lexique, codes_valides


# ───────────────────────────────────────────────────────────────── écritures
def _ecrire(chemin_abs, texte):
    os.makedirs(os.path.dirname(chemin_abs), exist_ok=True)
    ancien = None
    if os.path.isfile(chemin_abs):
        with open(chemin_abs, encoding="utf-8") as f:
            ancien = f.read()
    if ancien != texte:
        with open(chemin_abs, "w", encoding="utf-8", newline="\n") as f:
            f.write(texte)


def _ligne(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def cle_catalogue(ressources):
    """Empreinte de la liste des adresses : l'index plein texte la porte aussi ; si les deux diffèrent (un fichier
    resté en cache), la page ignore le plein texte plutôt que de montrer des résultats décalés."""
    return hashlib.sha1("\n".join(r["chemin"] for r in ressources).encode("utf-8")).hexdigest()[:12]


def ecrire(entrees, comp_by_level, c_parent, theme_titles, statut_par_code=None, racine=DEPOT, sortie=None):
    """Écrit les quatre fichiers engendrés sous `sortie` (par défaut : la racine du dépôt, qui est aussi celle des pages
    lues). Le banc écrit ailleurs pour vérifier que deux générations donnent les mêmes octets."""
    ressources, inverse, lexique, codes_valides = construire(entrees, comp_by_level, c_parent, theme_titles,
                                                             statut_par_code, racine)
    sortie = sortie or racine
    cle = cle_catalogue(ressources)
    statut_par_code = statut_par_code or {}

    # 1. catalogue_ressources.json — lisible, une ressource par ligne
    lignes = []
    for i, r in enumerate(ressources):
        lignes.append(_ligne({
            "id": i, "url": r["chemin"], "titre": r["titre"], "type": r["type"], "niveau": r["niveau"],
            "theme": r["theme"], "competences": r["competences"], "codes": r["codes"],
            "ancres_par_code": r["ancres"], "description": r["description"],
            "intertitres": [t for t, _ in r["intertitres"]], "mots_cles": r["mots_cles"],
            "heritee": r["heritee"], "acces_rapide": r["acces_rapide"], "origine": r["origines"]}))
    entete = {
        "_lisez_moi": ("Catalogue des ressources pédagogiques du site — FICHIER ENGENDRÉ par _outils/make_index.py "
                       "(module _outils/catalogue/construire.py) : ne pas l'écrire à la main. Une ressource par ligne, "
                       "exactement celles de l'index. Audit Copilot du 11/12/2026, EPIC-01."),
        "schema": {"id": "rang dans ce fichier (le même dans _ressources-communes/recherche/*.js)",
                   "url": "adresse relative à la racine du site", "titre": "le titre que l'index affiche",
                   "type": "Séquence, QCM, Synthèse élève, Activité, Travaux pratiques, Évaluation…",
                   "niveau": "5e, 4e, 3e ou vide (transversal)", "theme": "1, 2, 3 ou 0",
                   "competences": "C1 à C9", "codes": "repères 5e_C4.1… que la page travaille (index + lus dans la page)",
                   "ancres_par_code": "séance à ouvrir pour un repère traité en mutualisation",
                   "description": "meta description de la page", "intertitres": "h2/h3/h4 propres à la page",
                   "mots_cles": "mots du lexique de la séquence", "heritee": "badge 🛠 de l'index (règle n°12)",
                   "acces_rapide": "groupes de l'accès rapide qui la citent", "origine": "d'où l'index la tient"},
        "nombre": len(ressources), "cle": cle}
    texte = ("{\n" + ",\n".join(f'"{k}":{_ligne(v)}' for k, v in entete.items())
             + ',\n"ressources":[\n' + ",\n".join(lignes) + "\n]}\n")
    _ecrire(os.path.join(sortie, SORTIE_JSON), texte)

    # 2. catalogue.js — compact, pour la page
    types = [t for t in TYPES_ORDRE if any(r["type"] == t for r in ressources)] + \
            sorted({r["type"] for r in ressources} - set(TYPES_ORDRE))
    comp = {c: v[0] for c, v in c_parent.items()}
    lignes_js = []
    for r in ressources:
        o = {"u": r["chemin"], "t": r["titre"], "y": types.index(r["type"]), "e": r["emoji"], "n": r["niveau"],
             "th": r["theme"], "c": r["codes"]}
        if r["ancres"]:
            o["a"] = r["ancres"]
        if r["description"]:
            o["d"] = r["description"]
        if r["intertitres"]:
            o["h"] = [[t, i] if i else t for t, i in r["intertitres"]]
        if r["mots_cles"]:
            o["m"] = r["mots_cles"]
        if r["heritee"]:
            o["old"] = 1
        lignes_js.append(_ligne(o))
    js = ("/* FICHIER ENGENDRÉ par _outils/make_index.py (_outils/catalogue/construire.py) — ne pas l'écrire à la main.\n"
          " * Le catalogue des ressources de l'index, pour la recherche (_ressources-communes/recherche/recherche.js).\n"
          " * Un <script src> et non un fetch : la page se lit aussi en file:// et hors ligne (règle d'or n°384). */\n"
          "window.CATALOGUE_CYCLE4={\"v\":1,\"cle\":" + _ligne(cle) + ",\n"
          "\"types\":" + _ligne(types) + ",\n"
          "\"themes\":" + _ligne({str(k): v for k, v in theme_titles.items()}) + ",\n"
          "\"comp\":" + _ligne(comp) + ",\n"
          "\"codes\":" + _ligne(codes_valides) + ",\n"
          "\"statuts\":" + _ligne({k: v for k, v in sorted(statut_par_code.items())}) + ",\n"
          "\"r\":[\n" + ",\n".join(lignes_js) + "\n]};\n")
    _ecrire(os.path.join(sortie, DOSSIER_JS, "catalogue.js"), js)

    # 3. plein_texte.js — un mot par ligne ; les rangs en écart hexadécimal (« 0,3,a » = 0, 3, 13)
    def encoder(ids):
        out, prec = [], 0
        for x in ids:
            out.append(format(x - prec, "x"))
            prec = x
        return ",".join(out)
    lignes_pt = [f'"{w}":"{encoder(ids)}"' for w, ids in sorted(inverse.items())]
    js = ("/* FICHIER ENGENDRÉ par _outils/make_index.py (_outils/catalogue/construire.py) — ne pas l'écrire à la main.\n"
          " * Recherche plein texte : chaque mot (minuscules, sans accents) → les rangs des ressources du catalogue qui le\n"
          " * contiennent, en écarts hexadécimaux. Chargé à la première frappe seulement. */\n"
          "window.PLEIN_TEXTE_CYCLE4={\"v\":1,\"cle\":" + _ligne(cle) + ",\"mots\":{\n" + ",\n".join(lignes_pt) + "\n}};\n")
    _ecrire(os.path.join(sortie, DOSSIER_JS, "plein_texte.js"), js)

    # 4. lexique.js — les définitions des lexiques de séquence
    lignes_lx = []
    for cle_mot, e in sorted(lexique.items()):
        if not e["definitions"]:
            continue   # un mot sans définition écrite n'a rien à montrer en tête des résultats
        lignes_lx.append(_ligne({"m": e["mot"], "f": e["formes"],
                                 "d": [[d["texte"], d["niveau"], d["lien"]] for d in e["definitions"]]}))
    js = ("/* FICHIER ENGENDRÉ par _outils/make_index.py (_outils/catalogue/construire.py) — ne pas l'écrire à la main.\n"
          " * Les mots des lexiques de séquence (vocabulaire_<lot>.json) et leurs définitions vulgarisées. */\n"
          "window.LEXIQUE_CYCLE4=[\n" + ",\n".join(lignes_lx) + "\n];\n")
    _ecrire(os.path.join(sortie, DOSSIER_JS, "lexique.js"), js)
    return ressources, inverse, lexique
