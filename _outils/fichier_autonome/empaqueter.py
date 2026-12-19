#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fichier autonome — une page du site, avec tout ce qu'elle charge, dans UN SEUL fichier HTML (19/12/2026).

    python3 _outils/fichier_autonome/empaqueter.py <page.html> [--sortie DOSSIER] [--nom NOM.html] [--avec PAGE.html …]
    python3 _outils/fichier_autonome/empaqueter.py --tout [--sortie DOSSIER] [--par-niveau]   # toutes les séquences du site
    (sous Windows : `python` ; pour un même état du dépôt, les fichiers produits sont les mêmes, à l'octet près, d'une
     machine à l'autre — l'outil n'interroge ni le registre ni /etc/mime.types, il écrit en octets, et il rend aux
     fichiers texte emballés les fins de ligne du dépôt : la dernière ligne donne l'empreinte du lot, à comparer)

Le fichier produit s'ouvre d'un double clic, sans Internet et sans le dossier du site : clé USB, ENT, tablette, courriel.
Ce n'est ni le site gardé par le service worker (n°384, skill `site-hors-ligne`), ni le kit (le dossier entier sur une clé) :
c'est UNE séquence, à remettre à quelqu'un. La page publiée reste la source : le fichier se refabrique, il ne se corrige pas,
et il ne se verse PAS au dépôt (1 à 11 Mo pièce, 300 Mo pour les 60 séquences) — sortie par défaut : `_sortie/fichier_autonome/`, ignoré par git.

Ce qui entre dans le fichier (chaque chemin relatif qui mène à un fichier du dépôt) :
  · images, schémas, sons, films, sous-titres, PDF, fichiers à télécharger (.pkt, .csv, .ods…) : attributs `src`, `href`,
    `poster`, `data`, `srcset`, tout attribut `data-…`, et `url(…)` des feuilles de style ;
  · feuilles de style et scripts liés (`<link rel=stylesheet>`, `<script src>`) ;
  · les sons et images dont un script construit le nom (voix des consignes, voix des animations) : une table posée en
    tête de page, et une cale qui la consulte quand un script donne une adresse à un son, une image, un film ou son
    affiche (propriétés `src` et `poster`, `setAttribute`, `new Audio`, et le HTML posé par `innerHTML`) ;
  · les pages du même dossier que la page relie et qui font partie de la séquence — QCM, lexique, et celles de `--avec` :
    emballées à leur tour, elles se TÉLÉCHARGENT puis s'ouvrent (un navigateur refuse d'ouvrir une page `data:`) ;
  · une page affichée dans un cadre (`<iframe src>`) : emballée et gardée dans le cadre.
