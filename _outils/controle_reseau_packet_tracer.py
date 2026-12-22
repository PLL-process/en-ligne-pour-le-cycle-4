# -*- coding: utf-8 -*-
"""controle_reseau_packet_tracer.py — clé de voûte n°389 : un réseau se montre tel que Packet Tracer le dessine.

LE CONSTAT
----------
Pascal, le 10/12/2026, sur la séquence du lampadaire (5e_C4.1) : « les schémas qui devraient être réalisés avec Packet
Tracer ». Le 11/12 : « fais la capture Packet Tracer ou autres toi-même sur mon PC », puis « Et partout ailleurs où on
est dans le même cas. Faire skills et clefs de voûte pour imposer ce choix pour les séances ».

Mesuré le 11/12/2026 sur main (ace7c64c) : 46 références à des dessins de réseau dans 15 pages, toutes du thème 2
(C4) ; 44 dans 13 pages après le pilote 5e_C4.1. Une partie imite des écrans de Packet Tracer (fichiers `pt_*.svg`, « reconstitutions SVG d'après nos sessions
réelles ») : la règle n°1 interdisait alors toute capture d'un logiciel propriétaire. L'élève qui ouvre le logiciel
trouve d'autres couleurs, d'autres icônes, d'autres menus que ceux de la page.

CE QUE LE CONTRÔLE COMPTE
-------------------------
R1  un dessin de réseau : chaque référence, dans une page (balise, <object>, chaîne d'un script de QCM), à un fichier
    `.svg` dont le nom dit un réseau — `pt_*` (un écran de Packet Tracer reconstitué), ou un nom qui contient
    `reseau`, `topologie`, `routeur`, `switch`, `wifi`. Un dessin justifié (un concept qui n'est pas un réseau à
    construire, une table, la conception de l'élève au cahier, n°22) est écrit dans GARDES avec sa raison.
R2  une capture mal déclarée : une image `class="capture-pt"` (ou nommée `*_packet_tracer.png`) qui manque, pèse plus
    de 300 Ko, dont le texte `alt` fait moins de 40 caractères, qu'aucune ligne « Capture d'écran réelle » d'un
    SOURCES_MEDIAS.md du dossier (ou d'un parent) ne déclare avec « Cisco », ou dont la page ne porte pas le crédit
    « © Cisco ».
R3  le fichier suit l'image : une page de séquence (ni QCM, ni synthèse) qui montre une capture propose le fichier
    `.pkt` du réseau (lien `href="….pkt"`), et ce fichier existe.
R4  la situation se voit (Pascal, 11/12/2026, 10 h 15 : « un arrière-plan ultra premium […] afin de matérialiser,
    représenter la situation ») : la ligne « Capture d'écran réelle » qui déclare la capture dit son arrière-plan
    (le mot « arrière-plan »), posé dans Packet Tracer derrière les appareils. Une capture de fenêtre de réglage (un
    geste du logiciel, point 2 : menu de prises, IP Configuration, terminal) ne montre pas le réseau : sa ligne dit
    « sans arrière-plan » et pourquoi (décision du 11/12/2026, vague 5e_C4.7).

LE REGISTRE EN_ATTENTE
----------------------
Chaque page qui porte encore des dessins de réseau y figure avec leur nombre exact. Une page dessinée hors registre est
refusée (un nouveau dessin) ; une page dont le compte a bougé est refusée aussi (registre périmé) : le lot qui remplace
ses dessins met sa ligne à jour dans le même commit. Le travail est fini quand EN_ATTENTE = {}.
Suivi : docs/chantiers/AUDIT_RESEAUX_PACKET_TRACER.md ; skill `reseau-packet-tracer`.

Usage : python3 _outils/controle_reseau_packet_tracer.py [--muet] [--json]
Sortie : 0 rien à refuser (dessins en attente compris) · 1 refus · 2 rien n'a pu être lu (règle n°299).
"""
import glob, html, json, os, re, sys

import panne

DEPOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ECARTES = (".git", "node_modules", "_site", "_archive-anciennes-versions")

C4 = "theme-2-structure-fonctionnement-comportement/C4-decrire-et-caracteriser-lorganisation/"

# Page → nombre de dessins de réseau qu'elle porte encore. Relevé du 11/12/2026, après le pilote 5e_C4.1.
EN_ATTENTE = {
    # 5e_C4.7 — « Le réseau de la salle techno » : fait le 11/12/2026 (captures de 5e_reseau_local_TECHNO-C4.pkt,
    # plan de la salle en arrière-plan ; les fenêtres de réglage déclarent « sans arrière-plan » avec leur raison)
    # 4e_C4.1 — le jardin connecté : fait le 11/12/2026 (capture de 4e_jardin_TECHNO-C4.pkt)
    # 4e_C4.7 — « SOS serre » : fait le 11/12/2026 (captures de 4e_serre_TECHNO-C4.pkt, plan salle · local technique ·
    # serre en arrière-plan) ; les deux dessins du QCM XXL sont des concepts génériques, rangés dans GARDES
    # 3e_C4.8 — le pont numérique : fait le 11/12/2026 (captures de 3e_routage_MQ_NY_TECHNO-C4.pkt, plan des lieux
    # Martinique · océan · New York en arrière-plan)
    # 3e_C4.7 — Internet jusqu'à Sainte-Luce : fait le 11/12/2026 (capture de 3e_internet_sainte_luce_TECHNO-C4.pkt,
    # plan collège · Internet · mairie et maison en arrière-plan ; Packet Tracer plutôt que Filius, qui n'a pas d'arrière-plan)
}

