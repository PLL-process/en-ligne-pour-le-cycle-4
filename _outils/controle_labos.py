#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Labos et compléments repliés : à leur place, annoncés, et qui répondent (audit du 19/12/2026, 5e_C4.1).

    python3 _outils/controle_labos.py                    # lecture des pages (rapide) : L1, L2
    python3 _outils/controle_labos.py --navigateur       # + Chromium, volets ouverts, à 390 px : L3 (quelques minutes)
    python3 _outils/controle_labos.py <page.html> …      # ces pages seulement

Né d'un labo ajouté à une séquence dont le banc disait 71/71 : ses blocs étaient AU-DESSUS du titre de chaque séance, rien
ne disait qu'ils étaient facultatifs, et son bouton « Vérifier » écrivait sa réponse dans un élément masqué.

  L1  une séance s'ouvre sur ses activités : dans un panneau de séance, rien d'interactif (volet, champ, bouton) ne
      précède le premier titre de la séance. Un labo, un complément, un bonus viennent APRÈS (clés n°306 et n°369).
  L2  un labo dit qu'il est facultatif et combien de temps il prend : le titre d'un volet dont le nom commence par « Labo… »
      ou « Laboratoire… » (ou de classe `sc-lab`, `labo`) contient « facultatif » et une durée en minutes. Un labo SimuLab
      posé DANS une activité (skill `labo-simulab`) n'est pas un complément : il n'est pas concerné.
  L3  (navigateur) un bouton qui vérifie répond à l'écran : après un clic sur un bouton « Vérifier », « Valider », « Tester »
      d'un volet replié au chargement, si un élément a reçu un message, cet élément est visible. Un message écrit dans
      un élément masqué est un bouton muet (la classe `.feedback` des séquences reste masquée sans `.show`).

Le contraste des volets dépliés n'est PAS mesuré ici : c'est le travail de `controle_page_ouverte.mjs --axe` (n°361), qui
ouvre la page et lance axe-core — il aurait vu les cinq titres sombres sur fond sombre de ce labo. Les deux se jouent ensemble.

CE QUE CE CONTRÔLE NE VOIT PAS : si le labo est au niveau de l'élève (mots, nombre de réglages : skill
`labo-a-hauteur-d-eleve`), la justesse de son modèle, la durée réelle en classe (la durée affichée est une estimation tant
qu'elle n'est pas mesurée), ni un bouton dont le libellé ne dit pas qu'il vérifie.

CODES DE SORTIE (n°299) : 0 aucun écart · 1 au moins un écart · 2 aucune page lue, ou Playwright absent avec --navigateur.
"""
import argparse
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
VIDES = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
NOM_LABO = re.compile(r"^\W*(?:labo|laboratoire)\b", re.I)      # le titre COMMENCE par « Labo… » (« au labo », « défi laboratoire » n'en sont pas)
CLASSE_LABO = re.compile(r"(?:^|\s)(?:sc-lab|labo)(?:\s|$)")
INTERACTIF = {"details", "input", "select", "textarea", "button"}


def sequences(departs):
    vus = []
    for d in departs:
        d = Path(d)
        if d.is_file():
            vus.append(d.resolve())
            continue
        for p in sorted(d.glob("**/sequence*.html")):
            s = p.as_posix()
            if "_archive" in s or "_generation" in s or "/Archives/" in s or "_sortie" in s or "node_modules" in s:
                continue
            vus.append(p.resolve())
    return vus


class Lecteur(HTMLParser):
    """Relève, par panneau de séance, ce qui précède le premier titre ; et les volets qui se nomment « labo »."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile = []            # [balise, classes]
        self.panneau = None       # {"id", "profondeur", "titre_vu", "avant": []}
        self.l1 = []
        self.labos = []           # {"ligne", "titre", "classe"}
        self.resume = None        # volet « labo » dont on lit le <summary>
        self.dans_resume = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "")
        if tag not in VIDES:
            self.pile.append([tag, classes])
        if "seance-panel" in classes.split():
            self.panneau = {"id": a.get("id", "?"), "profondeur": len(self.pile), "titre_vu": False, "avant": []}
            return
        P = self.panneau
        if P and not P["titre_vu"]:
            if tag in ("h2", "h3"):
                P["titre_vu"] = True
            elif tag in INTERACTIF and a.get("type") != "hidden" and "epingle" not in classes:
                nom = tag + (("." + classes.split()[0]) if classes.split() else "") + (("#" + a["id"]) if a.get("id") else "")
                if len(P["avant"]) < 4:
                    P["avant"].append((self.getpos()[0], nom))
        if tag == "details":
            self.resume = {"ligne": self.getpos()[0], "titre": "", "classe": classes, "lu": False}
        elif tag == "summary" and self.resume and not self.resume["lu"]:
            self.dans_resume = len(self.pile)

    def handle_endtag(self, tag):
        if tag in VIDES:
            return
        if tag == "summary" and self.dans_resume:
            self.dans_resume = 0
            r = self.resume
            r["lu"] = True
            if CLASSE_LABO.search(r["classe"]) or NOM_LABO.search(r["titre"].strip()):
                self.labos.append(r)
        while self.pile and self.pile[-1][0] != tag:
            self.pile.pop()
        if self.pile:
            self.pile.pop()
        P = self.panneau
        if P and len(self.pile) < P["profondeur"]:
            if P["avant"]:
                self.l1.append((P["id"], P["avant"]))
            self.panneau = None

    def handle_data(self, data):
        if self.dans_resume and self.resume is not None:
            self.resume["titre"] += data


