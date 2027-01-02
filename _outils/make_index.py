# -*- coding: utf-8 -*-
"""Génère index.html (navigation GitHub Pages) + README.md racine pour le repo réorganisé."""
import os, re, sys, unicodedata, html, json
sys.path.insert(0, os.path.dirname(__file__))
from data_competences import COMP_BY_LEVEL, C_PARENT, THEME_TITLES
from licence_cc import MENTION as MENTION_LICENCE, MENTION_MD as MENTION_LICENCE_MD  # règle d'or n°321

DST = os.path.join(os.path.dirname(__file__), "..")  # racine du dépôt
PAGES_BASE = "https://pll-process.github.io/en-ligne-pour-le-cycle-4"

THEME_SLUG = {
    1: "theme-1-objets-systemes-usages-interactions",
    2: "theme-2-structure-fonctionnement-comportement",
    3: "theme-3-creation-conception-realisation-innovations",
}
THEME_EMOJI = {1: "🔍", 2: "⚙️", 3: "🛠️"}
THEME_COLOR = {1: "#61dafb", 2: "#ffb454", 3: "#81fba1"}
NIVEAU_COLOR = {"5e": "#8fd18f", "4e": "#7db3f0", "3e": "#f0a878"}


# ----------------------------------------------------------------- nouveautés (badge NEW)
# Source : nouveautes.json à la racine. Le badge est posé côté client (JS embarqué) :
# il apparaît si la date de publication est atteinte et disparaît automatiquement
# après duree_jours (21 par défaut), sans regénération manuelle.
NOUVEAUTES_PATH = os.path.join(os.path.dirname(__file__), "..", "nouveautes.json")
try:
    with open(NOUVEAUTES_PATH, encoding="utf-8") as _f:
        _nv = json.load(_f)
    NOUVEAUTES = _nv.get("entrees", [])
    NV_DUREE_DEFAUT = _nv.get("config", {}).get("duree_jours_defaut", 21)
except FileNotFoundError:
    NOUVEAUTES, NV_DUREE_DEFAUT = [], 21

# ── Ressources héritées (règle d'or n°12) : badge 🛠 « modernisation prévue ».
# Source : _outils/heritees.json. Une entrée se retire quand le remplaçant est
# livré et l'ancienne version archivée dans _archive-anciennes-versions/.
HERITEES_PATH = os.path.join(os.path.dirname(__file__), "heritees.json")
try:
    with open(HERITEES_PATH, encoding="utf-8") as _f:
        HERITEES = set(json.load(_f).get("heritees", []))
except FileNotFoundError:
    HERITEES = set()

# ─────────────────────────────────────────────────────────────────────────────
# Les ressources « rangées ailleurs » (08/11/2026). Pascal : « je ne vois pas dans l'index certaines séquences qui
# sont allées ailleurs, dont je me sers cette année, car j'ai toujours du mal à les retrouver ». L'index ne parcourt
# que les dossiers des repères : une page restée dans l'archive ou dans un atelier partagé n'y paraît jamais. Le
# fichier _outils/index_complements.json la rattache à son repère (marque ↪) et à l'« Accès rapide » de tête, sans
# déplacer le fichier : son adresse est celle que les élèves ont déjà. Un chemin disparu arrête la génération.
# ─────────────────────────────────────────────────────────────────────────────
COMPLEMENTS_PATH = os.path.join(os.path.dirname(__file__), "index_complements.json")
try:
    with open(COMPLEMENTS_PATH, encoding="utf-8") as _f:
        COMPLEMENTS = json.load(_f)
except FileNotFoundError:
    COMPLEMENTS = {"ranges_ailleurs": [], "acces_rapide": []}
_RACINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# 21/11/2026 — une entrée peut viser une séance : « ancre » est l'id du panneau à ouvrir (la page ouvre la séance
# que son adresse nomme). Une ancre absente de la page arrête la génération, comme un chemin disparu : le lien
# tomberait sur le début de la séquence sans rien dire.
for _e in COMPLEMENTS.get("ranges_ailleurs", []) + COMPLEMENTS.get("acces_rapide", []):
    _chemin = os.path.join(_RACINE, _e["chemin"])
    if not os.path.isfile(_chemin):
        raise SystemExit("✘ index_complements.json : le fichier n'existe plus : " + _e["chemin"])
    if _e.get("ancre"):
        with open(_chemin, encoding="utf-8") as _f:
            if not re.search(r'\sid="' + re.escape(_e["ancre"]) + '"', _f.read()):
                raise SystemExit("✘ index_complements.json : l'ancre #" + _e["ancre"] + " n'existe pas dans " + _e["chemin"])
EMOJI_COMPLEMENT = {"Activité": "🔧", "Évaluation": "📝", "EPI": "🤝", "Séquence": "📘", "QCM": "🧠"}

# 11/12/2026 — audit Copilot, EPIC-01 « Recherche pédagogique globale » (Pascal : « tout devra être fait »). Chaque lien
# de ressource que l'index pose est aussi noté ici ; à la fin, `_outils/catalogue/construire.py` en fait le catalogue
# (`catalogue_ressources.json`) et les données du champ de recherche de l'index. Le catalogue est donc l'index, ni plus
# ni moins : une ressource ne se classe pas deux fois de deux façons.
CATALOGUE = []


def page_deplacee(chemin):
    """une page qui n'est plus qu'un renvoi (« Ressource déplacée ») n'est pas une ressource à proposer"""
    try:
        return "<title>Ressource déplacée" in open(chemin, encoding="utf-8", errors="ignore").read(4000)
    except OSError:
        return False



# ─────────────────────────────────────────────────────────────────────────────
# Règle d'or n°37 — l'interface montre des RESSOURCES PÉDAGOGIQUES, pas des fichiers.
# Règle d'or n°39 — un compteur compte ce que son étiquette annonce.
#
# Les fichiers de gouvernance (manifest, rapport de tests, matrice, SOURCES_MEDIAS,
# README, suites de tests) restent dans le dépôt et restent accessibles : ils passent
# simplement dans une seconde liste, repliée, et ne sont PLUS comptés comme ressources
# pédagogiques. Avant cette évolution, un lot complet affichait « 7 ressources » alors
# qu'il en propose trois à l'élève.
# ─────────────────────────────────────────────────────────────────────────────
TYPES_PEDAGOGIQUES = [
    (r"^sequence_mutualisee", "🔗", "Séquence mutualisée"),
    (r"^sequence(\b|[-_.])", "📘", "Séquence"),
    (r"^entrainement[-_]", "🏋", "Entraînement"),
    (r"^qcm[-_]", "🧠", "QCM"),
    (r"^synthese_eleve", "📌", "Synthèse élève"),
    (r"^synthese_professeur", "🎓", "Synthèse professeur"),
    (r"^(activite|activites)[-_]", "🔧", "Activité"),
    (r"^tp[-_]", "🔧", "Travaux pratiques"),
    (r"^evaluation[-_]", "📝", "Évaluation"),
    (r"^(fiche_pedagogique|FICHE_PEDAGOGIQUE)", "🧭", "Fiche pédagogique"),
    (r"\.pkt$", "🖧", "Fichier Packet Tracer"),
    (r"\.drawio$", "✏️", "Fichier draw.io"),
    (r"^(atelier|vittascience)[-_]", "🔧", "Activité"),
    (r"^(donnees|solutions|mesures|exo)[-_].*\.csv$", "📊", "Jeu de données"),
    (r"\.(xlsx|ods)$", "📊", "Classeur tableur"),
]

MOTIFS_MAINTENANCE = (
    r"^README\.md$", r"^SOURCES_MEDIAS\.md$", r"^matrice_couverture", r"^manifest",
    r"^MANIFESTE_LOT", r"^rapport_tests", r"^RAPPORT_TESTS", r"^JOURNAL_LOT",
    # Une suite de tests n'est pas une ressource pour la classe. Ce motif ne
    # connaissait que Python : les suites `.mjs` livrées depuis le 31/08/2026
    # étaient comptées et affichées comme ressources pédagogiques — un outil qui
    # reconnaît les fichiers par leur extension doit connaître toutes celles que
    # le dépôt emploie (règle d'or n°269).
    r"^tests_.*\.(py|mjs|js)$", r"^CRCN_regle7\.md$",
    # Documents de travail internes : utiles au dépôt, sans usage en classe.
    r"^(CADRAGE|PLAN_LOT|RAPPORT_CONTROLES|ANTICIPATION|AVIS_|MIGRATION_|ENTREE_NOUVEAUTES"
    r"|MATRICE_COUVERTURE|REGLE_OR|SOURCES_DONNEES)", r"^couverture_.*\.json$", r"\.json$",
)


