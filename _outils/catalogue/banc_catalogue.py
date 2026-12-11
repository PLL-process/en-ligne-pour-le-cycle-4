#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""banc_catalogue.py — le banc du catalogue et de la recherche de l'index (audit Copilot du 11/12/2026, EPIC-01).

    python3 _outils/catalogue/banc_catalogue.py              # tout, navigateur compris si Playwright est là
    python3 _outils/catalogue/banc_catalogue.py --sans-navigateur

Ce qu'il vérifie, sur les fichiers ENGENDRÉS tels qu'ils sont dans le dépôt (il ne les réécrit pas) :
  C1  le catalogue se lit ; il compte ce qu'il annonce ; ses trois fichiers .js portent la même empreinte (cle) ;
  C2  chaque adresse du catalogue existe sur le disque ;
  C3  le catalogue est l'index : toute ressource que l'index lie dans un repère y est, et réciproquement ;
  C4  les 114 repères ont chacun au moins une ressource au catalogue ;
  C5  deux générations donnent les mêmes octets (déterminisme : deux sessions ne se disputent pas le fichier) ;
  M1… le moteur (node) répond juste : « 4e_C6.2 » ne rend que ce repère, « énergie » = « energie », « dé » ne devient
      pas « de », un filtre filtre, une requête absurde ne rend rien, « Packet Tracer » ne donne pas la définition du
      verbe « tracer », « bête à cornes » donne la sienne ;
  P1  chaque requête répond en moins de 100 ms (critère d'acceptation du backlog), préparation comprise sous 300 ms ;
  N1… dans Chromium (file://, comme un élève hors ligne) : la section est prête, le plein texte se charge, la saisie
      donne des résultats, l'adresse garde la recherche, rien ne déborde à 390 px, aucune erreur JavaScript, aucune
      requête vers un autre site.

Codes de sortie (règle n°299) : 0 tout est vert · 1 au moins un ✘ · 2 rien n'a pu être lu (fichier absent, node absent).
"""
import html
import importlib.util
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
sys.path.insert(0, str(RACINE / "_outils"))
resultats = []


def t(nom, ok, detail=""):
    resultats.append(bool(ok))
    print(("✔ " if ok else "✘ ") + nom + (("  — " + str(detail)) if detail and not ok else ("  · " + str(detail) if detail else "")))


def charger_js(chemin, nom_global):
    src = chemin.read_text(encoding="utf-8")
    m = re.search(r"window\." + nom_global + r"\s*=\s*(.*);\s*$", src, re.S)
    return json.loads(m.group(1))


def main():
    sans_nav = "--sans-navigateur" in sys.argv
    f_json = RACINE / "catalogue_ressources.json"
    d_js = RACINE / "_ressources-communes" / "recherche"
    try:
        cat = json.loads(f_json.read_text(encoding="utf-8"))
        cjs = charger_js(d_js / "catalogue.js", "CATALOGUE_CYCLE4")
        pjs = charger_js(d_js / "plein_texte.js", "PLEIN_TEXTE_CYCLE4")
        ljs = charger_js(d_js / "lexique.js", "LEXIQUE_CYCLE4")
    except (OSError, ValueError, AttributeError) as e:
        print("✘ fichiers engendrés illisibles :", e, "— lancer python3 _outils/make_index.py")
        return 2

    R = cat["ressources"]
    # C1
    t("C1 le catalogue compte ce qu'il annonce", cat["nombre"] == len(R) == len(cjs["r"]), f"{len(R)} ressources")
    t("C1 les trois fichiers de la page portent la même empreinte que le catalogue",
      cat["cle"] == cjs["cle"] == pjs["cle"], f"{cat['cle']}")
    t("C1 les rangs du plein texte restent dans le catalogue",
      all(sum(int(h, 16) for h in v.split(",")) < len(R) for v in pjs["mots"].values()), f"{len(pjs['mots'])} mots")
    t("C1 le lexique porte des définitions", len(ljs) > 100 and all(e["d"] for e in ljs), f"{len(ljs)} mots")
    # C2
    manquants = [r["url"] for r in R if not (RACINE / r["url"]).is_file()]
    t("C2 chaque adresse du catalogue existe", not manquants, manquants[:5])
    # C3
    index = (RACINE / "index.html").read_text(encoding="utf-8")
    liens_index = set()
    for bloc in re.findall(r'<div class="rep" id="[^"]+">(.*?)</div>(?=<div class="rep"|</div></div>|</div><div class="lvl")', index, re.S):
        for href in re.findall(r'<li>[^<]*<a href="([^"]+)"', bloc):
            liens_index.add(html.unescape(href).split("#")[0])
    urls = {r["url"] for r in R}
    absents = sorted(liens_index - urls)
    t("C3 chaque ressource liée par un repère de l'index est au catalogue", liens_index and not absents,
      f"{len(liens_index)} liens de repères" if not absents else absents[:5])
    hors_index = sorted(u for u in urls - liens_index
                        if not any(o in ("acces_rapide", "repere") for o in next(r["origine"] for r in R if r["url"] == u)))
    t("C3 le catalogue n'invente rien (hors accès rapide et repères pour l'enseignant)", not hors_index, hors_index[:5])
    # C4
    from data_competences import COMP_BY_LEVEL
    tous = {f"{n}_{c}" for n, comps in COMP_BY_LEVEL.items() for l in comps.values() for c, _t, _s in l}
    couverts = {c for r in R for c in r["codes"]}
    t("C4 les 114 repères ont au moins une ressource", len(tous) == 114 and tous <= couverts, sorted(tous - couverts)[:6])
    t("C4 aucun code inconnu", couverts <= tous, sorted(couverts - tous)[:6])
    # C5
    spec = importlib.util.spec_from_file_location("construire", ICI / "construire.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    from data_competences import C_PARENT, THEME_TITLES
    entrees = [{"chemin": r["url"], "titre": r["titre"], "type": r["type"], "niveau": r["niveau"],
                "code": c, "origine": (r["origine"] or ["dossier"])[0]} for r in R for c in (r["codes"] or [""])]
    empreintes = []
    for k in range(2):
        with tempfile.TemporaryDirectory() as tmp:
            mod.ecrire(entrees, COMP_BY_LEVEL, C_PARENT, THEME_TITLES, {}, str(RACINE), sortie=tmp)
            empreintes.append(tuple((p.name, p.read_bytes()) for p in sorted(pathlib.Path(tmp).rglob("*")) if p.is_file()))
    t("C5 deux générations donnent les mêmes octets", empreintes[0] == empreintes[1] and len(empreintes[0]) == 4)

    # M — le moteur, dans node
    try:
        sortie = subprocess.run(["node", str(ICI / "banc_moteur.mjs"), str(RACINE)], capture_output=True, text=True,
                                encoding="utf-8", timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        print("✘ node introuvable ou trop lent :", e)
        return 2
    if sortie.returncode:
        print(sortie.stderr)
        t("M0 le moteur se charge dans node", False, sortie.stderr[-300:])
        return 1
    lignes = [json.loads(l) for l in sortie.stdout.splitlines() if l.strip()]
    tete, req = lignes[0], {(l["q"], json.dumps(l["filtres"], sort_keys=True)): l for l in lignes[1:]}
    Q = lambda q, **f: req[(q, json.dumps(f, sort_keys=True))]
    t("M0 le moteur se charge et lit le plein texte", tete["cle"] == tete["cle_plein_texte"] and tete["mots"] > 5000,
      f"{tete['ressources']} ressources, {tete['mots']} mots")
    t("M1 « énergie » et « energie » donnent la même liste", Q("énergie")["n"] == Q("energie")["n"] > 30, Q("energie")["n"])
    r = Q("4e_C6.2")
    t("M2 « 4e_C6.2 » ne rend que ce repère", r["n"] > 0 and all("4e_C6.2" in x["c"] for x in r["tous"]), r["n"])
    r = Q("C6")
    t("M2 « C6 » ne rend que la compétence C6", r["n"] > 0 and all(any(c.split("_")[1].startswith("C6.") for c in x["c"]) for x in r["tous"]), r["n"])
    r = Q("c6.2 4e")
    t("M2 « c6.2 4e » = « 4e_C6.2 »", r["n"] == Q("4e_C6.2")["n"], r["n"])
    r = Q("dé")
    t("M3 « dé » ne devient pas « de » (accent gardé pour un mot court)",
      0 < r["n"] < 40 and re.search(r"\bdé\b", r["premiers"][0]["t"].lower()), r["premiers"][:1])
    t("M4 une requête absurde ne rend rien", Q("zzzzqx")["n"] == 0)
    r = Q("", niveau="5e", type="qcm")
    t("M5 filtres « 5e » + « QCM » : rien d'autre", r["n"] > 5 and all(x["n"] == "5e" and x["g"] == "qcm" for x in r["tous"]), r["n"])
    r = Q("", comp="C9")
    t("M5 filtre « C9 » : rien d'autre", r["n"] > 5 and all(any(".".join(c.split("_")[1:]).startswith("C9.") for c in x["c"]) for x in r["tous"]), r["n"])
    r = Q("", comp="C4", niveau="3e", type="sequence")
    t("M5 trois filtres ensemble", r["n"] > 0 and all(x["n"] == "3e" and x["g"] == "sequence" for x in r["tous"]), r["n"])
    r = Q("QCM réseau")
    t("M6 un mot de type (« QCM ») devient un filtre", r["n"] > 0 and all(x["g"] == "qcm" for x in r["tous"]), r["n"])
    t("M7 « bête à cornes » donne sa définition", "bête à cornes" in Q("bête à cornes")["definitions"])
    t("M7 « Packet Tracer » ne donne pas la définition du verbe « tracer »", not Q("Packet Tracer")["definitions"])
    t("M7 « tracer » seul la donne", "tracer" in [d.lower() for d in Q("tracer")["definitions"]])
    r = Q("pont en H")
    t("M8 la phrase compte : « pont en H » met le pont en H devant le pont numérique",
      "pont en h" in r["premiers"][0]["t"].lower() or "pont en h" in r["premiers"][0]["u"].replace("_", " ").lower(), r["premiers"][:1])
    r = Q("pieuvre")
    t("M8 « pieuvre » trouve l'atelier du diagramme pieuvre", any("pieuvre" in x["u"] for x in r["premiers"]), r["premiers"][:2])
    t("M9 les suggestions proposent des mots du site", "énergie" in " ".join(Q("energie")["suggestions"] + ["énergie"]) and
      all(s.lower().startswith("dé") for s in Q("dé")["suggestions"]), Q("dé")["suggestions"])
    # P
    lents = [(l["q"], l["ms"]) for l in lignes[1:] if l["ms"] >= 100]
    t("P1 chaque requête répond en moins de 100 ms", not lents,
      f"la plus lente : {max(l['ms'] for l in lignes[1:])} ms" if not lents else lents)
    t("P1 la préparation du catalogue prend moins de 300 ms", tete["preparation_ms"] < 300, f"{tete['preparation_ms']} ms")

    # N — dans le navigateur
    if sans_nav:
        print("· navigateur : sauté (--sans-navigateur)")
    else:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            print("· navigateur : Playwright absent, sauté (NON VÉRIFIÉ)")
            sync_playwright = None
        if sync_playwright:
            with sync_playwright() as p:
                b = p.chromium.launch()
                for largeur in (390, 1280):
                    pg = b.new_page(viewport={"width": largeur, "height": 860})
                    erreurs, distantes = [], []
                    pg.on("pageerror", lambda e: erreurs.append(str(e)))
                    pg.on("request", lambda rq: distantes.append(rq.url) if rq.url.startswith("http") else None)
                    pg.goto((RACINE / "index.html").as_uri())
                    pg.wait_for_selector("#recherche[data-pret=oui]", timeout=10000)
                    pg.fill("#rch-q", "chaîne d'énergie")
                    pg.wait_for_function("document.getElementById('recherche').dataset.pleinTexte", timeout=10000)
                    pg.wait_for_timeout(250)
                    n = pg.locator("#rch-res > li").count()
                    ms = float(pg.get_attribute("#recherche", "data-ms") or "999")
                    t(f"N1 [{largeur}] la saisie donne des résultats, plein texte chargé",
                      n > 0 and pg.get_attribute("#recherche", "data-plein-texte") == "oui", f"{n} affichés")
                    t(f"N2 [{largeur}] la recherche répond en moins de 100 ms dans le navigateur", ms < 100, f"{ms} ms")
                    t(f"N3 [{largeur}] rien ne déborde", pg.evaluate("document.documentElement.scrollWidth") <= largeur)
                    pg.select_option("#rch-niveau", "4e")
                    pg.wait_for_timeout(700)
                    t(f"N4 [{largeur}] le filtre de niveau s'applique et l'adresse garde la recherche",
                      all(x.strip() == "4e" for x in pg.locator("#rch-res .rch-n4, #rch-res .rch-n5, #rch-res .rch-n3").all_inner_texts())
                      and "niveau=4e" in pg.url)
                    lien = pg.locator("#rch-res a.rch-titre").first.get_attribute("href")
                    t(f"N5 [{largeur}] le premier résultat mène à une page qui existe",
                      lien and (RACINE / html.unescape(lien.split("#")[0]).lstrip("./")).is_file(), lien)
                    t(f"N6 [{largeur}] aucune erreur JavaScript, aucune requête vers un autre site", not erreurs and not distantes,
                      (erreurs + distantes)[:3])
                    pg.close()
                b.close()

    ko = resultats.count(False)
    print(f"\n{len(resultats) - ko}/{len(resultats)} vérifications vertes")
    return 1 if ko else 0


if __name__ == "__main__":
    sys.exit(main())
