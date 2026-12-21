#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Règle d'or n°379 (en essai depuis le 05/12/2026) : une consigne s'écoute.

Sous la clé de voûte n°378 (« Moins à lire, plus à voir et à entendre »). Chaque consigne d'une page élève porte un
bouton 🔊 qui la lit avec la voix naturelle choisie par Pascal (Piper, `fr_FR-siwis-medium`, 21/10/2026) ; le texte
reste affiché ; jamais de lecture automatique ; la synthèse du navigateur n'est qu'un secours. Skill `voix-consignes`.

LE BOUTON ATTENDU (convention du skill `voix-consignes`, 05/12/2026)
  <button type="button" class="voix-consigne" data-voix="voix/<id>">🔊 Écouter</button>
  posé DANS l'élément de la consigne (juste AVANT elle quand c'est une liste, un tableau ou un groupe de champs) ; les
  fichiers `voix/<id>.ogg` (Opus) et/ou `voix/<id>.mp3` sont à côté de la page. Posé par `_outils/voix_consignes/`.

CE QUI EST LU : toute page `.html` sous `theme-*`, hors archive, `_generation/`, QCM (`qcm_*`, `miniquiz_*`), pages
enseignant (`synthese_professeur*`, `fiche_*`), lexiques et pages de renvoi (`<meta http-equiv="refresh">`).
Une consigne est un élément dont un jeton de classe est `consigne`, commence par `consigne` ou finit par `-consigne`
(comme `controle_consignes_a_la_ligne.py`) ; une consigne rangée dans une autre ne compte qu'une fois.

CE QUI EST RELEVÉ
  V  ✘ un bouton `voix-consigne` sans `data-voix`, ou dont aucun fichier (.ogg, .opus, .mp3) n'existe à côté de la page ;
  A  ✘ un `<audio autoplay>` : jamais de lecture au chargement ;
  N  ✘ une page qui ne parle qu'avec la synthèse du navigateur (refus depuis le 21/12/2026, Pascal : « Oui pour les
       prochains également » — toute voix d'une page est une voix Piper ; la synthèse n'est qu'un secours) (`speechSynthesis` sans aucun fichier audio ; un
       lecteur qui écrit le début du nom, « Audio/velo-cargo_scene », compte quand un fichier de ce dossier commence
       ainsi) ;
  et, en mesure : consignes, consignes qui s'écoutent (un bouton dont le fichier existe), pages qui ont une voix
  naturelle (fichiers .opus/.mp3).

    python3 _outils/controle_voix_consignes.py                  # tout le site : les totaux
    python3 _outils/controle_voix_consignes.py --detail         # et page par page
    python3 _outils/controle_voix_consignes.py <page.html>…     # ces pages
    python3 _outils/controle_voix_consignes.py --strict <page>… # sortie 1 s'il reste un V ou un A
    python3 _outils/controle_voix_consignes.py --json <f.json>  # écrit aussi le relevé

