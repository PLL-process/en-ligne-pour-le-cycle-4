#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc du fichier autonome — il OUVRE le fichier comme le fera l'élève : seul, dans un dossier vide, réseau coupé (19/12/2026).

    python3 _outils/fichier_autonome/banc.py <fichier_AUTONOME.html> …
    python3 _outils/fichier_autonome/banc.py --dossier _sortie/fichier_autonome      # tous les fichiers du dossier
    … --source <page du dépôt>      # compare aussi le texte du fichier à celui de la page (un seul fichier)

Pour chaque fichier, à 390 px (téléphone tactile) puis à 1 280 px, dans Chromium :
  1. il s'ouvre sans erreur JavaScript ;
  2. il n'appelle rien : ni Internet, ni un fichier voisin (un fichier voisin manquant, c'est un chemin relatif oublié) ;
  3. chaque onglet de séance ouvert et chaque volet déplié, toutes les images affichées ont leurs pixels ;
  4. le premier bouton 🔊 visible lance un son qui se charge ; le premier film se charge ; la vue 3D, s'il y en a une, s'allume ;
  5. chaque lien de téléchargement donne un fichier nommé, avec son extension, non vide ;
  6. la page ne défile pas de côté.
CE QU'IL NE VOIT PAS : Firefox, Safari, un vrai téléphone, une vraie tablette ; le son lui-même (il se charge, personne ne
l'écoute) ; les films et les sons qu'une animation ne charge qu'à l'une de ses étapes (l'emballage les prend par leur nom,
le banc ne déroule pas les animations) ; les liens vers le site et les outils en ligne (ils demandent Internet, c'est annoncé en tête du fichier).

CODES DE SORTIE (n°299) : 0 tout passe · 1 un fichier a un défaut · 2 le banc n'a pas pu tourner.
"""
import argparse
import html
import re
import shutil
import sys
import tempfile
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except Exception as e:  # pragma: no cover
    print("⛔ EN PANNE — Playwright (Python) introuvable :", e)
    sys.exit(2)

OUVRIR = """async()=>{
  const att=ms=>new Promise(z=>setTimeout(z,ms));
  // un onglet qui est un LIEN vers une autre page (séquence en plusieurs pages) ne se clique pas : il quitterait le fichier
  const onglets=[...document.querySelectorAll('.seance-tab')].filter(o=>o.tagName!=='A'||!o.getAttribute('href')||o.getAttribute('href').charAt(0)==='#');
  const voir=async()=>{document.querySelectorAll('details').forEach(d=>{if(!d.closest('[hidden]'))d.open=true});
    for(const im of document.querySelectorAll('img')){ if(im.offsetParent){ im.loading='eager'; } }
    await att(350)};
  const cassees=new Set(); let images=0;
  const releve=()=>{for(const im of document.querySelectorAll('img')){ if(!im.offsetParent) continue; images++; if(!im.complete||!im.naturalWidth) cassees.add((im.alt||im.className||'image').slice(0,50)+' ← '+(im.currentSrc||im.getAttribute('src')||'').slice(0,60)) }};
  await voir(); releve();
  for(const o of onglets){ o.click(); await att(200); await voir(); releve(); }
  if(onglets[0]) onglets[0].click();
  return {onglets:onglets.length, images, cassees:[...cassees], deborde:document.documentElement.scrollWidth-innerWidth}}"""

MEDIAS = """async()=>{
  const att=ms=>new Promise(z=>setTimeout(z,ms)), r={};
  // le premier 🔊 visible : on relève ce que la page donne à lire (window.__joues, posé avant le chargement)
  const b=[...document.querySelectorAll('button.voix-consigne')].find(x=>x.offsetParent);
  if(b){ window.__joues.length=0; b.click(); await att(1200);
    const tous=[...new Set(window.__joues)], adr=a=>(a.currentSrc||a.src||'');
    r.voix={boutons:document.querySelectorAll('button.voix-consigne').length, lecteurs:tous.length,
            charges:tous.filter(a=>adr(a).startsWith('data:')&&!a.error&&a.readyState>=1).length,
            erreurs:tous.filter(a=>a.error||(adr(a)&&!adr(a).startsWith('data:'))).map(a=>adr(a).slice(0,70)+(a.error?' (erreur '+a.error.code+')':''))};
    b.click(); }
  // un film que la page nomme dans sa balise ; celui qu'une animation ne pose qu'à une étape n'est pas joué ici
  const v=[...document.querySelectorAll('video')].find(x=>x.getAttribute('src')||x.querySelector('source[src]'));
  if(v){ let e=v; while(e){ if(e.tagName==='DETAILS') e.open=true; e=e.parentElement }
    const p=v.closest('.seance-panel'); if(p){const t=document.querySelector('.seance-tab[data-panel="'+p.id+'"]'); if(t) t.click()}
    v.preload='auto'; v.load(); for(let i=0;i<25&&v.readyState<2&&!v.error;i++) await att(200);
    r.film={pret:v.readyState, erreur:v.error?v.error.code:null, source:(v.currentSrc||'').slice(0,22), pistes:[...v.querySelectorAll('track')].map(t=>(t.getAttribute('src')||'').slice(0,14))}; }
  const f=document.querySelector('figure.o3d');
  if(f){ let e=f; while(e){ if(e.tagName==='DETAILS') e.open=true; e=e.parentElement }
    const p=f.closest('.seance-panel'); if(p){const t=document.querySelector('.seance-tab[data-panel="'+p.id+'"]'); if(t) t.click()}
    const bt=[...(f.parentElement||f).querySelectorAll('button')].find(x=>/3D/i.test(x.textContent)); if(bt){ bt.click(); await att(3500) }
    r.vue3d={bouton:!!bt, toile:!!(f.parentElement||f).querySelector('canvas')}; }
  return r}"""


def texte_visible(source):
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", source, flags=re.S | re.I)
    t = re.sub(r"data:[a-z]+/[a-z0-9.+;=-]+,[A-Za-z0-9+/=]+", "", t)
    return [x.strip() for x in html.unescape(re.sub(r"<[^>]+>", "\n", t)).split("\n") if x.strip()]


def jouer(nav, fichier, source=None):
    defauts = []
    travail = Path(tempfile.mkdtemp(prefix="fichier_autonome_"))        # un dossier vide : rien à côté du fichier
    seul = travail / fichier.name
    shutil.copy2(fichier, seul)
    try:
        for largeur in (390, 1280):
            ctx = nav.new_context(viewport={"width": largeur, "height": 844 if largeur < 600 else 900}, locale="fr-FR",
                                  has_touch=largeur < 600, is_mobile=largeur < 600, accept_downloads=True)
            ctx.set_offline(True)
            pg = ctx.new_page()
            erreurs, appels = [], []
            pg.add_init_script("window.__joues=[];(function(){var P=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.__joues.push(this);var x=P.apply(this,arguments);if(x&&x.catch)x.catch(function(){});return x}})();")
            pg.on("pageerror", lambda e: erreurs.append(str(e)[:160]))
            pg.on("request", lambda r: appels.append(r.url[:110]) if (r.url.startswith("http") or (r.url.startswith("file:") and Path(r.url[7:].split("?")[0].split("#")[0]).name != seul.name)) else None)
            pg.goto(seul.as_uri(), wait_until="load", timeout=180000)
            pg.wait_for_timeout(700)
            o = pg.evaluate(OUVRIR)
            m = pg.evaluate(MEDIAS)
            pg.wait_for_timeout(300)
            if erreurs:
                defauts.append(f"{largeur} px · erreur JavaScript : {erreurs[0]}")
            if appels:
                defauts.append(f"{largeur} px · {len(appels)} appel(s) hors du fichier, dont : {appels[0]}")
            if o["cassees"]:
                defauts.append(f"{largeur} px · {len(o['cassees'])} image(s) sans pixels, dont : {o['cassees'][0]}")
            if o["deborde"] > 0:
                defauts.append(f"{largeur} px · la page défile de côté ({o['deborde']} px)")
            v = m.get("voix")
            if v and (v["erreurs"] or not v["charges"] or not v["lecteurs"]):
                defauts.append(f"{largeur} px · le 🔊 ne charge pas son son : {str(v)[:160]}")
            f = m.get("film")
            if f and (f["erreur"] or f["pret"] < 2 or not f["source"].startswith("data:")):
                defauts.append(f"{largeur} px · le film ne se charge pas : {f}")
            d3 = m.get("vue3d")
            if d3 and d3["bouton"] and not d3["toile"]:
                defauts.append(f"{largeur} px · la vue 3D ne s'allume pas")
            if largeur == 1280:
                liens = pg.evaluate("[...document.querySelectorAll('a[download]')].map((a,i)=>({i, nom:a.getAttribute('download'), texte:a.textContent.trim().slice(0,40)}))")
                vus = set()
                for lien in liens:
                    if lien["nom"] in vus:
                        continue
                    vus.add(lien["nom"])
                    try:
                        with pg.expect_download(timeout=8000) as dl:
                            pg.evaluate("i=>document.querySelectorAll('a[download]')[i].click()", lien["i"])
                        nom = dl.value.suggested_filename
                        taille = Path(dl.value.path()).stat().st_size
                        if "." not in nom or taille < 20:
                            defauts.append(f"téléchargement « {lien['texte']} » : fichier « {nom} », {taille} octets")
                    except Exception as e:
                        defauts.append(f"téléchargement « {lien['texte']} » : rien ne vient ({str(e)[:60]})")
                resume = f"{o['onglets']} onglet(s), {o['images']} image(s) vues, {len(vus)} téléchargement(s), " \
                         f"voix {'✔' if v else '—'}, film {'✔' if f else '—'}, 3D {'✔' if d3 else '—'}"
            ctx.close()
        if source:
            a, b = texte_visible(Path(source).read_text(encoding="utf-8")), texte_visible(seul.read_text(encoding="utf-8"))
            manque = [x for x in a if x not in set(b)]
            # ce que l'emballage change exprès : le bandeau, la flèche des téléchargements
            manque = [x for x in manque if not any(x == y.lstrip("⬇ ").strip() for y in b)]
            if len(manque) > 3:
                defauts.append(f"{len(manque)} ligne(s) de texte de la page manquent dans le fichier, dont : {manque[0][:80]}")
    finally:
        shutil.rmtree(travail, ignore_errors=True)
    return defauts, resume


def main():
    if hasattr(sys.stdout, "reconfigure"):      # console Windows (cp1252) : « ✅ » y ferait tomber le banc
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cli = argparse.ArgumentParser(description="Ouvre un fichier autonome seul, réseau coupé, et dit ce qui ne marche pas.")
    cli.add_argument("fichiers", nargs="*")
    cli.add_argument("--dossier")
    cli.add_argument("--source", help="la page du dépôt dont vient le fichier (un seul fichier)")
    a = cli.parse_args()
    fichiers = [Path(f) for f in a.fichiers]
    if a.dossier:
        fichiers += sorted(Path(a.dossier).glob("*.html"))
    fichiers = [f.resolve() for f in fichiers]
    if not fichiers or any(not f.is_file() for f in fichiers):
        print("⛔ EN PANNE — aucun fichier à ouvrir, ou fichier introuvable. Ce banc n'a RIEN vérifié (n°299).")
        return 2
    pire = 0
    with sync_playwright() as p:
        nav = p.chromium.launch()
        for f in fichiers:
            try:
                defauts, resume = jouer(nav, f, a.source if len(fichiers) == 1 else None)
            except Exception as e:
                defauts, resume = [f"le banc s'est arrêté : {str(e)[:160]}"], ""
            if defauts:
                pire = 1
                print(f"❌ {f.name} ({f.stat().st_size/1e6:.1f} Mo)")
                for d in defauts:
                    print("     · " + d)
            else:
                print(f"✅ {f.name} ({f.stat().st_size/1e6:.1f} Mo) — {resume}")
        nav.close()
    print(("✅ " if not pire else "❌ ") + f"{len(fichiers)} fichier(s) ouvert(s) seul(s), réseau coupé, à 390 et 1 280 px")
    return pire


if __name__ == "__main__":
    sys.exit(main())