# Dessin justifié → sa raison. Ce n'est pas un réseau à construire dans le logiciel : il reste un dessin.
GARDES = {
    "reseau_zigbee_maillage.svg": "concept : le maillage Zigbee d'une maison, pas un réseau de la classe",
    "reseau_nfc_paiement.svg": "concept : un paiement sans contact, pas un réseau à construire",
    "reseau_rfid_portique.svg": "concept : un portique RFID, pas un réseau à construire",
    "reseau_bluetooth_paire.svg": "concept : deux appareils appairés en Bluetooth",
    "reseau_filaire_vs_sansfil.svg": "concept : comparaison filaire / sans fil",
    "reseau_rj45_cable.svg": "objet : la prise RJ45 et son câble, dessinés de près",
    "reseau_switch_ports.svg": "objet : la face avant d'un commutateur, dessinée de près",
    "conception_deux_reseaux_recette.svg": "conception au cahier (n°22) : le schéma que l'élève dessine lui-même",
    "doc_deux_reseaux_capteurs.svg": "document : deux fiches chiffrées (2024, 2026) à comparer, aucun réseau dessiné",
    "reseau_routeur_lan_internet.svg": "concept : la frontière réseau local / Internet d'une maison, pas un réseau de la classe",
    "reseau_local_schema.svg": "concept : la convention trait plein / pointillés sur un réseau domestique générique (QCM XXL)",
}

NOM_RESEAU = re.compile(r"^(pt_[\w%-]*|[\w%-]*(reseau|topologie|routeur|switch|wifi)[\w%-]*)\.svg$", re.I)
SVG = re.compile(r"""[\w./%-]*?([\w%-]+\.svg)\b""", re.I)
POIDS_MAX = 300 * 1024
ALT_MIN = 40
COMMENTAIRE = re.compile(r"<!--.*?-->", re.S)
CLASSE = re.compile(r"""\bclass\s*=\s*(["'])(.*?)\1""", re.S | re.I)
IMG = re.compile(r"<img\b[^<>]*>", re.I)
PKT = re.compile(r"""href\s*=\s*(["'])([^"']+\.pkt)\1""", re.I)
CREDIT = re.compile(r"©\s*Cisco", re.I)


def attr(balise, nom):
    m = re.search(r"""\s%s\s*=\s*(["'])(.*?)\1""" % nom, balise, re.S | re.I)
    return html.unescape(m.group(2)) if m else None


def pages(racine):
    return [f for f in sorted(glob.glob(os.path.join(racine, "**", "*.html"), recursive=True))
            if not any(os.sep + e + os.sep in os.sep + os.path.relpath(f, racine) + os.sep for e in ECARTES)]


def rel(f, racine):
    return os.path.relpath(f, racine).replace(os.sep, "/")


def sans_commentaires(texte):
    return COMMENTAIRE.sub(lambda m: "\n" * m.group(0).count("\n"), texte)


def ligne(texte, pos):
    return texte.count("\n", 0, pos) + 1


def dessins(texte, gardes):
    """[(ligne, nom)] — les références à un dessin de réseau (R1), dessins justifiés exclus."""
    t = sans_commentaires(texte)
    return [(ligne(t, m.start()), m.group(1)) for m in SVG.finditer(t)
            if NOM_RESEAU.match(m.group(1)) and m.group(1) not in gardes]


def declarations(dossier, racine):
    textes, d, racine = [], os.path.abspath(dossier), os.path.abspath(racine)
    while True:
        p = os.path.join(d, "SOURCES_MEDIAS.md")
        if os.path.isfile(p):
            textes.append(open(p, encoding="utf-8", errors="replace").read())
        if d == racine or os.path.dirname(d) == d:
            return textes
        d = os.path.dirname(d)