def classer(nom):
    """(emoji, libellé pédagogique) ou None si le fichier relève de la maintenance."""
    # Les médias sont lus DANS la séquence, pas à côté : ils ne sont pas des
    # ressources autonomes. Ce contrôle passe en premier, sinon atelier_procedes.svg
    # serait annoncé comme une « Activité ».
    if nom.lower().endswith((".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".xml")):
        return None
    for motif in MOTIFS_MAINTENANCE:
        if re.search(motif, nom):
            return None
    for motif, emoji, libelle in TYPES_PEDAGOGIQUES:
        if re.search(motif, nom):
            return emoji, libelle
    return "📄", "Ressource"


# Règle d'or n°313 (25/10/2026) : un sigle garde ses capitales. Le libellé se tire du nom de fichier, écrit en
# minuscules : `atelier_diagramme_fast.html` donnait « Activité — Diagramme fast », vu par Pascal sur l'index.
# Un jeton qui est un sigle reprend ici son écriture.
SIGLES = {"fast": "FAST", "qcm": "QCM", "dnb": "DNB", "crcn": "CRCN", "pix": "Pix", "nfc": "NFC", "rfid": "RFID",
          "ip": "IP", "sysml": "SysML", "sadt": "SADT", "uml": "UML", "cao": "CAO", "dao": "DAO", "tbt": "TBT",
          "lcd": "LCD", "gps": "GPS", "usb": "USB", "ia": "IA", "3d": "3D", "ny": "NY", "xxl": "XXL",
          "zigbee": "Zigbee", "sos": "SOS", "2fa": "2FA", "mq": "MQ"}
# Même mécanisme pour les accents et les noms propres, perdus dans les noms de fichiers : « Jeu de données —
# Velos hangzhou simulees » devient « Vélos Hangzhou simulées ». Les mots ambigus sans accent (de, du, des,
# la, sur, alerte, compte, mesure, programme, serre) ne sont pas dans la table : ils restent tels quels.
MOTS = {"activites": "activités", "ameliore": "amélioré", "bete": "bête", "boite": "boîte", "boitier": "boîtier",
        "chaine": "chaîne", "college": "collège", "connecte": "connecté", "cybersecurite": "cybersécurité",
        "depanner": "dépanner", "donnees": "données", "depart": "départ", "eclairage": "éclairage", "economie": "économie",
        "energie": "énergie", "entrainement": "entraînement", "equiper": "équiper", "etabli": "établi",
        "etiquetee": "étiquetée", "generer": "générer", "hexadecimal": "hexadécimal", "kilometre": "kilomètre", "materiaux": "matériaux",
        "mat": "mât", "numerique": "numérique", "patere": "patère", "poussieres": "poussières", "preau": "préau",
        "publie": "publié", "raisonne": "raisonné", "releves": "relevés", "reparer": "réparer",
        "repartir": "répartir", "reseau": "réseau", "reseaux": "réseaux", "sante": "santé", "simulee": "simulée",
        "simulees": "simulées", "simules": "simulés", "societe": "société", "synthese": "synthèse",
        "systemes": "systèmes", "taches": "tâches", "vehicules": "véhicules", "velos": "vélos",
        # noms propres
        "chengdu": "Chengdu", "hangzhou": "Hangzhou", "shenzhen": "Shenzhen", "shanghai": "Shanghai",
        "pekin": "Pékin", "tsinghua": "Tsinghua", "ecall": "eCall", "onshape": "Onshape", "python": "Python",
        "mbot2": "mBot2"}
# deux jetons qui n'en font qu'un, ou qui se lisent ensemble
PAIRES = {("sainte", "luce"): ["Sainte-Luce"], ("book", "train"): ["Book", "Train"],
          ("packet", "tracer"): ["Packet", "Tracer"], ("le", "de"): ["le", "dé"]}


def ecrire_jeton(j):
    """Le jeton tel qu'il s'écrit : sigle, accent, nom propre ; la casse du nom de fichier est respectée."""
    bas = j.lower()
    if bas in SIGLES:
        return SIGLES[bas]
    if bas == "a" and j == "a":  # « bete_a_cornes » : la préposition ; « PANNE A » garde sa lettre
        return "à"
    if bas in MOTS:
        m = MOTS[bas]
        if j.isupper() and len(j) > 1:
            return m.upper()
        if j[0].isupper() and m[0].islower():
            return m[0].upper() + m[1:]
        return m
    return j


def recoller(jetons):
    out, i = [], 0
    while i < len(jetons):
        cle = tuple(t.lower() for t in jetons[i:i + 2])
        if len(cle) == 2 and cle in PAIRES:
            rempl = list(PAIRES[cle])
            if jetons[i][0].isupper() and rempl[0][0].islower():
                rempl[0] = rempl[0][0].upper() + rempl[0][1:]
            out += rempl
            i += 2
        else:
            out.append(jetons[i])
            i += 1
    return out


def titre_pedagogique(nom, libelle):
    """Un nom lisible, tiré du fichier — jamais le nom physique (règle n°37).

    On retire le préfixe de type puis, jeton par jeton, tout ce qui relève de la
    codification interne : « 5e », « C4.1 », « C4.8 », les numéros isolés. Sans ce
    filtre par jeton, `qcm_5e_C4.1-C4.8_lampadaire_intelligent.html` donnait
    « QCM — 8 lampadaire intelligent » : un 8 orphelin, reste d'un code coupé en deux.
    """
    base = re.sub(r"\.[a-zA-Z0-9]+$", "", nom)
    base = re.sub(r"^(sequence_mutualisee_avec|sequence|qcm|synthese_eleve|synthese_professeur"
                  r"|activite|activites|atelier|vittascience|tp|evaluation|fiche_pedagogique"
                  r"|FICHE_PEDAGOGIQUE|entrainement|donnees|solutions|mesures|exo)([-_.]|$)", "", base)
    jetons = [j for j in re.split(r"[-_\s.]+", base) if j]
    garde = []
    for j in jetons:
        if re.fullmatch(r"\d+e", j) or re.fullmatch(r"C\d+", j, re.I) or re.fullmatch(r"\d+", j):
            continue
        garde.append(ecrire_jeton(j))
    base = " ".join(recoller(garde)).strip()
    if not base:
        return libelle
    if re.match(r"[a-z][A-Z]", base):  # eCall, mBot2 : la minuscule de tête fait partie du nom
        return f"{libelle} — {base}"
    return f"{libelle} — {base[0].upper() + base[1:]}"


# ── Règle d'or n°37, appliquée aux TP : la ressource porte son propre nom ────
#
# Constat de Pascal, le 27/08/2026, en regardant l'index : « 4e_C7.2 » et
# « 4e_C7.6 » affichaient tous deux « Travaux pratiques — Socle assemblage ».
# Impossible de les distinguer, et impossible de voir qu'il existe une SÉRIE de
# quatre TP qui va de la 5e à la 3e. Le libellé venait du nom de fichier — or le
# nom de fichier ne connaît ni le rang du TP, ni le niveau.
#
# Un TP, lui, se nomme dans son <h1> : « TP n°2 — Le dé sur son socle ». On lit
# donc ce titre-là, et on lui adjoint le niveau tiré du chemin. Le lecteur voit
# alors la série entière, et sa chronologie.
TITRE_H1 = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S | re.I)
# 21/12/2026 (vu par Pascal sur le site : le pied de l'index affichait 12 000 caractères de script) : un commentaire du
# mode mission dit « sous son <h1>, l'élève ne lisait jamais… » ; dans une page dont le vrai titre porte un attribut ou
# vient plus bas, la recherche partait de ce « <h1> » de commentaire et courait jusqu'au premier « </h1> ». On ne cherche
# donc le titre que dans ce que la page MONTRE : sans scripts, sans styles, sans commentaires.
_HORS_TEXTE = re.compile(r"<script\b.*?</script\s*>|<style\b.*?</style\s*>|<!--.*?-->", re.S | re.I)


def h1_de(src):
    """Le premier <h1> du texte de la page (jamais celui d'un script, d'un style ou d'un commentaire), ou None."""
    return TITRE_H1.search(_HORS_TEXTE.sub("", src))
RANG_TP = re.compile(r"TP\s*n[°º]\s*(\d+)\s*[—-]\s*(.+)$")


def titre_depuis_h1(chemin_relatif, nom, racine):
    """Le titre que le fichier se donne, ou None. Jamais deviné : lu."""
    if not nom.lower().endswith(".html"):
        return None
    try:
        with open(os.path.join(racine, chemin_relatif, nom), encoding="utf-8") as f:
            src = f.read()   # toute la page : le bloc du mode mission (60 Ko, avant </head>) repoussait le titre au-delà des 20 000 premiers caractères (26/11/2026)
    except OSError:
        return None
    m = h1_de(src)
    if not m:
        return None
    brut = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
    # on retire l'emoji de tête et les espaces insécables
    brut = brut.replace("\u00a0", " ").strip()
    brut = re.sub(r"^[^\w]+", "", brut).strip()
    r = RANG_TP.match(brut)
    if not r:
        return None
    niveau = ""
    for seg in chemin_relatif.replace("\\", "/").split("/"):
        if re.fullmatch(r"[3-6]e", seg):
            niveau = seg
            break
    rang, titre = r.group(1), r.group(2).strip()
    return "TP n°%s%s — %s" % (rang, (" · " + niveau) if niveau else "", titre)


# ── Statuts d'audit (règle n°35 : l'information est là où on la lit) ──────────
STATUTS_PATH = os.path.join(os.path.dirname(__file__), "..", "audit_couverture.csv")
STATUT_PAR_CODE, STATUT_PUCE = {}, {
    "COMPLET ET VALIDABLE": ("✅", "#81fba1"),
    "COUVERT PAR UNE SÉQUENCE MUTUALISÉE": ("🔗", "#61dafb"),
    "PARTIEL": ("🟡", "#ffd66b"),
    "EXISTANT À AMÉLIORER": ("🔧", "#ffb454"),
    "À VÉRIFIER PAR L’ENSEIGNANT": ("🔍", "#c68ef2"),
    "À CORRIGER": ("⚠️", "#ff7b88"),
    "À CRÉER": ("⬜", "#7f9bd0"),
}
try:
    import csv as _csv
    with open(STATUTS_PATH, encoding="utf-8-sig") as _f:
        for _r in _csv.DictReader(_f, delimiter=";"):
            STATUT_PAR_CODE[_r["code"]] = _r["statut"]
except (FileNotFoundError, KeyError):
    pass


# ── Codes couverts par mutualisation : l'index dit OÙ (audit étape 1, A01, 08/11/2026) ──
#
# Constat de l'audit externe du 01/11/2026 : l'index affichait « Couvert par une
# séquence mutualisée » et, juste dessous, « Aucune ressource pédagogique publiée
# pour ce repère ». L'élève ou l'enseignant ne savait pas quelle séquence ouvrir.
# Le README du dossier le savait (il est engendré par `pointeurs_codes.py` ou écrit
# à la main) — mais il était replié dans « Fichiers de gouvernance ». On le LIT ici,
# on ne devine rien : la cible doit exister sur le disque, sinon rien n'est affiché.
LIEN_MD = re.compile(r"\[([^\]]+)\]\(([^)\s]+\.html(?:#[^)\s]*)?)\)")
TITRE_HTML = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)


