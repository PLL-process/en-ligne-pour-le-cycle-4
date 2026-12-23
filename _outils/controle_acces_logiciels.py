#!/usr/bin/env python3
"""Complément clé n°394 — le bon outil, dès le premier geste.
Contrôle structurel des méthodes n°394 et scénarios CAO pour les outils web
connus. Ne vérifie ni connexion, ni disponibilité réseau, ni compte de classe.
Les logiciels installés et les autres consignes font l'objet d'une revue humaine.
"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import argparse
import json
import sys

WEB = {"vittascience", "draw.io", "onshape"}

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.append(dict(attrs))

def valid_url(tool, url):
    p = urlparse(url)
    if p.scheme != "https" or not p.hostname or p.username or p.password:
        return False
    if tool == "vittascience":
        return p.hostname in {"fr.vittascience.com", "en.vittascience.com"} and p.path.strip("/").split("/")[0] in {"arduino", "python", "cyberpi", "microbit", "stm32", "pico"}
    if tool == "draw.io":
        return p.hostname == "app.diagrams.net" and p.path in {"", "/"}
    if tool == "onshape":
        return p.hostname.endswith(".onshape.com") and (p.path.rstrip("/") == "/signin" or p.path.startswith("/documents"))
    return False

def conform(tool, action):
    parser = Links()
    parser.feed(action)
    return any(valid_url(tool, a.get("href", "")) and a.get("target") == "_blank" and "noopener" in a.get("rel", "").split() for a in parser.links)

def audit(root):
    web = []
    local = []
    for theme in sorted(root.glob("theme-*")):
        for p in sorted(theme.rglob("demonstrations_*.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            for m in d.get("methodes", []):
                t = m.get("logiciel", "").casefold()
                item = (str(p.relative_to(root)), m.get("id"), t)
                if t in WEB:
                    steps = m.get("etapes", [])
                    web.append((item, bool(steps) and conform(t, steps[0].get("fais", ""))))
                else:
                    local.append(item)
        for p in sorted(theme.rglob("scenarios/tp_*.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            t = d.get("logiciel", "").casefold()
            if t == "onshape":
                stages = d.get("paliers", [])
                steps = stages[0].get("etapes", []) if stages else []
                web.append(((str(p.relative_to(root)), "palier-1", t),
                            bool(steps) and conform(t, steps[0].get("action", ""))))
    return web, local

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--racine", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    web, local = audit(args.racine)
    if not web:
        print("Aucun accès web connu contrôlé : vérifier la racine.")
        return 2
    for (p, ident, outil), ok in web:
        print(("OK" if ok else "MANQUE") + f" | {outil} | {p} | {ident}")
    refus = sum(not ok for _, ok in web)
    print(f"{len(web)} premier(s) geste(s) web connu(s) · {refus} manque(s) ; {len(local)} méthode(s) hors périmètre automatique (revue humaine).")
    return int(bool(refus))

if __name__ == "__main__":
    sys.exit(main())