def captures(f, texte, racine):
    """(nombre de captures, [(ligne, raison)]) — R2 et R3."""
    t = sans_commentaires(texte)
    fautes, sources, n_cap = [], None, 0
    for m in IMG.finditer(t):
        b = m.group(0)
        c = CLASSE.search(b)
        src = (attr(b, "src") or "").split("?")[0]
        nom = src.rsplit("/", 1)[-1]
        if not ((c and "capture-pt" in c.group(2).split()) or nom.endswith("_packet_tracer.png")):
            continue
        n_cap += 1
        n = ligne(t, m.start())
        chemin = os.path.normpath(os.path.join(os.path.dirname(f), src))
        if not os.path.isfile(chemin):
            fautes.append((n, "R2 « %s » : fichier introuvable" % src))
        elif os.path.getsize(chemin) > POIDS_MAX:
            fautes.append((n, "R2 « %s » : %d Ko, plus de 300 Ko" % (nom, os.path.getsize(chemin) // 1024)))
        alt = attr(b, "alt")
        if not alt or len(alt.strip()) < ALT_MIN:
            fautes.append((n, "R2 « %s » : texte alt absent ou trop court — il dit le réseau en mots "
                              "(appareils, liaisons, noms)" % nom))
        if sources is None:
            sources = declarations(os.path.dirname(f), racine)
        lignes = [l for s in sources for l in s.splitlines()
                  if nom in l and "Capture d'écran réelle" in l.replace("’", "'") and "Cisco" in l]
        if not lignes:
            fautes.append((n, "R2 « %s » : aucune ligne « Capture d'écran réelle … Cisco » ne la déclare "
                              "dans un SOURCES_MEDIAS.md" % nom))
        elif not any("arrière-plan" in l for l in lignes):
            fautes.append((n, "R4 « %s » : sa ligne de SOURCES_MEDIAS.md ne dit pas son arrière-plan — les lieux de "
                              "la séance, posés dans Packet Tracer derrière les appareils (n°389, point 7)" % nom))
    if n_cap and not CREDIT.search(t):
        fautes.append((0, "R2 la page montre %d capture(s) de Packet Tracer sans le crédit « © Cisco »" % n_cap))
    base = os.path.basename(f)
    if n_cap and not base.startswith(("qcm_", "synthese_")):
        liens = [l for _, l in PKT.findall(t)]
        if not liens:
            fautes.append((0, "R3 la page montre une capture de Packet Tracer sans proposer le fichier .pkt"))
        for l in liens:
            if not os.path.isfile(os.path.normpath(os.path.join(os.path.dirname(f), l))):
                fautes.append((0, "R3 « %s » : fichier .pkt introuvable" % l))
    return n_cap, fautes


def releve(racine, registre, gardes):
    lues = pages(racine)
    attente, refus, vus, n_captures = {}, [], set(), 0
    for f in lues:
        texte = open(f, encoding="utf-8", errors="replace").read()
        r = rel(f, racine)
        d = dessins(texte, gardes)
        n_cap, fautes = captures(f, texte, racine)
        n_captures += n_cap
        for n, raison in fautes:
            refus.append({"page": r, "ligne": n, "raison": raison})
        if r in registre:
            vus.add(r)
            if len(d) != registre[r]:
                refus.append({"page": r, "ligne": 0, "raison":
                              "registre périmé : EN_ATTENTE dit %d dessin(s), la page en porte %d — mets la ligne "
                              "à jour (ou retire-la si 0)" % (registre[r], len(d))})
            elif d:
                attente[r] = d
        elif d:
            refus.append({"page": r, "ligne": d[0][0], "raison":
                          "%d dessin(s) de réseau hors registre (premier : %s) — un réseau se construit dans "
                          "Packet Tracer et se capture (clé de voûte n°389) ; un concept qui n'est pas un réseau "
                          "à construire s'écrit dans GARDES avec sa raison" % (len(d), d[0][1])})
    for r in sorted(set(registre) - vus):
        refus.append({"page": r, "ligne": 0, "raison":
                      "registre périmé : la page n'existe plus — retire sa ligne d'EN_ATTENTE"})
    return lues, attente, refus, n_captures


def main(muet=False, en_json=False, racine=None, registre=None, gardes=None):
    racine = DEPOT if racine is None else racine
    registre = EN_ATTENTE if registre is None else registre
    gardes = GARDES if gardes is None else gardes
    lues, attente, refus, n_captures = releve(racine, registre, gardes)
    if not lues:
        return panne.rien_vu("aucune page .html sous %s" % racine)
    total = sum(len(d) for d in attente.values())
    if en_json:
        print(json.dumps({
            "pages_lues": len(lues), "captures": n_captures, "dessins_en_attente": total,
            "en_attente": {p: {"compte": len(d), "dessins": [{"ligne": n, "nom": q} for n, q in d]}
                           for p, d in attente.items()},
            "refus": refus,
        }, ensure_ascii=False, indent=1))
        return 1 if refus else 0
    if refus:
        print("⛔ %d refus (clé de voûte n°389 — un réseau se montre tel que Packet Tracer le dessine) :" % len(refus))
        for x in refus:
            print("  %s%s  %s" % (x["page"], ":%d" % x["ligne"] if x["ligne"] else "", x["raison"]))
    if not muet or refus:
        if attente:
            print("⏳ %d dessin(s) de réseau en attente dans %d page(s) du registre EN_ATTENTE :" % (total, len(attente)))
            for p, d in attente.items():
                print("  %3d  %s" % (len(d), p))
        print("%d page(s) lues · %d capture(s) de Packet Tracer · %d dessin(s) en attente%s" % (
            len(lues), n_captures, total, "" if refus else " · ✅ aucun dessin de réseau hors registre"))
    return 1 if refus else 0


if __name__ == "__main__":
    sys.exit(main("--muet" in sys.argv, "--json" in sys.argv))