def _texte_md(s):
    """Un paragraphe Markdown ramené au texte nu, pour une ligne de l'index."""
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*`]+", "", s)  # pas « _ » : les codes s'écrivent 5e_C1.5
    s = re.sub(r"\s+", " ", s).strip()
    return s


def pointeur_mutualise(rel, full_code, formulation=""):
    """(href, titre, où) pour un dossier sans ressource propre, ou None.

    `href` est relatif à la racine du dépôt (donc à `index.html`) ; le titre est
    celui que la page cible se donne (<title>), à défaut le texte du lien ; « où »
    est le paragraphe du README qui nomme l'activité ou la séance, à défaut le
    premier paragraphe de corps. Si ce paragraphe nomme une séance N et que la
    page porte `id="sN"`, l'ancre est ajoutée : la page ouvre cet onglet.
    """
    chemin_readme = os.path.join(DST, rel, "README.md")
    try:
        with open(chemin_readme, encoding="utf-8") as f:
            md = f.read()
    except OSError:
        return None
    cible = None
    for texte, href in LIEN_MD.findall(md):
        fichier = href.split("#")[0]
        absolu = os.path.normpath(os.path.join(DST, rel, fichier))
        if os.path.isfile(absolu):
            cible = (texte, href, absolu)
            break
    if not cible:
        return None
    texte_lien, href, absolu = cible
    try:
        with open(absolu, encoding="utf-8") as f:
            src = f.read(20000)
    except OSError:
        src = ""
    m = TITRE_HTML.search(src)
    titre = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else _texte_md(texte_lien)
    titre = re.sub(r"\s+", " ", titre)
    # Le paragraphe « où » : celui qui nomme l'activité ou la séance.
    corps = re.split(r"\n\s*\n", md)
    norm = lambda t: re.sub(r"[’']", "'", re.sub(r"\s+", " ", t)).strip().lower()
    debut_formulation = norm(_texte_md(formulation))[:40] if formulation else None
    paras, apres_lien = [], ""
    for p in corps:
        lignes = [l for l in p.strip().split("\n") if l.strip()]
        if not lignes:
            continue
        # La ligne « ➡ [lien](…) (séance 1 : …) » : ce qui suit le lien dit souvent où.
        if lignes[0].lstrip().startswith("➡") and href in p:
            queue = _texte_md(p.split(")", 1)[1] if ")" in p else "")
            queue = queue.strip(" —–-:(").rstrip(").")
            if len(queue) >= 25 and not apres_lien:
                apres_lien = queue
            continue
        # Pas les titres, citations, tableaux, lignes ➡, ni les notes en italique
        # (*Pourquoi…*, *Formulation…*, *Lot 09…*).
        if any(l.lstrip().startswith(("#", ">", "|", "---", "➡")) for l in lignes):
            continue
        if re.match(r"\*[^*\s]", lignes[0].lstrip()):  # *note en italique*, pas « * item »
            continue
        t = _texte_md(" ".join(lignes))
        if len(t) < 25:
            continue
        # Ni la formule creuse « ✅ couverte par une séquence mutualisée » (le lien
        # suffit), ni la formulation du référentiel déjà affichée au-dessus.
        if t.startswith("✅") or re.search(r"couverte? par une séquence mutualisée\.?$", t, re.I):
            continue
        if debut_formulation and norm(t).startswith(debut_formulation):
            # « Formulation. L'activité 2 (…) porte cette sous-compétence. » : on
            # garde ce qui suit la formulation, c'est là qu'est le « où ».
            # La formulation peut être paraphrasée : on coupe à sa première phrase.
            fin = re.search(r"[.)]\s+(?=[A-ZÀ-Ý«L'])", t[20:])
            t = t[20 + fin.end():].strip() if fin else ""
            if len(t) < 25:
                continue
        paras.append(t)
    if apres_lien:
        paras.append(apres_lien)
    ou = next((p for p in paras if re.search(r"\b(activit|act\. ?\d|séance|partie|TP\b)", p, re.I)),
              next((p for p in paras if not p.startswith("Ce dossier ne porte")), paras[0] if paras else ""))
    # Une phrase ou deux, jamais un pavé (lisible sur un téléphone).
    if len(ou) > 260:
        coupe = ou[:260]
        point = coupe.rfind(". ")
        ou = coupe[:point + 1].strip() if point > 80 else coupe.rstrip(" ,;:") + "…"
    ancre = ""
    ms = re.search(r"séance\s+(\d)\b", ou, re.I)
    if ms and "#" not in href and re.search(r'id="s%s"' % ms.group(1), src):
        ancre = "#s" + ms.group(1)
    rel_href = os.path.relpath(absolu, DST).replace("\\", "/") + (href[href.index("#"):] if "#" in href else ancre)
    return rel_href, titre, ou


def slugify(s, maxlen=45):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    parts, out, total = s.split("-"), [], 0
    for p in parts:
        if total + len(p) + 1 > maxlen and out:
            break
        out.append(p); total += len(p) + 1
    return "-".join(out)


def code_dir(cnum, niveau, code):
    text, _, theme = C_PARENT[cnum]
    # "/" explicite (jamais os.path.join) : ce chemin sert d'URL dans index.html,
    # et sous Windows os.path.join produirait des "\" qui cassent tous les liens
    # sur GitHub Pages. os.path.join(DST, rel) accepte les "/" sur tous les OS.
    return "/".join([THEME_SLUG[theme], f"{cnum}-{slugify(text)}", niveau, f"{niveau}_{code}"])


def lot_sibling_dirs(cnum, niveau, code):
    """Dossiers freres de lots : {niveau}_{code}_<slug> (un dossier = un lot,
    arbitrage Pascal 02/08/2026 - ex. 4e_C4.1_book-train a cote de 4e_C4.1)."""
    base = code_dir(cnum, niveau, code)
    parent_rel = base.rsplit("/", 1)[0]
    parent_full = os.path.join(DST, parent_rel)
    prefix = f"{niveau}_{code}_"
    out = []
    if os.path.isdir(parent_full):
        for d in sorted(os.listdir(parent_full)):
            if d.startswith(prefix) and os.path.isdir(os.path.join(parent_full, d)):
                out.append(parent_rel + "/" + d)
    return out


#: Les sous-dossiers d'un lot dont le contenu est une ressource pour la classe.
#: Le 31/08/2026, une marche depuis `index.html` de lien en lien a montré que
#: **56 des 76 synthèses du dépôt n'étaient atteignables par aucun chemin** :
#: elles vivent dans `Synthèses/`, ce générateur ne lisait que le dossier du
#: code, et 40 séquences sur 46 ne les lient pas davantage. Une synthèse est
#: pourtant le document que l'élève emporte — et un fichier livré qu'aucun
#: chemin n'atteint n'est pas livré (règle d'or n°272).
SOUS_DOSSIERS_PEDAGOGIQUES = ("Synthèses",)


#: Les dossiers `_reperes/` d'un thème : des documents de référence POUR
#: L'ENSEIGNANT, transversaux à tout le cycle, qui n'appartiennent à aucun code.
#: `carte_des_representations.html` a vécu là sans qu'aucun chemin ne l'atteigne
#: jusqu'au 31/08/2026 — pas parce qu'il était mal rangé, mais parce que rien ne
#: parcourait son dossier (règle d'or n°272).
def reperes(racine):
    """(chemin relatif, titre) de chaque page de repère, tous thèmes confondus."""
    out = []
    for theme in sorted(THEME_SLUG.values()):
        dossier = os.path.join(racine, theme, "_reperes")
        if not os.path.isdir(dossier):
            continue
        for fn in sorted(os.listdir(dossier)):
            if not fn.lower().endswith(".html"):
                continue
            rel = f"{theme}/_reperes/{fn}"
            titre = fn
            try:
                src = open(os.path.join(dossier, fn), encoding="utf-8").read()   # toute la page (le bloc du mode mission, 26/11/2026)
                m = h1_de(src)
                if m:
                    titre = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
                    titre = re.sub(r"^[^\w]+", "", titre.replace("\u00a0", " ")).strip()
            except OSError:
                pass
            out.append((rel, titre))
    return out


def content_files(rel_dir):
    """Fichiers de contenu réel (hors .gitkeep) du dossier code, puis de ses
    sous-dossiers pédagogiques — rendus avec leur chemin relatif au dossier."""
    full = os.path.join(DST, rel_dir)
    if not os.path.isdir(full):
        return []
    out = []
    for fn in sorted(os.listdir(full)):
        p = os.path.join(full, fn)
        if os.path.isfile(p) and fn != ".gitkeep":
            out.append(fn)
    for sous in SOUS_DOSSIERS_PEDAGOGIQUES:
        chemin = os.path.join(full, sous)
        if not os.path.isdir(chemin):
            continue
        for fn in sorted(os.listdir(chemin)):
            if os.path.isfile(os.path.join(chemin, fn)) and fn != ".gitkeep":
                out.append(sous + "/" + fn)
    return out


# ---------------------------------------------------------------- index.html
parts = []
# Accueil 2027 : uniquement les rôles déjà approuvés dans la palette commune.
def style_accueil_2027():
    dossier=os.path.join(os.path.dirname(__file__), "jetons")
    with open(os.path.join(dossier,"palette.json"),encoding="utf-8") as f:
        pal=json.load(f)
    p=pal["identite_thematique_2027"]; base=p["couleurs"]["t1"]
    v={"--home-bg":base["--f27-bg"],"--home-ink":base["--f27-ink"],"--home-new":pal["jetons"]["--energie"]["valeur"],"--home-ok":pal["jetons"]["--ok"]["valeur"],"--home-warn":pal["jetons"]["--warn"]["valeur"],"--home-err":pal["jetons"]["--err"]["valeur"],"--home-n5":p["niveaux"]["5e"],"--home-n4":p["niveaux"]["4e"],"--home-n3":p["niveaux"]["3e"]}
    v.update({"--home-panel":"color-mix(in srgb,var(--home-bg) 94%,var(--home-ink))","--home-panel2":"color-mix(in srgb,var(--home-bg) 97%,var(--home-ink))","--home-border":"color-mix(in srgb,var(--home-ink) 24%,transparent)"})
    # Teintes des ressources transversales : les mêmes jetons, jamais une quatrième identité.
    for n in (1,2,3):
        c=p["couleurs"]["t"+str(n)]
        for label,key in (("accent","--f27-signature"),("surface","--f27-surface"),("surface2","--f27-surface-2"),("border","--f27-border")):
            v[f"--home-t{n}-{label}"]=c[key]
    tok=":root{"+"".join(k+":"+x+";" for k,x in v.items())+"}\n"
    for n in (1,2,3):
        c=p["couleurs"]["t"+str(n)]; v={"--deck-signature":c["--f27-signature"],"--deck-grad-a":c["--f27-grad-a"],"--deck-grad-b":c["--f27-grad-b"],"--deck-surface":c["--f27-surface"],"--deck-surface2":c["--f27-surface-2"],"--deck-border":c["--f27-border"],"--deck-btn":c["--f27-btn-dark"],"--deck-haze":c["--f27-haze"]}
        tok+=f'#theme-{n},.rapide-groupe[data-deck-theme="{n}"]' + "{"+"".join(k+":"+x+";" for k,x in v.items())+"}\n"
    with open(os.path.join(dossier,"accueil_2027.css"),encoding="utf-8") as f:
        return '<style id="harmonie-accueil-2027">\n@media screen {\n'+tok+f.read()+'\n}\n</style>\n'

parts.append("""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Technologie Cycle 4 — Programme 2024 | Compétences, séquences, QCM, socle et CRCN</title>
<link rel="manifest" href="manifeste.webmanifest">
<meta name="theme-color" content="#0d2347">
<link rel="icon" href="_ressources-communes/hors-ligne/icone-192.png">
<meta name="description" content="Banque pédagogique de technologie pour le cycle 4 (programme 2024) : séquences, QCM, synthèses et évaluations pour la 5e, la 4e et la 3e, classées par thème, compétence de fin de cycle et repère de progressivité.">
<meta name="color-scheme" content="dark light">
<link rel="stylesheet" href="_ressources-communes/recherche/recherche.css">
<style>
/* 18/12/2026 (audit hebdomadaire) : le champ de recherche sous 16 px faisait zoomer iOS au toucher */
@media (pointer:coarse){input,textarea,select{font-size:16px!important}}
:root{--bg:#050f24;--panel:#0d2347;--panel2:#0a1b3d;--border:#274a8a;--title:#81aaff;--sub:#9bbefc;--head:#c68ef2;--text:#e4eaf5;--hl:#61dafb}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--text);font-family:'Poppins','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif;margin:0;padding:0 18px 60px;line-height:1.5}
h1{text-align:center;color:var(--title);font-size:1.9em;margin:30px 0 4px}
.sub{text-align:center;color:var(--sub);margin-bottom:8px}
.note{max-width:880px;margin:0 auto 26px;text-align:center;color:#7d9bd6;font-size:.85em}
.legend{display:flex;justify-content:center;gap:14px;flex-wrap:wrap;margin-bottom:26px;font-size:.82em}
.legend span{display:inline-flex;align-items:center;gap:6px}
.dot{width:10px;height:10px;border-radius:50%;display:inline-block}
.theme{max-width:1080px;margin:0 auto 30px;background:var(--panel);border:1px solid var(--border);border-radius:16px;overflow:hidden}
.theme>header{padding:16px 22px;font-weight:700;font-size:1.08em;border-bottom:1px solid var(--border)}
.comp{border-bottom:1px solid rgba(39,74,138,.5)}
.comp:last-child{border-bottom:none}
.comp>summary{cursor:pointer;padding:13px 22px;font-weight:600;color:var(--text);list-style:none;display:flex;gap:10px;align-items:baseline}
.comp>summary::-webkit-details-marker{display:none}
.comp>summary:hover{background:var(--panel2)}
.comp>summary .cnum{color:var(--head);font-weight:700;min-width:34px}
.comp>summary>span:nth-child(2){min-width:0;overflow-wrap:anywhere}
.comp>summary .count{margin-left:auto;font-size:.75em;color:var(--hl);white-space:nowrap}
.levels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;padding:6px 22px 20px}
@media(max-width:980px){.levels{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:680px){body{padding-left:8px;padding-right:8px}.levels{grid-template-columns:1fr;padding:6px 10px 16px}.comp>summary{padding:12px 10px;align-items:flex-start;flex-wrap:wrap}.comp>summary .count{width:100%;margin-left:44px}}
.lvl{background:var(--panel2);border:1px solid var(--border);border-radius:12px;padding:12px 14px;min-width:0;overflow:hidden}
.lvl h4{margin:0 0 8px;font-size:.9em}
.code-line{display:grid;grid-template-columns:minmax(64px,auto) minmax(0,1fr);gap:8px;align-items:start;padding:5px 0;border-bottom:1px dashed rgba(39,74,138,.55);font-size:.8em;min-width:0}
.code-line:last-child{border-bottom:none}
.code-line .cc{font-weight:700;white-space:nowrap;min-width:64px}
.code-line>span:last-child{min-width:0;overflow-wrap:anywhere;word-break:break-word}
.code-line a{color:var(--hl);text-decoration:none;overflow-wrap:anywhere;word-break:break-word}
.code-line a:hover{text-decoration:underline}
.code-line .empty{color:#7f9bd0}
.pill{font-size:.85em}
footer{max-width:1080px;margin:34px auto 0;text-align:center;color:#7f9bd0;font-size:.8em}
footer a{color:var(--hl)}

/* ── Règle d'or n°303 — un lien se lit ─────────────────────────────
   À l'écran ET sur le papier, cliqué ou non. Sans cette règle, l'accueil laissait
   ses 436 liens au bleu par défaut du navigateur, à 2,03:1 sur son fond marine.
   `:where(:visited)` remet la spécificité à zéro : la couleur des liens visités
   ne l'emporte jamais sur celle qu'une classe donne à un bouton. */
a,a:where(:visited){color:#9ecbff}
@media print{
  a,a:visited{color:#00309e!important}
  a.btn,a.button,a.bouton{color:#00309e!important;background:#fff!important;border:1px solid #00309e!important}
}
/* ── badge héritée 🛠 (règle d'or n°12 — _outils/heritees.json) ── */
.badge-herit{margin-left:4px;cursor:help;font-size:.8em;filter:grayscale(.2)}
/* ── badge NEW (règle obligatoire — nouveautes.json) ── */
.badge-new{display:inline-block;background:linear-gradient(90deg,#ff7b88,#ffb454);color:#111;font-weight:700;font-size:.68em;padding:2px 8px;border-radius:999px;margin-left:6px;letter-spacing:.5px;vertical-align:middle;animation:nvpulse 2.2s ease-in-out 2}
@keyframes nvpulse{0%,100%{opacity:1}50%{opacity:.62}}
@media (prefers-reduced-motion: reduce){.badge-new{animation:none}}
@media print{.badge-new{animation:none;background:#fff;border:1.5px solid #111;color:#111}}
.code-line.nv-cible{background:rgba(255,180,84,.1);border-radius:8px;outline:1px solid rgba(255,180,84,.45)}
.code-line{scroll-margin-top:14px}
/* ── Accès rapide et ressources rangées ailleurs (08/11/2026) ── */
.rapide{max-width:1080px;margin:0 auto 30px;background:var(--panel);border:1px solid var(--border);border-radius:16px;padding:16px 22px}
.rapide h2{margin:0 0 4px;color:var(--title);font-size:1.15em}
.rapide-note{margin:0 0 12px;color:var(--sub);font-size:.85em}
.rapide-grille{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;align-items:start}
@media(max-width:980px){.rapide-grille{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:760px){.rapide-grille{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:480px){.rapide{padding:14px 10px}.rapide-grille{grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}.rapide-groupe{padding:5px 8px}.rapide-pli{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 6px}.rapide-pli span{grid-row:1;grid-column:1;overflow-wrap:anywhere}.rapide-pli small{grid-row:2;grid-column:1;margin:0}.rapide-pli::after{grid-row:1/span 2;grid-column:2}}
@media(max-width:340px){.rapide-grille{grid-template-columns:1fr}}
.rapide-groupe{background:var(--panel2);border:1px solid var(--border);border-radius:12px;padding:6px 12px;min-width:0}
.rapide-groupe h3{margin:0 0 6px;font-size:.92em;color:var(--head)}
.rapide-groupe ul{margin:0;padding-left:18px;font-size:.88em}
.rapide-groupe li{margin:4px 0;overflow-wrap:anywhere}
.rapide .niv{color:var(--sub);font-size:.85em;white-space:nowrap}
/* 21/11/2026 — le code du repère est un lien vers sa ligne : une pastille de 24 px de haut, pour le doigt (WCAG 2.5.8). */
.rapide a.niv{display:inline-block;min-width:24px;min-height:24px;line-height:22px;padding:0 8px;margin-left:2px;border:1px solid var(--border);border-radius:999px;vertical-align:baseline}
/* 02/01/2027 — les groupes sont repliés par défaut sur tous les écrans. Un bouton accessible ouvre un groupe à la fois.
   Sans script et à l'impression, tous les liens restent disponibles. */
.rapide-pli{display:flex;align-items:center;gap:10px;width:100%;min-height:44px;margin:0;padding:2px 0;border:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}
.rapide-pli small{margin-left:auto;font-weight:400;font-size:.85em;color:var(--sub);white-space:nowrap}
.rapide-pli::after{content:"▸";flex:none;color:var(--sub)}
.rapide-pli[aria-expanded=true]::after{content:"▾"}
.rapide-pli:focus-visible{outline:2px solid var(--head);outline-offset:2px;border-radius:6px}
.rapide-groupe.pliable h3{margin:0}
.rapide-groupe.pliable.ouvert h3{margin:0 0 6px}
@media(max-width:480px){.rapide-pli{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 6px}.rapide-pli span{grid-row:1;grid-column:1;overflow-wrap:normal;word-break:normal}.rapide-pli small{grid-row:2;grid-column:1;margin:0}.rapide-pli::after{grid-row:1/span 2;grid-column:2}}
@media print{.rapide-groupe ul[hidden]{display:block!important}.rapide-pli::after{content:""}}
.ailleurs{color:var(--sub);cursor:help}
@media print{.rapide,.rapide-groupe{background:#fff!important;border-color:#999!important}.rapide h2,.rapide-groupe h3{color:#274a8a!important}.rapide-note,.rapide .niv{color:#4b74c6!important}}

/* ── Règle d'or n°41 — l'index tenu au même niveau que ce qu'il indexe ── */
a:focus-visible,summary:focus-visible,button:focus-visible{outline:3px solid var(--hl);outline-offset:2px;border-radius:4px}
.skip{position:absolute;left:-9999px}
.skip:focus{position:static;display:inline-block;margin:8px;padding:8px 14px;background:var(--panel);border:1px solid var(--hl);border-radius:8px;color:var(--hl)}
.code-line a{text-decoration:underline;text-underline-offset:2px}   /* jamais la couleur seule */
/* ── Règle d'or n°35 — un code n'apparaît jamais seul ── */
.rep{display:grid;grid-template-columns:1fr;gap:3px;padding:9px 0;border-bottom:1px dashed rgba(39,74,138,.55);font-size:.8em}
.rep:last-child{border-bottom:none}
.rep-tete{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}
.rep .cc{font-weight:700;white-space:nowrap;padding:1px 8px;border-radius:999px;background:rgba(39,74,138,.45)}
.rep .form{display:block;color:var(--text);overflow-wrap:anywhere;line-height:1.45}
.rep .meta{color:#7d9bd6;font-size:.92em}
.rep .statut{font-size:.92em;white-space:nowrap}
.rep ul{list-style:none;margin:4px 0 0;padding:0}
.rep li{margin:2px 0;overflow-wrap:anywhere}
.rep .maint{margin-top:3px}
.rep .renvoi .empty{display:block;margin-top:3px}
.rep .renvoi-ou{margin:3px 0 0;color:#9db4e6;font-size:.92em;line-height:1.4;overflow-wrap:anywhere}
.rep .maint summary{cursor:pointer;color:#7f9bd0;font-size:.92em}
.rep .maint a{color:#7d9bd6}
.socle-cle{max-width:1080px;margin:0 auto 22px;background:var(--panel);border:1px solid var(--border);border-radius:12px;padding:10px 18px;font-size:.82em;color:var(--sub)}
.socle-cle b{color:var(--text)}
@media print{
  body{background:#fff;color:#111;padding:0}
  .theme,.lvl,.socle-cle{background:#fff;border-color:#666}
  .comp[open] .levels{display:block}
  details{border:none}
  .rep .maint{display:none}
  h1,.rep .form,.rep .cc{color:#111}
  a{color:#111}
  /* — impression : fond blanc, couleurs CONSERVÉES (décision de Pascal, 02/09/2026)
     « Je ne peux pas imprimer sur un fond gris : le fond doit être blanc et il faut
     des couleurs. » Ces règles remplacent le rattrapage du matin, qui rendait la page
     lisible en la passant en #333 — lisible, et grise. Chaque couleur garde ici sa
     teinte et ne perd que de la clarté, jusqu'à 4,5 : 1 sur du blanc. */
/* — impression : fond blanc, couleurs conservées (décision du 02/09/2026) — */
  .cc,.dot{background:#fff!important;background-image:none!important;border-color:#999!important;box-shadow:none!important}
  .count{color:#047fa0!important}
  .socle-cle,.sub,.sub strong{color:#1a6af8!important}
  .cc{color:#274a8a!important}
  .comp span,.socle-cle b{color:#4b73bc!important}
  .meta,.note,.note b,.note code{color:#4b74c6!important}
  .legend span{color:#5475b5!important}
}
</style>
""")
parts.append(style_accueil_2027())
parts.append("""</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header>
<h1>🎓 Technologie — Cycle 4 (programme 2024)</h1>
<p class="sub">Séquences, QCM et ressources classés par <strong>Thème → Compétence de fin de cycle → Niveau → Repère</strong></p>
<p class="note"><b>Référence normative</b> : programme de technologie du cycle 4, <b>BO n°9 du 29 février 2024</b> —
il fixe les trois thèmes, les neuf compétences de fin de cycle, les connaissances, les capacités et les repères de progressivité 5e → 4e → 3e.<br>
<b>Codification opérationnelle</b> : les identifiants du type <code>5e_C4.1</code> servent à ranger les séquences ; <b>ils ne viennent pas du programme officiel.</b></p>
<div class="socle-cle"><b>Domaines du socle commun</b> — D1 : les langages pour penser et communiquer · D2 : les méthodes et outils pour apprendre ·
D3 : la formation de la personne et du citoyen · D4 : les systèmes naturels et les systèmes techniques ·
D5 : les représentations du monde et l'activité humaine.</div>
<div class="legend">
  <span><span class="dot" style="background:#8fd18f"></span>5e</span>
  <span><span class="dot" style="background:#7db3f0"></span>4e</span>
  <span><span class="dot" style="background:#f0a878"></span>3e</span>
  <span>✅ couvert</span><span>🔗 mutualisé</span><span>🟡 partiel</span>
  <span>🔧 à actualiser</span><span>🔍 à vérifier</span><span>⚠️ à corriger</span>
  <span style="color:#7f9bd0">⬜ à créer</span>
</div>
</header>
<main id="contenu">
""")

# 11/12/2026 — la recherche (audit Copilot, EPIC-01) : en tête de page, avant l'accès rapide. Le formulaire est écrit
# ici, en HTML ; le moteur (`_ressources-communes/recherche/recherche.js`) lit le catalogue engendré plus bas. Sans
# JavaScript, la section le dit et l'index reste complet dessous.
_opts_comp = "".join(f'<option value="{c}">{c} — {html.escape(C_PARENT[c][0])}</option>' for c in sorted(C_PARENT))
# Les pages que `_outils/catalogue/pages.py` engendre en fin de script (même génération) : liées ici, sous la recherche,
# pour qu'elles s'atteignent depuis l'index (n°272).
OUTILS_SITE = [("competences.html", "🗺️ La carte des compétences"),
               ("parcours-revision.html", "🎯 Mon parcours de révision"),
               ("tableau-de-bord-qualite.html", "📊 Le tableau de bord (enseignant)")]
parts.append(
    '<section class="rch" id="recherche" aria-labelledby="titre-recherche" data-racine="./">'
    '<h2 id="titre-recherche">🔎 Chercher une ressource</h2>'
    '<form class="rch-form" role="search" action="#recherche" onsubmit="return false">'
    '<label class="rch-label" for="rch-q">Un mot, une notion ou un code '
    '<span class="rch-ex">(par exemple : énergie, pieuvre, Packet Tracer, 4e_C6.2)</span></label>'
    '<div class="rch-champ"><input id="rch-q" name="q" type="search" autocomplete="off" spellcheck="false" '
    'enterkeyhint="search" aria-describedby="rch-aide" aria-controls="rch-res">'
    '<button type="button" class="rch-effacer" id="rch-effacer" hidden>Effacer</button></div>'
    '<p class="rch-aide" id="rch-aide">Les accents ne comptent pas. Les résultats changent à chaque lettre.</p>'
    '<div class="rch-filtres">'
    '<label>Niveau <select id="rch-niveau" name="niveau"><option value="">Tous</option>'
    '<option>5e</option><option>4e</option><option>3e</option></select></label>'
    '<label class="rch-f-comp">Compétence <select id="rch-comp" name="comp"><option value="">Toutes</option>' + _opts_comp + '</select></label>'
    '<label>Type <select id="rch-type" name="type"><option value="">Tous</option>'
    '<option value="sequence">📘 Séquences</option><option value="qcm">🧠 QCM (questionnaires à choix multiples)</option>'
    '<option value="synthese">📌 Synthèses</option><option value="activite">🔧 Activités et TP (travaux pratiques)</option>'
    '<option value="evaluation">📝 Évaluations</option><option value="entrainement">🏋 Entraînements</option>'
    '<option value="autre">📄 Autres</option></select></label>'
    '</div></form>'
    '<div class="rch-sugg" id="rch-sugg" aria-label="Mots proposés"></div>'
    '<p class="rch-statut" id="rch-statut" role="status" aria-live="polite"></p>'
    '<div class="rch-def" id="rch-def"></div>'
    '<ol class="rch-res" id="rch-res"></ol>'
    '<p class="rch-plus-zone"><button type="button" class="rch-plus" id="rch-plus" hidden>Voir plus de résultats</button></p>'
    '<noscript><p class="rch-aide">La recherche a besoin de JavaScript. Toutes les ressources restent listées '
    'ci-dessous, par thème et par compétence.</p></noscript>'
    # 11/12/2026 — les autres pages tirées du catalogue (audit Copilot, EPIC-02 à 04) : `_outils/catalogue/pages.py`.
    '<nav class="rch-outils" aria-label="Autres façons de trouver"><span>Autres façons de trouver :</span>'
    + "".join(f'<a href="{_h}">{_l}</a>' for _h, _l in OUTILS_SITE) +
    '</nav>'
    '</section>')

# L'accès rapide : ce que Pascal cherche le plus souvent cette année, en tête de page (08/11/2026).
if COMPLEMENTS.get("acces_rapide"):
    groupes = {}
    for e in COMPLEMENTS["acces_rapide"]:
        groupes.setdefault(e["groupe"], []).append(e)
    blocs_rapides = []
    # 21/11/2026 — « repere » (facultatif) remplace le niveau par le code du repère que la ressource travaille :
    # un lien vers sa ligne dans l'index, où se lit la formulation du programme. Tout autre texte (« CRCN 3.4 »)
    # reste un simple libellé.
    _formulations = {f"{niv}_{code}": texte for niv, comps in COMP_BY_LEVEL.items()
                     for liste in comps.values() for code, texte, _socle in liste}

    def _etiquette(e):
        rep = e.get("repere")
        if rep in _formulations:
            return (f'<a class="niv" href="#{html.escape(rep)}" title="{html.escape(_formulations[rep])}">'
                    f'{html.escape(rep)}</a>')
        return f'<span class="niv">{html.escape(rep or e["niveau"])}</span>'

    def _adresse(e):
        return e["chemin"] + ("#" + e["ancre"] if e.get("ancre") else "")

    for g, items in groupes.items():
        for e in items:
            _genre = classer(e["chemin"].rsplit("/", 1)[-1]) or ("📄", "Ressource")
            CATALOGUE.append({"chemin": e["chemin"], "ancre": e.get("ancre", ""), "titre": e["titre"],
                              "type": _genre[1], "emoji": _genre[0],
                              "niveau": e["niveau"] if e.get("niveau") in ("5e", "4e", "3e") else "",
                              "code": e["repere"] if e.get("repere") in _formulations else "",
                              "origine": "acces_rapide", "groupe": g})
        lis = "".join(f'<li><a href="{html.escape(_adresse(e))}">{html.escape(e["titre"])}</a> '
                      f'{_etiquette(e)}</li>' for e in items)
        blocs_rapides.append(f'<div class="rapide-groupe"><h3>{html.escape(g)}</h3><ul>{lis}</ul></div>')
    parts.append('<section class="rapide" id="acces-rapide" aria-labelledby="titre-rapide">'
                 '<h2 id="titre-rapide">⚡ Accès rapide</h2>'
                 '<p class="rapide-note">Les ressources qu\'on cherche le plus souvent cette année. '
                 'Celles marquées ↪ dans les listes ci-dessous sont rangées dans un autre dossier.</p>'
                 f'<div class="rapide-grille">{"".join(blocs_rapides)}</div></section>')

total_peda = 0
for theme_n in [1, 2, 3]:
    parts.append(f'<section class="theme" id="theme-{theme_n}"><header style="color:{THEME_COLOR[theme_n]}">{THEME_EMOJI[theme_n]} Thème {theme_n} — {html.escape(THEME_TITLES[theme_n])}<span class="nv-theme-slot" data-theme="{theme_n}"></span></header>')
    for cnum in [f"C{i}" for i in range(1, 10)]:
        text, socle_parent, t = C_PARENT[cnum]
        if t != theme_n:
            continue
        n_peda = 0
        lvl_html = []
        for niveau in ["5e", "4e", "3e"]:
            lignes = []
            for code, ctext, socle in COMP_BY_LEVEL[niveau][cnum]:
                rel = code_dir(cnum, niveau, code)
                paires = [(rel, fn) for fn in content_files(rel)]
                for rel2 in lot_sibling_dirs(cnum, niveau, code):
                    paires += [(rel2, fn) for fn in content_files(rel2)]
                full_code = f"{niveau}_{code}"

                peda, maint = [], []
                for r, fn in paires:
                    # `fn` peut porter un sous-dossier (« Synthèses/… ») : le lien
                    # a besoin du chemin, le classement et le titre du seul nom.
                    nom = fn.rsplit("/", 1)[-1]
                    genre = classer(nom)
                    lien = f'{html.escape(r)}/{html.escape(fn)}'
                    herit = ('<span class="badge-herit" title="Ressource héritée — modernisation prévue">🛠</span>'
                             if f"{r}/{fn}" in HERITEES else "")
                    if genre and nom.endswith(".html") and page_deplacee(os.path.join(DST, r, fn)):
                        genre = None
                    if genre:
                        emoji, libelle = genre
                        # Un TP porte son rang et son nom dans son <h1> : on les
                        # lit plutôt que de les deviner d'après le nom de fichier.
                        titre = (titre_depuis_h1(r, fn, DST) if libelle == "Travaux pratiques" else None) \
                                or titre_pedagogique(nom, libelle)
                        peda.append(f'<li>{emoji} <a href="{lien}">{html.escape(titre)}</a>{herit}</li>')
                        CATALOGUE.append({"chemin": f"{r}/{fn}", "titre": titre, "type": libelle, "emoji": emoji,
                                          "niveau": niveau, "code": full_code, "origine": "dossier",
                                          "heritee": bool(herit)})
                    else:
                        maint.append(f'<a href="{lien}">{html.escape(nom)}</a>')
                for e in COMPLEMENTS.get("ranges_ailleurs", []):
                    if e["code"] == full_code:
                        dossier = e["chemin"].rsplit("/", 1)[0]
                        # 04/12/2026 — comme dans l'accès rapide, « ancre » mène à la séance qui travaille le repère
                        adresse = e["chemin"] + ("#" + e["ancre"] if e.get("ancre") else "")
                        peda.append(f'<li>{EMOJI_COMPLEMENT.get(e["type"], "📄")} <a href="{html.escape(adresse)}">'
                                    f'{html.escape(e["titre"])}</a> <span class="ailleurs" title="Rangée ailleurs : '
                                    f'{html.escape(dossier)}">↪</span></li>')
                        CATALOGUE.append({"chemin": e["chemin"], "ancre": e.get("ancre", ""), "titre": e["titre"],
                                          "type": e["type"], "emoji": EMOJI_COMPLEMENT.get(e["type"], "📄"),
                                          "niveau": niveau, "code": full_code, "origine": "ailleurs"})
                n_peda += len(peda)

                statut = STATUT_PAR_CODE.get(full_code, "")
                puce, couleur = STATUT_PUCE.get(statut, ("", "#7f9bd0"))
                bloc_statut = (f'<span class="statut" style="color:{couleur}" title="{html.escape(statut)}">{puce} {html.escape(statut.capitalize())}</span>'
                               if statut else "")
                if peda:
                    corps = f'<ul>{"".join(peda)}</ul>'
                else:
                    # A01 (audit externe du 01/11/2026) : un code sans ressource propre
                    # mais « couvert par une séquence mutualisée » doit dire OÙ aller.
                    # La cible est lue dans le README pointeur du dossier, jamais devinée.
                    pm = pointeur_mutualise(rel, full_code, ctext)
                    if pm:
                        href_pm, titre_pm, ou_pm = pm
                        _g = classer(href_pm.split("#")[0].rsplit("/", 1)[-1]) or ("🔗", "Ressource")
                        CATALOGUE.append({"chemin": href_pm, "titre": titre_pm, "type": _g[1], "emoji": _g[0],
                                          "niveau": niveau, "code": full_code, "origine": "mutualisation"})
                        corps = ('<div class="renvoi"><span class="empty">Ressource dédiée absente — '
                                 'compétence traitée dans :</span><ul><li>🔗 '
                                 f'<a href="{html.escape(href_pm)}">{html.escape(titre_pm)}</a></li></ul>'
                                 + (f'<p class="renvoi-ou">{html.escape(ou_pm)}</p>' if ou_pm else "")
                                 + '</div>')
                    else:
                        corps = '<span class="empty">Aucune ressource pédagogique publiée pour ce repère.</span>'
                if maint:
                    corps += ('<details class="maint"><summary>🔧 Fichiers de gouvernance ('
                              + str(len(maint)) + ')</summary><p>' + " · ".join(maint) + '</p></details>')
                lignes.append(
                    f'<div class="rep" id="{full_code}">'
                    f'<div class="rep-tete"><span class="cc" style="color:{NIVEAU_COLOR[niveau]}">{full_code}</span>{bloc_statut}</div>'
                    f'<span class="form">{html.escape(ctext)}</span>'
                    f'<span class="meta">Socle : {html.escape(socle)}</span>'
                    f'{corps}</div>')
            lvl_html.append(f'<div class="lvl"><h4 style="color:{NIVEAU_COLOR[niveau]}">{niveau}</h4>{"".join(lignes)}</div>')
        total_peda += n_peda
        # Règle n°39 : l'étiquette dit exactement ce qui est compté.
        count_label = (f"{n_peda} ressource(s) pédagogique(s)" if n_peda else "à compléter")
        parts.append(
            f'<details class="comp" id="comp-{cnum}"><summary><span class="cnum">{cnum}</span>'
            f'<span>{html.escape(text)}<span class="nv-comp-slot" data-comp="{cnum}"></span></span>'
            f'<span class="count">{count_label}</span></summary>'
            f'<div class="levels">{"".join(lvl_html)}</div></details>'
        )
    parts.append("</section>")
parts.append("</main>")

LIGNE_REPERES = ""
_rep = reperes(DST)
for _r, _ti in _rep:
    CATALOGUE.append({"chemin": _r, "titre": _ti, "type": "Repère enseignant", "emoji": "🧭", "niveau": "",
                      "code": "", "origine": "repere"})
if _rep:
    LIGNE_REPERES = ("<p>🧭 Repères pour l'enseignant : "
                     + " · ".join(f'<a href="{html.escape(r)}">{html.escape(ti)}</a>'
                                  for r, ti in _rep) + "</p>")

parts.append(f"""<footer>
<p>📦 <a href="_ressources-communes/">Ressources communes</a> · 🗄️ <a href="_archive-anciennes-versions/">Archive des anciennes versions</a> · <a href="RAPPORT_MIGRATION.md">Rapport de migration</a></p>
{LIGNE_REPERES}
<p><b>Référence normative</b> : programme de technologie du cycle 4 — BO n°9 du 29 février 2024.<br><b>Codification opérationnelle</b> : adaptation pédagogique de ce site, appuyée sur les repères de progressivité du programme et sur les cahiers Nathan 5e/4e/3e (éd. 2024). Structure générée depuis le classeur <em>Référentiel_Technologie_Cycle4_2024.xlsx</em>.<br><span style="color:#7d9bd6">Page générée automatiquement depuis <code>_outils/data_competences.py</code> — aucun intitulé n'est ressaisi à la main.</span></p>
{MENTION_LICENCE}
</footer>
<script>
/* ── Badges NEW automatiques (source : nouveautes.json, embarqué à la génération) ── */
"use strict";
const NOUVEAUTES = {json.dumps(NOUVEAUTES, ensure_ascii=False)};
const NV_DUREE_DEFAUT = {NV_DUREE_DEFAUT};
(function(){{
  const jour = 24*3600*1000;
  const actives = NOUVEAUTES.filter(e => {{
    const pub = new Date(e.date_publication + "T00:00:00");
    if (isNaN(pub) || Date.now() < pub.getTime()) return false;
    const duree = (e.duree_jours || NV_DUREE_DEFAUT) * jour;
    return Date.now() <= pub.getTime() + duree;
  }});
  if (!actives.length) return;
  function badge() {{
    const b = document.createElement("span");
    b.className = "badge-new";
    b.innerHTML = 'NEW<span class="sr-only" style="position:absolute;left:-9999px">— Nouveau</span>';
    return b;
  }}
  const themesVus = new Set(), compsVus = new Set();
  actives.forEach(e => {{
    const ligne = document.getElementById(e.code);
    if (ligne) {{
      const cc = ligne.querySelector(".cc");
      if (cc && !cc.querySelector(".badge-new")) cc.appendChild(badge());
      /* mise en évidence des liens séquence/QCM nouveaux */
      ligne.querySelectorAll("a").forEach(a => {{
        const fichier = (a.getAttribute("href") || "").split("/").pop();
        const seq = (e.sequence || "").split("/").pop(), q = (e.qcm || "").split("/").pop();
        if ((fichier === seq || fichier === q) && !a.parentElement.querySelector(".badge-new-l-" + CSS.escape(fichier)))
          a.insertAdjacentElement("afterend", badge());
      }});
    }}
    if (e.competence && !compsVus.has(e.competence)) {{
      compsVus.add(e.competence);
      const slot = document.querySelector('.nv-comp-slot[data-comp="' + e.competence + '"]');
      if (slot) slot.appendChild(badge());
    }}
    if (e.theme && !themesVus.has(e.theme)) {{
      themesVus.add(e.theme);
      const slot = document.querySelector('.nv-theme-slot[data-theme="' + e.theme + '"]');
      if (slot) slot.appendChild(badge());
    }}
  }});
}})();
/* ── Ancres directes : #3e_C4.3 ouvre la compétence et défile jusqu'au code ── */
(function(){{
  function ouvrir() {{
    const h = decodeURIComponent(location.hash.replace("#", ""));
    if (!h) return;
    const cible = document.getElementById(h);
    if (!cible || !cible.classList.contains("code-line")) return;
    const det = cible.closest("details.comp");
    if (det) det.open = true;
    cible.classList.add("nv-cible");
    const reduit = matchMedia("(prefers-reduced-motion: reduce)").matches;
    setTimeout(() => cible.scrollIntoView({{behavior: reduit ? "auto" : "smooth", block: "center"}}), 60);
  }}
  window.addEventListener("hashchange", ouvrir);
  ouvrir();
}})();
/* ── Accès rapide : des étiquettes repliées sur tous les écrans (02/01/2027) ── */
(function(){{
  var groupes = [].slice.call(document.querySelectorAll("#acces-rapide .rapide-groupe"));
  function regler(g, ouvert){{
    g.classList.toggle("ouvert", ouvert);
    g.querySelector(".rapide-pli").setAttribute("aria-expanded", ouvert ? "true" : "false");
    g.querySelector("ul").hidden = !ouvert;
  }}
  groupes.forEach(function(g, i){{
    var h = g.querySelector("h3"), ul = g.querySelector("ul");
    if (!h || !ul || g.querySelector(".rapide-pli")) return;
    var titre = h.textContent; ul.id = "rapide-liste-" + i;
    var themes = [];
    Array.from(ul.querySelectorAll('a[href]')).forEach(function(a){{var href=a.getAttribute('href')||'';var m=href.match(/^theme-([123])-/);var theme=m?m[1]:(href.indexOf('_archive-anciennes-versions/C7_C9_')===0?'3':null);if(theme&&themes.indexOf(theme)===-1)themes.push(theme);}});
    if(themes.length===1)g.dataset.deckTheme=themes[0];
    g.dataset.deckThemes=(themes.length?themes.sort().join(""):"123");
    var b = document.createElement("button"); b.type = "button"; b.className = "rapide-pli"; b.setAttribute("aria-controls", ul.id);
    var t = document.createElement("span"); t.textContent = titre;
    var n = document.createElement("small"); n.textContent = ul.children.length + " lien" + (ul.children.length > 1 ? "s" : "");
    b.appendChild(t); b.appendChild(document.createTextNode(" ")); b.appendChild(n); h.textContent = ""; h.appendChild(b); g.classList.add("pliable");
    regler(g, false);
    b.addEventListener("click", function(){{
      var ouvrir = !g.classList.contains("ouvert");
      groupes.forEach(function(autre){{ regler(autre, autre === g && ouvrir); }});
    }});
  }});
  /* Mesure intrinsèque des titres : même gabarit et alignement par rangée,
     sans gonfler les petites étiquettes pour un titre long situé plus bas. */
  var grille=document.querySelector("#acces-rapide .rapide-grille"), dernier=-1, raf=0;
  function aligner(){{
    if(!grille)return;
    var cartes=Array.from(grille.querySelectorAll(".rapide-groupe.pliable"));
    cartes.forEach(function(g){{g.style.setProperty("--rapide-etiquette-h","0px");}});
    var rangees=new Map();
    cartes.forEach(function(g){{
      var y=Math.round(g.getBoundingClientRect().top), b=g.querySelector(".rapide-pli");
      if(!rangees.has(y))rangees.set(y,[]);
      rangees.get(y).push([g,Math.ceil(b.getBoundingClientRect().height)]);
    }});
    rangees.forEach(function(items){{
      var h=Math.max(...items.map(function(x){{return x[1];}}));
      items.forEach(function(x){{x[0].style.setProperty("--rapide-etiquette-h",h+"px");}});
    }});
    dernier=grille.clientWidth;
  }}
  function programmer(){{
    if(raf)cancelAnimationFrame(raf);
    raf=requestAnimationFrame(function(){{raf=0;aligner();}});
  }}
  if(grille){{
    programmer();
    window.addEventListener("resize",programmer,{{passive:true}});
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(programmer);
    if("ResizeObserver" in window){{
      new ResizeObserver(function(){{if(grille.clientWidth!==dernier)programmer();}}).observe(grille);
    }}
  }}
}})();
</script>
<script src="_ressources-communes/recherche/catalogue.js" defer></script>
<script src="_ressources-communes/recherche/recherche.js" defer></script>
</body>
</html>
""")

# Règle d'or n°384 : l'accueil inscrit le service worker du site et porte le bloc « réseau » (`_outils/hors_ligne/`)
import importlib.util as _iu  # noqa: E402  (chargé par son chemin : `poser` est aussi le nom du module du mode mission)
_spec = _iu.spec_from_file_location("hors_ligne_poser", os.path.join(os.path.dirname(os.path.abspath(__file__)), "hors_ligne", "poser.py"))
_hl = _iu.module_from_spec(_spec); _spec.loader.exec_module(_hl)
poser_hors_ligne = _hl.poser
with open(os.path.join(DST, "index.html"), "w", encoding="utf-8") as f:
    f.write(poser_hors_ligne("".join(parts), "./"))
print("index.html généré —", total_peda, "ressources pédagogiques référencées")

# 11/12/2026 — le catalogue et les données de la recherche (audit Copilot, EPIC-01), tirés des liens posés ci-dessus.
_spec_cat = _iu.spec_from_file_location("catalogue_construire", os.path.join(os.path.dirname(os.path.abspath(__file__)), "catalogue", "construire.py"))
_cat = _iu.module_from_spec(_spec_cat); _spec_cat.loader.exec_module(_cat)
_ressources_cat, _inverse_cat, _lexique_cat = _cat.ecrire(CATALOGUE, COMP_BY_LEVEL, C_PARENT, THEME_TITLES, STATUT_PAR_CODE, DST)
print("catalogue_ressources.json engendré —", len(_ressources_cat), "ressources,", len(_inverse_cat),
      "mots en plein texte,", len(_lexique_cat), "mots de lexique")

# 11/12/2026 — la carte des compétences (EPIC-02) et le tableau de bord qualité (EPIC-03), tirés du catalogue.
_spec_pages = _iu.spec_from_file_location("catalogue_pages", os.path.join(os.path.dirname(os.path.abspath(__file__)), "catalogue", "pages.py"))
_pages = _iu.module_from_spec(_spec_pages); _spec_pages.loader.exec_module(_pages)
_pages.ecrire_carte(_ressources_cat, COMP_BY_LEVEL, C_PARENT, THEME_TITLES, STATUT_PAR_CODE, DST, poser_hors_ligne, MENTION_LICENCE)
# Le parcours (EPIC-04) avant le tableau : le tableau compte toutes les pages du site, celle-ci comprise.
_pages.ecrire_parcours(COMP_BY_LEVEL, C_PARENT, DST, poser_hors_ligne, MENTION_LICENCE)   # page + banque (node)
# 18/12/2026 — l'export Moodle des QCM (pour Éléa) suit les QCM à chaque génération : resté figé une semaine, il aurait
# fait importer dans Éléa des QCM d'avant leurs corrections. Sans node, il reste tel quel (le dire).
import shutil as _sh, subprocess as _sp
if _sh.which("node"):
    _r = _sp.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "export_moodle_xml.mjs")],
                 capture_output=True, text=True, encoding="utf-8")
    print("export Moodle des QCM (_exports/moodle) :", (_r.stdout.strip().splitlines() or ["?"])[0] if _r.returncode == 0
          else "⚠ " + (_r.stderr or _r.stdout).strip()[:300])
else:
    print("⚠ node absent : export Moodle des QCM non régénéré (_exports/moodle)")
_m_tab = _pages.ecrire_tableau(_ressources_cat, COMP_BY_LEVEL, C_PARENT, THEME_TITLES, STATUT_PAR_CODE, DST, poser_hors_ligne, MENTION_LICENCE)
print("competences.html, parcours-revision.html et tableau-de-bord-qualite.html engendrés —", len(_m_tab["orphelines"]), "page(s) orpheline(s),",
      len(_m_tab["heritees"]), "héritée(s)")

# ---------------------------------------------------------------- README.md
readme = f"""# 🎓 En ligne pour le cycle 4 — Technologie (programme 2024)

Séquences, QCM et ressources de **technologie collège (cycle 4)**, classés selon le
**programme 2024** (BO n°9 du 29 février 2024) et les cahiers **Nathan 5e / 4e / 3e (éd. 2024)**.

👉 **Navigation en ligne : [{PAGES_BASE}]({PAGES_BASE}/)** (page d'accueil interactive)

{MENTION_LICENCE_MD}

## 🗂️ Organisation

```text
theme-1-objets-systemes-usages-interactions/        🔍 Thème 1
theme-2-structure-fonctionnement-comportement/      ⚙️ Thème 2
theme-3-creation-conception-realisation-innovations/ 🛠️ Thème 3
└── C4-decrire-et-caracteriser-lorganisation/        ← compétence (C1 à C9)
    └── 4e/                                          ← niveau (5e, 4e, 3e)
        └── 4e_C6.2/                                 ← code (sous-compétence Nathan)
            ├── Images/        ← illustrations de la séquence
            ├── Synthèses/     ← traces écrites « à retenir »
            └── *.html …       ← séances, QCM, fichiers élève