def lire(page):
    src = page.read_text(encoding="utf-8", errors="replace")
    L = Lecteur()
    L.feed(src)
    ecarts = []
    for sid, avant in L.l1:
        ecarts.append(("L1", f"séance « {sid} » : {len(avant)} élément(s) interactif(s) avant le titre de la séance — "
                             + ", ".join(f"{n} (l. {l})" for l, n in avant)))
    for r in L.labos:
        titre = " ".join(r["titre"].split())
        manque = [m for m, ok in (("« facultatif »", re.search(r"facultati", titre, re.I)), ("une durée en minutes", re.search(r"\d+\s*min", titre))) if not ok]
        if manque:
            ecarts.append(("L2", f"labo « {titre[:60]} » (l. {r['ligne']}) n'annonce pas " + " ni ".join(manque)))
    return ecarts, len(L.labos)


NAVIGATEUR = r"""async()=>{
  const att=ms=>new Promise(z=>setTimeout(z,ms));
  // les volets repliés AU CHARGEMENT : ceux qu'on ne voit pas tant qu'on ne les ouvre pas
  const replies=[...document.querySelectorAll('details:not([open])')].filter(d=>!d.closest('.epingle,[hidden],nav'));
  document.querySelectorAll('.seance-panel').forEach(p=>p.classList.add('active'));
  replies.forEach(d=>d.open=true); await att(250);
  // un bouton qui vérifie, dans un complément replié : son message doit se voir
  const l3=[]; const boutons=replies.flatMap(d=>[...d.querySelectorAll('button')]).filter(b=>b.offsetParent&&!b.disabled&&/^\W*(v[ée]rifier|valider|tester)\b/i.test(b.textContent.trim())&&!b.closest('[inert]')).slice(0,40);
  for(const b of boutons){
    const zone=b.closest('details')||document.body, avant=new Map([...zone.querySelectorAll('*')].map(e=>[e,e.childElementCount?null:e.textContent]));
    try{ b.click() }catch(e){ continue } await att(120);
    for(const [e,t] of avant){ if(t===null||!e.isConnected) continue; const n=e.textContent;
      if(n!==t&&n.trim().length>3&&!e.closest('svg,[inert]')){ const s=getComputedStyle(e),b2=e.getBoundingClientRect();
        if(s.display==='none'||s.visibility==='hidden'||b2.height<2){ let cache=e; while(cache&&getComputedStyle(cache).display!=='none') cache=cache.parentElement;
          l3.push('« '+b.textContent.trim().slice(0,28)+' » écrit « '+n.trim().slice(0,40)+' » dans <'+e.tagName.toLowerCase()+(e.className?'.'+String(e.className).split(' ')[0]:'')+'> masqué'); } } }
  }
  return {replies:replies.length, l3:[...new Set(l3)], boutons:boutons.length}}"""


def main():
    cli = argparse.ArgumentParser(description="Labos et compléments repliés : à leur place, annoncés, et qui répondent.")
    cli.add_argument("pages", nargs="*")
    cli.add_argument("--navigateur", action="store_true", help="ouvre chaque page dans Chromium, volets dépliés (L3)")
    cli.add_argument("--detail", action="store_true", help="liste chaque écart (sinon : six par page)")
    a = cli.parse_args()
    pages = sequences(a.pages or [RACINE])
    if not pages:
        print("⛔ EN PANNE — aucune page de séquence lue. Ce contrôle n'a RIEN vérifié (règle d'or n°299).")
        return 2
    total = {"L1": 0, "L2": 0, "L3": 0}
    en_ecart, labos, replies, boutons = 0, 0, 0, 0
    nav = pw = None
    if a.navigateur:
        try:
            from playwright.sync_api import sync_playwright
            pw = sync_playwright().start()
            nav = pw.chromium.launch()
        except Exception as e:
            print("⛔ EN PANNE — Playwright (Python) introuvable :", e)
            return 2
    for page in pages:
        ecarts, n = lire(page)
        labos += n
        if nav:
            ctx = nav.new_context(viewport={"width": 390, "height": 844}, locale="fr-FR", has_touch=True, is_mobile=True)
            ctx.set_offline(True)
            pg = ctx.new_page()
            try:
                pg.goto(page.as_uri(), wait_until="load", timeout=120000)
                pg.wait_for_timeout(500)
                r = pg.evaluate(NAVIGATEUR)
                replies += r["replies"]
                boutons += r["boutons"]
                ecarts += [("L3", "bouton muet : " + x) for x in r["l3"]]
            except Exception as e:
                ecarts.append(("L3", "la page n'a pas pu être jouée dans le navigateur : " + str(e)[:120]))
            ctx.close()
        if ecarts:
            en_ecart += 1
            try:
                nom = page.relative_to(RACINE).as_posix()
            except ValueError:
                nom = str(page)
            print("── " + nom)
            for i, (code, msg) in enumerate(ecarts):
                total[code] += 1
                if a.detail or i < 6:
                    print(f"   ✘ {code} {msg}")
            if not a.detail and len(ecarts) > 6:
                print(f"   … et {len(ecarts) - 6} autre(s) (--detail)")
    if nav:
        nav.close()
        pw.stop()
    print(f"{len(pages)} page(s) de séquence lues · {labos} labo(s) nommé(s)" + (f" · {replies} volet(s) repliés ouverts dans Chromium à 390 px, {boutons} bouton(s) qui vérifient cliqués" if a.navigateur else "")
          + f" · L1 {total['L1']} · L2 {total['L2']}" + (f" · L3 {total['L3']}" if a.navigateur else " · L3 non joué (--navigateur)"))
    if en_ecart:
        print(f"✘ {en_ecart} page(s) en écart")
        return 1
    print("✅ chaque séance s'ouvre sur ses activités ; chaque labo annonce « facultatif » et sa durée"
          + (" ; les boutons qui vérifient, dans les volets, répondent à l'écran" if a.navigateur else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