CODES DE SORTIE (n°299) : 0 mesure faite · 1 un V ou un A, avec --strict seulement · 2 aucune page lue, ou usage.
Règle en essai : sans --strict, le script ne refuse rien. Banc : `python3 _outils/tests_controle_voix_consignes.py`.
"""
import argparse
import html.parser
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMES = ("theme-1-objets-systemes-usages-interactions", "theme-2-structure-fonctionnement-comportement",
          "theme-3-creation-conception-realisation-innovations")
HORS_PAGE = re.compile(r"^(qcm_|miniquiz_|synthese_professeur|fiche_|lexique)", re.I)
BALISES_VIDES = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
AUDIO = re.compile(r"""["'(]([^"'()\s]+\.(?:opus|mp3|ogg|m4a))["')]""", re.I)
EXT_AUDIO = (".opus", ".mp3", ".ogg", ".m4a")
CHAINE = re.compile(r"""["']([\w./-]{3,120}/[\w.-]+)["']""")


def voix_par_prefixe(source, dossier):
    """Un lecteur pas à pas écrit souvent le début du nom (« Audio/velo-cargo_scene ») et ajoute le numéro et
    l'extension par script : la voix existe si un fichier audio de ce dossier commence par ce début."""
    trouves = set()
    for ch in set(CHAINE.findall(source)):
        rep, debut = os.path.split(ch)
        chemin = os.path.normpath(os.path.join(dossier, rep))
        if not debut or not os.path.isdir(chemin):
            continue
        try:
            noms = os.listdir(chemin)
        except OSError:
            continue
        if any(n.startswith(debut) and n.lower().endswith(EXT_AUDIO) for n in noms):
            trouves.add(ch)
    return trouves


def est_consigne(classes):
    for c in classes:
        if c == "voix-consigne":
            continue
        if c == "consigne" or c.startswith("consigne") or c.endswith("-consigne"):
            return True
    return False


class Lecteur(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile = []              # (balise, numéro de consigne ouverte ou None)
        self.consignes = []         # [liste des data-voix de ses boutons]
        self.boutons = []           # data-voix (ou None)
        self.autoplay = 0
        self.renvoi = False
        self.attente = None         # bouton posé juste AVANT une consigne-liste (voix_consignes/poser.py)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").lower().split()
        ouverte = self.pile[-1][1] if self.pile else None
        if tag == "meta" and (a.get("http-equiv") or "").lower() == "refresh":
            self.renvoi = True
        if tag == "audio" and "autoplay" in a:
            self.autoplay += 1
        if "voix-consigne" in classes:
            self.boutons.append(a.get("data-voix"))
            if ouverte is not None:
                self.consignes[ouverte].append(a.get("data-voix"))
            else:
                self.attente = a.get("data-voix")
        if ouverte is None and est_consigne(classes):
            self.consignes.append([self.attente] if self.attente else [])
            self.attente = None
            ouverte = len(self.consignes) - 1
        if tag not in BALISES_VIDES:
            self.pile.append((tag, ouverte))

    def handle_endtag(self, tag):
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                break


def lire(chemin):
    with open(chemin, encoding="utf-8", errors="replace") as f:
        source = f.read()
    lecteur = Lecteur()
    lecteur.feed(source)
    dossier = os.path.dirname(chemin)
    def existe(v):
        if not v:
            return False
        base = os.path.join(dossier, v)
        candidats = [base] if os.path.splitext(v)[1] else [base + ".ogg", base + ".opus", base + ".mp3"]
        return any(os.path.isfile(c) for c in candidats)
    manquants = [v or "(data-voix absent)" for v in lecteur.boutons if not existe(v)]
    audios = sorted(set(AUDIO.findall(source)) | voix_par_prefixe(source, dossier))
    navigateur = "speechSynthesis" in source or "SpeechSynthesisUtterance" in source
    # un lecteur qui ne parle qu'avec le navigateur, même dans une page qui a d'autres fichiers audio : un <script> qui
    # fabrique une SpeechSynthesisUtterance sans jamais jouer un fichier (21/12/2026 : « Oui pour les prochains également »)
    lecteur_seul = any("SpeechSynthesisUtterance" in b and not re.search(r"new Audio\(|\.play\(\)|<audio", b)
                       for b in re.findall(r"<script\b[^>]*>(.*?)</script>", source, re.S | re.I))
    return {
        "fichier": os.path.relpath(chemin, RACINE) if chemin.startswith(RACINE) else chemin,
        "renvoi": lecteur.renvoi,
        "consignes": len(lecteur.consignes),
        "consignes_avec_voix": sum(1 for vs in lecteur.consignes if any(existe(v) for v in vs)),
        "boutons": len(lecteur.boutons),
        "V": manquants,
        "A": lecteur.autoplay,
        "voix_naturelle": bool(audios),
        "N": (navigateur and not audios) or lecteur_seul,
        "navigateur": navigateur,
    }


def pages_du_site():
    for t in THEMES:
        for d, _, fs in os.walk(os.path.join(RACINE, t)):
            if "_archive" in d or "_generation" in d or ".git" in d:
                continue
            for f in sorted(fs):
                if f.endswith(".html") and not HORS_PAGE.match(f):
                    yield os.path.join(d, f)


def main():
    ap = argparse.ArgumentParser(description="n°379 (en essai) : une consigne s'écoute.")
    ap.add_argument("pages", nargs="*")
    ap.add_argument("--detail", action="store_true", help="une ligne par page")
    ap.add_argument("--strict", action="store_true", help="sortie 1 s'il reste un V, un A ou un N")
    ap.add_argument("--json", metavar="FICHIER", help="écrit aussi le relevé en JSON")
    a = ap.parse_args()

    chemins = [os.path.abspath(p) for p in a.pages] if a.pages else list(pages_du_site())
    releves = []
    for c in chemins:
        if not os.path.isfile(c):
            print("Introuvable : " + c, file=sys.stderr)
            continue
        try:
            r = lire(c)
        except (OSError, ValueError) as e:
            print("Lecture impossible : %s (%s)" % (c, e), file=sys.stderr)
            continue
        if not r["renvoi"]:
            releves.append(r)
    if not releves:
        print("Aucune page lue : le contrôle n'a rien vérifié (n°299).", file=sys.stderr)
        return 2

    for r in releves:
        for v in r["V"]:
            print("✘ V %s : bouton 🔊 sans fichier audio — %s" % (r["fichier"], v))
        if r["A"]:
            print("✘ A %s : %d audio en lecture automatique" % (r["fichier"], r["A"]))
        if r["N"]:
            print("✘ N %s : la seule voix est la synthèse du navigateur — à donner à Piper (voix_consignes/)" % r["fichier"])
        if a.detail:
            print("  %s : %d consigne(s), %d avec 🔊 ; voix naturelle : %s"
                  % (r["fichier"], r["consignes"], r["consignes_avec_voix"], "oui" if r["voix_naturelle"] else "non"))

    n_cons = sum(r["consignes"] for r in releves)
    n_voix = sum(r["consignes_avec_voix"] for r in releves)
    n_v = sum(len(r["V"]) for r in releves)
    n_a = sum(r["A"] for r in releves)
    nat = sum(r["voix_naturelle"] for r in releves)
    nav = sum(r["N"] for r in releves)
    pc = round(100 * n_voix / n_cons, 1) if n_cons else 0
    print("Voix des consignes (n°379, en essai) — %d pages : %d consignes, %d avec leur bouton 🔊 (%s %%)"
          % (len(releves), n_cons, n_voix, pc))
    print("  pages qui ont une voix naturelle (fichiers audio) : %d · pages qui ne parlent qu'avec la synthèse du "
          "navigateur : %d · boutons sans fichier : %d · lectures automatiques : %d" % (nat, nav, n_v, n_a))
    print("Bilan n°379 (en essai) : consignes avec 🔊 %d/%d (%s %%) · voix du navigateur seule %d · V %d · A %d"
          % (n_voix, n_cons, pc, nav, n_v, n_a))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(releves, f, ensure_ascii=False, indent=1)
    return 1 if (a.strict and (n_v or n_a or nav)) else 0


if __name__ == "__main__":
    sys.exit(main())