_ressources-communes/       📦 images et documents transversaux
_archive-anciennes-versions/ 🗄️ anciennes versions conservées (rien n'est perdu)
```

### Pourquoi des codes préfixés (`5e_C1.1`, `4e_C1.1`, `3e_C1.1`) ?

Nathan publie un cahier par niveau ; dans chacun, la numérotation `C1.1 → C9.3` repart de zéro.
Un même code désigne donc **trois sous-compétences différentes** selon le niveau. Le préfixe lève
l'ambiguïté et suit la logique du programme officiel : chaque compétence C1-C9 est décomposée
**pour chacune des trois classes** du cycle (114 sous-compétences au total : 38 par niveau).

## 📅 Calendrier du programme 2024

| Niveau | Programme 2024 applicable depuis |
|--------|----------------------------------|
| 5e     | rentrée 2024-2025 ✅ |
| 4e     | rentrée 2025-2026 ✅ |
| 3e     | **rentrée 2026-2027** (la prochaine !) |

## 🧭 Construire une nouvelle séquence

Le gabarit de référence (situation déclenchante → problématique → compétences du référentiel →
domaines du socle → séances → synthèse → évaluation LSU → différenciation) est illustré par la
séquence 🌱 **[Jardin connecté — 4e_C6.2](theme-2-structure-fonctionnement-comportement/C6-comprendre-et-modifier-un-programme-associe/4e/4e_C6.2/sequence-jardin-connecte-arrosage-automatique.html)** ·
inspirations : fiches [Édubase Technologie — programme 2024](https://edubase.eduscol.education.fr/recherche?discipline%5B0%5D=Technologie&keywords%5B0%5D=Techno%20-%20Programme%202024).

## 🔎 Référentiel source

La structure de ce dépôt est générée depuis l'onglet **« Référentiel C1-C9 »** du classeur
`Référentiel_Technologie_Cycle4_2024.xlsx` (9 compétences × 3 niveaux, domaines du socle,
CRCN, grille LSU). Voir aussi le [rapport de migration](RAPPORT_MIGRATION.md).
"""
with open(os.path.join(DST, "README.md"), "w", encoding="utf-8") as f:
    f.write(readme)
print("README.md racine généré")