Ce qui n'y entre pas : les autres pages du site (leurs liens deviennent des adresses du site publié, qui demandent
Internet) et les outils en ligne (Vittascience, Pix). Un film garde sa version MP4 seule, un son sa version MP3 seule
(l'adresse .ogg mène au même MP3) : les deux formats se lisent partout, et le fichier pèse moins.

Le contrôle qui va avec : `python3 _outils/fichier_autonome/banc.py <fichier>` l'ouvre dans Chromium, réseau coupé, dans un
dossier vide, à 390 et 1 280 px. Un fichier emballé n'est pas un fichier vérifié.

CODES DE SORTIE (n°299) : 0 fait · 1 il reste un chemin relatif que l'outil n'a pas su emballer · 2 page introuvable ou
hors du dépôt.
"""
import argparse
import base64
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent.parent
SITE = "https://pll-process.github.io/en-ligne-pour-le-cycle-4/"
SORTIE = RACINE / "_sortie" / "fichier_autonome"

MIME = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp",
        ".gif": "image/gif", ".ico": "image/x-icon", ".mp3": "audio/mpeg", ".ogg": "audio/ogg", ".wav": "audio/wav",
        ".mp4": "video/mp4", ".webm": "video/webm", ".vtt": "text/vtt;charset=utf-8", ".pdf": "application/pdf",
        ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".json": "application/json",
        ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".csv": "text/csv;charset=utf-8",
        ".txt": "text/plain;charset=utf-8", ".glb": "model/gltf-binary", ".html": "text/html;charset=utf-8"}
# Les fichiers qui ne font que se télécharger. Le type est écrit ICI, jamais demandé à la machine : `mimetypes` lit le
# registre de Windows ou /etc/mime.types, et le même dépôt donnait alors des fichiers différents d'un poste à l'autre
# (19/12/2026). Une extension absente des deux tables part en `application/octet-stream` : elle se télécharge quand même.
MIME_TELECHARGE = {".py": "text/x-python", ".md": "text/markdown", ".stl": "model/stl",
                   ".ods": "application/vnd.oasis.opendocument.spreadsheet",
                   ".odp": "application/vnd.oasis.opendocument.presentation",
                   ".odt": "application/vnd.oasis.opendocument.text",
                   ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                   ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                   ".zip": "application/zip"}
# Fins de ligne. Sous Windows, git extrait souvent les fichiers texte avec des CRLF (`core.autocrlf`), et le dossier de
# travail finit en mélange : le même dépôt donnait des fichiers autonomes différents d'un poste à l'autre (19/12/2026,
# 14 séquences sur 60 sur le poste de Pascal). Un fichier texte emballé reprend donc les fins de ligne que le DÉPÔT
# garde : LF, sauf pour les fichiers que git lui-même garde en CRLF (des CSV pour tableur). Sans git (une copie du site
# sans son historique), les fichiers sont pris tels qu'ils sont.
TEXTE = {".svg", ".css", ".js", ".mjs", ".csv", ".vtt", ".txt", ".json", ".py", ".md", ".ino"}
_GARDES_EN_CRLF = None


def gardes_en_crlf():
    """Les fichiers que le dépôt garde en CRLF (ou mêlés), d'après git ; None si git ne répond pas."""
    global _GARDES_EN_CRLF
    if _GARDES_EN_CRLF is None:
        _GARDES_EN_CRLF = False
        try:
            r = subprocess.run(["git", "-C", str(RACINE), "-c", "core.quotepath=false", "ls-files", "--eol"],
                               capture_output=True, text=True, encoding="utf-8", timeout=120)
            if r.returncode == 0 and r.stdout.strip():
                _GARDES_EN_CRLF = {(RACINE / ligne.split("\t", 1)[1]).resolve() for ligne in r.stdout.splitlines()
                                   if "\t" in ligne and ligne.startswith(("i/crlf", "i/mixed"))}
        except Exception:
            pass
    return None if _GARDES_EN_CRLF is False else _GARDES_EN_CRLF


# Ce qu'un lien fait télécharger (le navigateur n'ouvre pas une adresse `data:` dans un onglet).
A_TELECHARGER = {".pkt", ".pdf", ".csv", ".ods", ".odt", ".xlsx", ".docx", ".zip", ".sb3", ".ino", ".py", ".txt", ".stl",
                 ".gan", ".json", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".mp3", ".mp4"}
ATTRIBUTS = r'(?<![\w-])(src|href|poster|data|data-[a-z0-9-]+)="([^"]*)"'
EXTERNE = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", re.I)


class Emballeur:
    def __init__(self, avec=()):
        self.avec = set(avec)
        self.poids = {}          # chemin relatif au dépôt → octets emballés
        self.restes = []         # chemins relatifs laissés tels quels (fichier introuvable)
        self.pages = []          # pages emballées à leur tour
        self.liens = {}          # ce qu'un lien fait télécharger : nom du fichier → adresse data:
        self.cache = {}
        self.sous = {}

    # ── les briques ────────────────────────────────────────────────────────────────────────────
    def uri(self, fichier, mime=None):
        fichier = fichier.resolve()
        if fichier not in self.cache:
            brut = fichier.read_bytes()
            ext = fichier.suffix.lower()
            if ext in TEXTE and b"\r\n" in brut:
                gardes = gardes_en_crlf()
                if gardes is not None and fichier not in gardes:
                    brut = brut.replace(b"\r\n", b"\n")
            m = mime or MIME.get(ext) or MIME_TELECHARGE.get(ext) or "application/octet-stream"
            self.cache[fichier] = "data:" + m + ";base64," + base64.b64encode(brut).decode()
            try:
                self.poids[fichier.relative_to(RACINE).as_posix()] = len(brut)
            except ValueError:
                self.poids[str(fichier)] = len(brut)
        return self.cache[fichier]

    @staticmethod
    def cible(dossier, chemin):
        """Le fichier du dépôt que désigne un chemin relatif, ou None (adresse externe, ancre, fichier absent)."""
        if not chemin or EXTERNE.match(chemin):
            return None
        base = unquote(chemin.split("#", 1)[0].split("?", 1)[0])
        # une phrase rangée dans un attribut `data-…` n'est pas un chemin : un chemin est court, tient sur une ligne, et
        # (hors d'un dossier) finit par une extension
        if not base or len(base) > 240 or "\n" in base or base.startswith("…") or not re.search(r"\.[A-Za-z0-9]{1,5}$", base):
            return None
        try:
            f = (dossier / base).resolve()
            return f if f.is_file() and (RACINE in f.parents) else None
        except (OSError, ValueError):
            return None

    @staticmethod
    def en_commentaire(h, position):
        """Vrai si `position` tombe dans un commentaire HTML (un chemin écrit là n'est pas chargé par la page)."""
        debut = h.rfind("<!--", 0, position)
        return debut != -1 and h.find("-->", debut, position) == -1

    def css(self, texte, dossier):
        def un(m):
            f = self.cible(dossier, m.group(2).strip())
            return "url(" + self.uri(f) + ")" if f else m.group(0)
        return re.sub(r"url\(\s*(['\"]?)([^)'\"]+)\1\s*\)", un, texte)

    # ── une page ───────────────────────────────────────────────────────────────────────────────
    def page(self, fichier, principale=True):
        fichier = fichier.resolve()
        dossier = fichier.parent
        h = fichier.read_text(encoding="utf-8")
        self.pages.append(fichier.name)

        # 1. feuilles de style et scripts liés
        def lien_css(m):
            f = self.cible(dossier, re.search(r'href="([^"]+)"', m.group(0)).group(1))
            return "<style>" + self.css(f.read_text(encoding="utf-8"), f.parent) + "</style>" if f else m.group(0)
        h = re.sub(r'<link\b(?=[^>]*\brel="stylesheet")[^>]*\bhref="[^"]+"[^>]*>', lien_css, h)

        def script_lie(m):
            f = self.cible(dossier, m.group(2))
            if not f:
                return m.group(0)
            self.poids[f.relative_to(RACINE).as_posix()] = f.stat().st_size
            attrs = re.sub(r'\s*\bsrc="[^"]*"', "", m.group(1) + m.group(3))
            attrs = re.sub(r"\s*\b(?:defer|async)\b", "", attrs)
            return "<script" + attrs + ">" + re.sub(r"</script", r"<\\/script", f.read_text(encoding="utf-8"), flags=re.I) + "</script>"
        h = re.sub(r'<script\b([^>]*?)\bsrc="([^"]+)"([^>]*)>\s*</script>', script_lie, h)

        # 2. les feuilles de style écrites dans la page
        h = re.sub(r"(<style\b[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + self.css(m.group(2), dossier) + m.group(3), h, flags=re.S)

        # 3. un film garde son MP4 seul quand il a les deux
        def film(m):
            bloc = m.group(0)
            if re.search(r'<source\b[^>]*\.mp4"', bloc):
                bloc = re.sub(r'\s*<source\b[^>]*\.webm"[^>]*>', "", bloc)
            return bloc
        h = re.sub(r"<video\b.*?</video>", film, h, flags=re.S)

        # 4. srcset (une image par largeur d'écran)
        def jeu(m):
            morceaux = []
            for cand in m.group(1).split(","):
                cand = cand.strip()
                if not cand:
                    continue
                adresse, _, reste = cand.partition(" ")
                f = self.cible(dossier, adresse)
                morceaux.append((self.uri(f) if f else adresse) + ((" " + reste) if reste else ""))
                if not f and not EXTERNE.match(adresse):
                    self.restes.append(fichier.name + " · srcset : " + adresse)
            return 'srcset="' + ", ".join(morceaux) + '"'
        h = re.sub(r'(?<![\w-])srcset="([^"]*)"', jeu, h)

        # 5. les liens : une page de la séquence ou un fichier se téléchargent ; une autre page du site garde son adresse
        def lien(m):
            balise = m.group(0)
            mh = re.search(r'(?<![\w-])href="([^"]*)"', balise)
            if not mh or EXTERNE.match(mh.group(1)) or not mh.group(1):
                return balise
            chemin = mh.group(1)
            base, _, ancre = chemin.partition("#")
            f = self.cible(dossier, chemin)
            if f is None:
                if re.search(r"\.(?:html?|png|jpe?g|svg|webp|pdf|pkt|csv|ods|zip)$", base, re.I):
                    self.restes.append(fichier.name + " · lien : " + chemin)
                return balise
            ext = f.suffix.lower()
            if ext in (".html", ".htm"):
                if f == fichier:
                    neuf = 'href="#' + ancre + '"'
                elif principale and f.parent == dossier and (f.name in self.avec or re.match(r"(?:qcm|lexique)[_-]", f.name)):
                    self.liens[f.name] = self.sous_page(f)
                    neuf = 'href="#" download="' + f.name + '" data-fa-lien="' + f.name + '" data-fa-page="1"'
                else:
                    neuf = 'href="' + SITE + f.relative_to(RACINE).as_posix() + (("#" + ancre) if ancre else "") + '"'
            elif ext in A_TELECHARGER or ext not in MIME:
                self.liens[f.name] = self.uri(f)
                neuf = 'href="#" download="' + f.name + '" data-fa-lien="' + f.name + '"'
            else:
                neuf = 'href="' + self.uri(f) + '"'
            balise = balise[:mh.start()] + neuf + balise[mh.end():]
            if "data-fa-lien" in neuf:                                    # un seul attribut `download`, celui qui nomme le fichier
                balise = re.sub(r'\s+download(?:="")?(?=[\s>])', "", balise)
                balise = re.sub(r'\s+target="_blank"', "", balise)
            return balise
        h = re.sub(r"<a\b[^>]*>", lien, h)
        h = re.sub(r'(<a\b[^>]*\bdata-fa-page="1"[^>]*>)(?!⬇)', r"\1⬇ ", h)

        # 5 bis. tous les autres attributs qui mènent à un fichier
        def attribut(m):
            nom, chemin = m.group(1), m.group(2)
            if EXTERNE.match(chemin) or not chemin or nom.startswith("data-fa-"):      # data-fa-… : les clés de cet outil
                return m.group(0)
            base, _, ancre = chemin.partition("#")
            f = self.cible(dossier, chemin)
            if f is None:
                if not nom.startswith("data") and not chemin.startswith("…") and re.search(r"\.(?:html?|png|jpe?g|svg|webp|gif|mp[34]|ogg|webm|vtt|pdf|css|js|json)$", base, re.I) \
                        and not self.en_commentaire(h, m.start()):
                    self.restes.append(fichier.name + " · " + nom + " : " + chemin)
                return m.group(0)
            ext = f.suffix.lower()
            if ext in (".html", ".htm"):
                if nom == "src":                                          # une page dans un cadre
                    return 'src="' + self.sous_page(f) + '"'
                if nom.startswith("data-"):
                    return m.group(0)
                return nom + '="' + SITE + f.relative_to(RACINE).as_posix() + (("#" + ancre) if ancre else "") + '"'
            if nom.startswith("data-") and ext not in MIME:
                return m.group(0)
            return nom + '="' + self.uri(f) + '"'
        h = re.sub(ATTRIBUTS, attribut, h)

        # 6. les sons et images dont un script construit le nom
        if principale:
            h = self.table(h, dossier)
        return h

    def sous_page(self, f, requete=""):
        """Une page emballée à son tour. `requete` (« ?pilote ») : une adresse `data:` n'a pas de paramètres — la page jointe les
        lit dans `location.search`, on les lui donne donc par une variable posée en tête (labos SimuLab pilotés par la page)."""
        f = f.resolve()
        if (f, requete) not in self.sous:
            corps = self.page(f, principale=False)
            if requete:
                corps = corps.replace("location.search", "(window.__FA_Q||location.search)")
                pose = "<script>window.__FA_Q=" + json.dumps(requete) + ";</script>"
                corps, n = re.subn(r"(<head\b[^>]*>)", lambda m: m.group(1) + pose, corps, count=1)
                if not n:
                    corps = pose + corps
            self.sous[(f, requete)] = "data:text/html;charset=utf-8;base64," + base64.b64encode(corps.encode("utf-8")).decode()
        return self.sous[(f, requete)]

    def table(self, h, dossier):
        """Les fichiers que la page ne nomme pas en entier : `voix/<id>` + « .ogg », `Audio/x_etape` + 3 + « .mp3 »…"""
        sans_donnees = re.sub(r"data:[a-z]+/[a-z0-9.+;=-]+,[A-Za-z0-9+/=]+", "", h)
        table, alias = {}, {}
        for sous in ("voix", "Audio", "Images"):
            d = dossier / sous
            if not d.is_dir():
                continue
            for f in sorted(d.iterdir()):
                ext = f.suffix.lower()
                if not f.is_file() or ext not in (".mp3", ".ogg", ".png", ".jpg", ".jpeg", ".svg", ".webp"):
                    continue
                rel = sous + "/" + f.name
                tige = sous + "/" + f.stem
                racine = re.sub(r"\d+$", "", tige)                      # « Audio/chaines_etape3 » → « Audio/chaines_etape »
                if rel in sans_donnees:
                    continue                                             # déjà nommé en entier : l'attribut l'a emballé…
                if not (tige in sans_donnees or (racine != tige and len(racine) > len(sous) + 4 and racine in sans_donnees)):
                    continue
                if ext == ".ogg" and f.with_suffix(".mp3").is_file():
                    alias[rel] = tige + ".mp3"                           # l'adresse .ogg mène au MP3 : un seul son dans le fichier
                    continue
                table[rel] = self.uri(f)
        # …sauf si un script, lui, écrit ce nom entier : il lui faut la table aussi
        for m in sorted(set(re.findall(r"""["'`]((?:[\w.%-]+/)+[^"'`\s<>/]+\.(?:mp3|ogg|wav|png|jpe?g|svg|webp|gif|vtt|mp4|webm))["'`]""", sans_donnees))):
            f = self.cible(dossier, m)
            if not f or m in table or m in alias:
                continue
            jumeau = {".ogg": ".mp3", ".webm": ".mp4"}.get(f.suffix.lower())
            if jumeau and f.with_suffix(jumeau).is_file():               # un seul format dans le fichier : MP3, MP4
                alias[m] = m[:-len(f.suffix)] + jumeau
                if alias[m] not in table:
                    table[alias[m]] = self.uri(f.with_suffix(jumeau))
                continue
            table[m] = self.uri(f)
        # une page que le script pose dans un cadre (« Images/labo_x.html?pilote ») : emballée, avec ses paramètres
        for chemin, requete in set(re.findall(r"""["'`]((?:[\w.-]+/)+[\w.-]+\.html)(\?[^"'`\s<>#]*)?["'`]""", sans_donnees)):
            f = self.cible(dossier, chemin)
            if f and dossier in f.parents and f.parent != dossier and (chemin + requete) not in table:
                table[chemin + requete] = self.sous_page(f, requete)
        cale = ("<script>/* fichier autonome (source : _outils/fichier_autonome/) : ce qu'un lien fait télécharger, et les sons et images dont un script construit le nom */\n"
                "window.__FAL=" + json.dumps(self.liens, separators=(",", ":")) + ";\n"
                # au clic, le lien reprend son fichier — même si un script de la page a réécrit son adresse entre-temps (un bouton
                # QCM dont la cible change selon le travail fait : l'ancre « #depart=… » ne suit pas, le QCM s'ouvre à son début)
                "document.addEventListener('click',function(e){var a=e.target&&e.target.closest&&e.target.closest('a[data-fa-lien]');if(a){var u=window.__FAL[a.getAttribute('data-fa-lien')];if(u&&a.getAttribute('href')!==u)a.setAttribute('href',u)}},true);\n"
                "window.__FA=" + json.dumps(table, separators=(",", ":")) + ";\n"
                "(function(){var T=window.__FA,A=" + json.dumps(alias, separators=(",", ":")) + ";"
                "function r(u){if(typeof u!=='string'||u.slice(0,5)==='data:')return u;var k=u.replace(/^\\.\\//,'');try{k=decodeURI(k)}catch(e){}"
                "if(A[k])k=A[k];return T[k]||T[k.split('?')[0]]||u}"
                "[window.HTMLMediaElement,window.HTMLImageElement,window.HTMLSourceElement,window.HTMLIFrameElement].forEach(function(C){if(!C)return;"
                "var d=Object.getOwnPropertyDescriptor(C.prototype,'src');if(d&&d.set)Object.defineProperty(C.prototype,'src',{configurable:true,enumerable:d.enumerable,get:d.get,set:function(v){d.set.call(this,r(v))}})});"
                "var sa=Element.prototype.setAttribute;Element.prototype.setAttribute=function(n,v){return sa.call(this,n,(n==='src'||n==='poster')?r(v):v)};"
                # l'affiche d'un film (`film.poster = …`) et les sources écrites en HTML (`film.innerHTML = '<source src=…>'`)
                "var dp=window.HTMLVideoElement&&Object.getOwnPropertyDescriptor(HTMLVideoElement.prototype,'poster');if(dp&&dp.set)Object.defineProperty(HTMLVideoElement.prototype,'poster',{configurable:true,enumerable:dp.enumerable,get:dp.get,set:function(v){dp.set.call(this,r(v))}});"
                "function h(t){return typeof t==='string'&&/(?:src|poster)\\s*=/.test(t)?t.replace(/\\b(src|poster)\\s*=\\s*([\"'])([^\"']+)\\2/g,function(m,a,q,u){return a+'='+q+r(u)+q}):t}"
                "var di=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');if(di&&di.set)Object.defineProperty(Element.prototype,'innerHTML',{configurable:true,enumerable:di.enumerable,get:di.get,set:function(v){di.set.call(this,h(v))}});"
                "var ia=Element.prototype.insertAdjacentHTML;Element.prototype.insertAdjacentHTML=function(o,t){return ia.call(this,o,h(t))};"
                "var Au=window.Audio;if(Au){window.Audio=function(u){return arguments.length?new Au(r(u)):new Au()};window.Audio.prototype=Au.prototype}"
                "})();</script>\n")
        return h.replace("</head>", cale + "</head>", 1) if "</head>" in h else cale + h


BANDEAU = ('<p class="saved-note fa-bandeau" data-fichier-autonome="1">📦 <b>Version autonome</b> : ce fichier marche sans Internet.'
           '<br>Les liens vers le site, Vittascience et Pix demandent Internet. Un lien ⬇ télécharge un fichier, à ouvrir ensuite.</p>')


def emballer(page, sortie=SORTIE, nom=None, avec=()):
    page = Path(page).resolve()
    if not page.is_file() or RACINE not in page.parents:
        print("⛔ page introuvable, ou hors du dépôt :", page)
        return 2, None
    e = Emballeur(avec)
    h = e.page(page)
    h, n = re.subn(r'(<main\b[^>]*>)', lambda m: m.group(1) + BANDEAU, h, count=1)
    if not n:
        h = re.sub(r"(<body\b[^>]*>)", lambda m: m.group(1) + BANDEAU, h, count=1)
    sortie = Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    cible = sortie / (nom or (page.stem + "_AUTONOME.html"))
    cible.write_bytes(h.encode("utf-8"))        # en octets : en mode texte, Windows écrirait des fins de ligne CRLF, et le fichier différerait d'un poste à l'autre
    medias = sum(e.poids.values())
    print(f"✔ {cible.name} — {cible.stat().st_size/1e6:.1f} Mo · {len(e.poids)} fichier(s) emballé(s) ({medias/1e6:.1f} Mo avant codage)"
          + (f" · pages jointes : {', '.join(e.pages[1:])}" if len(e.pages) > 1 else ""))
    for r in sorted(set(e.restes)):
        print("   ⚠ chemin relatif laissé tel quel (fichier introuvable) :", r)
    return (1 if e.restes else 0), cible


def sequences():
    return sorted(p for p in RACINE.glob("theme-*/**/sequence*.html")
                  if "_archive" not in p.as_posix() and "_generation" not in p.as_posix() and "/Archives/" not in p.as_posix())


def niveau(page):
    """Le niveau d'une séquence, d'après son dossier (…/5e/5e_C4.1/…), sinon d'après son nom ; « tous niveaux » à défaut."""
    page = Path(page).resolve()
    for morceau in page.parts:
        if morceau in ("5e", "4e", "3e"):
            return morceau
    m = re.search(r"(?:^|[_-])(5e|4e|3e)(?:[_.-]|$)", page.name)
    return m.group(1) if m else "tous niveaux"


def empreinte(fichiers):
    """Empreinte d'un lot de fichiers, indépendante de leur ordre et de leurs dossiers : deux lots de même empreinte sont
    les mêmes fichiers, à l'octet près. Elle sert à dire qu'un lot refabriqué ailleurs (le poste de Pascal, sous Windows)
    est bien celui que le banc a ouvert ici."""
    sommes = sorted(hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in fichiers)
    return hashlib.sha256("".join(sommes).encode("ascii")).hexdigest()[:16]


def main():
    if hasattr(sys.stdout, "reconfigure"):      # console Windows (cp1252) : « ✔ » y ferait tomber l'outil
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cli = argparse.ArgumentParser(description="Une page du site dans un seul fichier HTML, sans Internet ni dossier.")
    cli.add_argument("pages", nargs="*")
    cli.add_argument("--tout", action="store_true", help="toutes les séquences du site")
    cli.add_argument("--sortie", default=str(SORTIE))
    cli.add_argument("--nom", help="nom du fichier produit (une seule page)")
    cli.add_argument("--avec", action="append", default=[], help="page du même dossier à joindre en téléchargement (répétable)")
    cli.add_argument("--par-niveau", action="store_true", help="range les fichiers dans 5e/, 4e/, 3e/, d'après le dossier de chaque séquence")
    a = cli.parse_args()
    pages = [Path(p) for p in a.pages] or (sequences() if a.tout else [])
    if not pages:
        cli.print_help()
        return 2
    pire, faits = 0, []
    for p in pages:
        code, cible = emballer(p, Path(a.sortie) / niveau(p) if a.par_niveau else a.sortie, a.nom if len(pages) == 1 else None, a.avec)
        pire = max(pire, code)
        if cible:
            faits.append(cible)
    if len(faits) > 1:
        print(f"{len(faits)} fichier(s) · {sum(f.stat().st_size for f in faits) / 1e6:.0f} Mo · empreinte du lot : {empreinte(faits)}")
    return pire


if __name__ == "__main__":
    sys.exit(main())
