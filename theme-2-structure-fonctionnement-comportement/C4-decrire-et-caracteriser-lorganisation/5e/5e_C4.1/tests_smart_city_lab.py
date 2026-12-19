#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc des labos « Martinique Smart City Lab » de la séquence du lampadaire (5e_C4.1–C4.8) — 19/12/2026.

    python3 tests_smart_city_lab.py            # la page du dossier
    python3 tests_smart_city_lab.py <page>     # une autre copie (le fichier autonome, par exemple)

Ce banc JOUE les labos dans Chromium, réseau coupé, à 390 px (téléphone tactile) et à 1 280 px. Il vérifie ce que l'audit
du 19/12/2026 a relevé et corrigé : les labos viennent APRÈS les activités de la séance, sont marqués « facultatif » avec
une durée, posent leurs questions en boutons radio (n°300), écrivent les unités en toutes lettres (n°312), se lisent
(contraste, taille des textes des dessins au téléphone), répondent quand on clique, et gardent le travail de l'élève.

CE QU'IL NE VOIT PAS : un vrai téléphone, Firefox et Safari, la justesse des modèles (bilan d'énergie, détection), la durée
réelle d'un labo en classe (les durées affichées sont des estimations), ni si un élève de 5e comprend les consignes.

CODES DE SORTIE (n°299) : 0 tout passe · 1 au moins un test échoue · 2 le banc n'a pas pu tourner (Playwright, page).
"""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ICI, "sequence_5e_C4.1-C4.8_lampadaire_intelligent.html")

try:
    from playwright.sync_api import sync_playwright
except Exception as e:  # pragma: no cover
    print("⛔ EN PANNE — Playwright (Python) introuvable :", e)
    sys.exit(2)
if not os.path.isfile(PAGE):
    print("⛔ EN PANNE — page introuvable :", PAGE)
    sys.exit(2)

RESULTATS = []


def test(nom, ok, detail=""):
    RESULTATS.append(bool(ok))
    print(("✅ " if ok else "❌ ") + f"{len(RESULTATS):02d} · {nom}" + (f" — {detail}" if detail and not ok else ""))


OUVRIR_TOUT = """()=>{document.querySelectorAll('.seance-panel').forEach(p=>p.classList.add('active'));
  document.querySelectorAll('#smartcity details,.sc-plus details').forEach(d=>d.open=true)}"""

CONTRASTE = """()=>{
  const lum=c=>{const m=c.match(/[\\d.]+/g).map(Number),f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(m[0])+0.7152*f(m[1])+0.0722*f(m[2])};
  const melange=(c,f)=>{const a=c.match(/[\\d.]+/g).map(Number),b=f.match(/[\\d.]+/g).map(Number),t=a.length>3?a[3]:1;return 'rgb('+[0,1,2].map(i=>Math.round(a[i]*t+b[i]*(1-t))).join(',')+')'};
  const fond=e=>{const pile=[];while(e){const b=getComputedStyle(e).backgroundColor,a=b.match(/[\\d.]+/g).map(Number);if(a.length<4||a[3]>0){pile.push(b);if(a.length<4||a[3]>=1)break}e=e.parentElement}
    let f='rgb(5,15,36)';for(const c of pile.reverse())f=melange(c,f);return f};
  const pires=[];
  document.querySelectorAll('#smartcity *, .sc-plus *').forEach(e=>{
    if(!e.offsetParent||e.closest('svg,canvas,table.refs')||e.matches('option,input,select,textarea')) return;
    const direct=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>1); if(!direct) return;
    const s=getComputedStyle(e); if(s.visibility==='hidden'||+s.opacity===0) return;
    const c=melange(s.color,fond(e)),f=fond(e),L1=lum(c),L2=lum(f),r=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    if(r<4.5) pires.push(r.toFixed(1)+' « '+e.textContent.trim().slice(0,30)+' »');
  });
  return pires}"""

# Les copies que l'épinglé du contexte (n°375, moteur commun du site) fait des dessins ne sont pas mesurées ici : ce sont des
# rappels réduits, que l'élève fait défiler ; le dessin lui-même, dans le labo, doit se lire.
TEXTES_DESSINS = """()=>[...document.querySelectorAll('#smartcity svg text, .sc-plus svg text')].filter(t=>t.textContent.trim()&&!t.closest('.epingle')&&t.closest('svg').getBoundingClientRect().width>0).map(t=>{
  const svg=t.closest('svg'),vb=svg.viewBox.baseVal,k=svg.getBoundingClientRect().width/(vb&&vb.width?vb.width:svg.getBoundingClientRect().width);
  return {t:t.textContent.trim().slice(0,24),px:Math.round(parseFloat(getComputedStyle(t).fontSize)*k*10)/10}}).filter(x=>x.px<13)"""


def page_neuve(nav, largeur, stockage=None):
    ctx = nav.new_context(viewport={"width": largeur, "height": 844 if largeur < 600 else 900}, locale="fr-FR",
                          has_touch=largeur < 600, is_mobile=largeur < 600, accept_downloads=True)
    ctx.set_offline(True)
    pg = ctx.new_page()
    pg.erreurs, pg.requetes = [], []
    pg.on("pageerror", lambda e: pg.erreurs.append(str(e)[:200]))
    pg.on("request", lambda r: pg.requetes.append(r.url[:100]) if r.url.startswith("http") else None)
    pg.goto("file://" + PAGE, wait_until="load", timeout=120000)
    pg.wait_for_timeout(600)
    if stockage:
        # Un état de départ se pose DANS la page, puis on recharge. Surtout pas par un script d'initialisation : lu pendant le
        # rechargement, le stockage local de Chromium se vide une fois sur cinq (mesuré le 19/12/2026) — un défaut du banc, que
        # l'élève ne rencontre pas, mais qui faisait échouer « après rechargement » au hasard.
        pg.evaluate("s=>{for(const k in s) localStorage.setItem(k,s[k])}", stockage)
        pg.wait_for_timeout(300)
        pg.reload(wait_until="load")
        pg.wait_for_timeout(600)
        pg.erreurs.clear()
        pg.requetes.clear()
    return ctx, pg


with sync_playwright() as p:
    nav = p.chromium.launch()

    # ───────────── 1. La structure : où sont les labos, ce qu'ils annoncent ─────────────
    ctx, pg = page_neuve(nav, 1280, {"smartcity-maint-v1": "0"})
    s = pg.evaluate("""()=>{const r={};
      r.premiers=[...document.querySelectorAll('.seance-panel')].map(p=>{const e=p.firstElementChild;return p.id+':'+e.tagName+'#'+e.id+'.'+e.className});
      r.labos=[...document.querySelectorAll('.sc-lab')].map(l=>{const plus=l.closest('.sc-plus'),pan=l.closest('.seance-panel');
        const seance=pan?pan.querySelector(':scope > section.card'):null;
        return {titre:l.querySelector('summary').textContent.trim(), dansPlus:!!plus, complement:!!(plus&&plus.classList.contains('approfondissement')),
          apres:!!(plus&&seance&&(seance.compareDocumentPosition(plus)&Node.DOCUMENT_POSITION_FOLLOWING)), ferme:!l.open}});
      const s6=document.getElementById('sc-plus-s6'), billet=document.getElementById('billetSortie');
      const bonus=[...document.querySelectorAll('#s6 > section.card')].find(x=>/Bonus/.test(x.querySelector('h2').textContent));
      r.s6=!!(s6&&billet&&bonus&&bonus.contains(s6)&&billet.nextElementSibling===bonus&&!s6.nextElementSibling);
      r.selects=[...document.querySelectorAll('#smartcity select, .sc-plus select')].filter(x=>!x.hasAttribute('data-interface')).map(x=>x.id||x.dataset.sc);
      r.radios=[...document.querySelectorAll('#smartcity .choix-radios, .sc-plus .choix-radios')].map(g=>(g.id||g.dataset.sc)+':'+g.querySelectorAll('input[type=radio]').length);
      return r}""")
    test("aucun labo avant le titre d'une séance : chaque séance s'ouvre sur ses activités",
         all(re.search(r":SECTION#(rp-act\d)?\.card", x) for x in s["premiers"]), str(s["premiers"]))
    test("les 8 labos sont dans un bloc « Pour aller plus loin », après les activités, repliés",
         len(s["labos"]) == 8 and all(l["dansPlus"] and l["complement"] and l["apres"] and l["ferme"] for l in s["labos"]), str(s["labos"])[:300])
    test("séance 6 : les labos sont rangés dans la carte Bonus, à la fin, et le billet de sortie reste juste avant le Bonus", s["s6"])
    test("chaque labo annonce « facultatif » et une durée",
         all(re.search(r"facultatif · environ \d+ min", l["titre"]) for l in s["labos"]), str([l["titre"] for l in s["labos"]]))
    test("n°300 : plus aucune question posée par une liste déroulante (les réglages portent data-interface)", not s["selects"], str(s["selects"]))
    test("n°300 : les quatre questions sont des groupes de boutons radio",
         sorted(s["radios"]) == sorted(["sc-route:3", "sc-flow-q:3", "type:3", "sc-m-cause:8"]), str(s["radios"]))
    pg.evaluate(OUVRIR_TOUT)
    pg.wait_for_timeout(300)
    texte = pg.evaluate("[document.getElementById('smartcity'),...document.querySelectorAll('.sc-plus')].map(e=>e.innerText).join('\\n')")
    interdits = [m for m in (r"\bMAC\b", r"\bDEL\b", r"\bJSON\b", r"\bPIR\b", r"P = U", r"\bAh\b", r"\d\s?A\b", r"\blx\b(?!\))", r"homologation", r"injectée",
                             r"décimale pointée", r"UTF", r"rendement", r"masque") if re.search(m, texte)]
    test("les mots et sigles d'adulte ont quitté les labos (MAC, JSON, P = U × I, Ah, rendement…)", not interdits, str(interdits))
    unites = [u for u, mot in (("(W)", "watts (W)"), ("(Wh)", "wattheures (Wh)"), ("(lx)", "lux (lx)"), ("(m)", "mètres (m)"), ("(s)", "secondes (s)"))
              if texte.count(u) != texte.count(mot)]
    test("n°312 : chaque unité est écrite en toutes lettres là où elle apparaît", not unites, str(unites))
    test("ouverture : aucune erreur JavaScript, aucun appel réseau", not pg.erreurs and not pg.requetes, str(pg.erreurs + pg.requetes)[:200])

    # ───────────── 2. Le parcours, le mode essentiel ─────────────
    r = pg.evaluate("""async()=>{const g=document.getElementById('sc-route'),o={};
      o.defaut=g.value; [...g.querySelectorAll('input')].find(i=>i.value==='essentiel').click(); await new Promise(z=>setTimeout(z,150));
      o.guide=g.value; o.masques=[...document.querySelectorAll('[data-sc-expert]')].every(x=>x.hidden); o.note=document.getElementById('sc-route-note').textContent;
      [...g.querySelectorAll('input')].find(i=>i.value==='standard').click(); await new Promise(z=>setTimeout(z,150));
      o.revenus=[...document.querySelectorAll('[data-sc-expert]')].every(x=>!x.hidden);
      document.getElementById('btnEssentiel').click(); await new Promise(z=>setTimeout(z,150));
      o.essentiel=[...document.querySelectorAll('.sc-plus')].every(x=>getComputedStyle(x).display==='none');
      document.getElementById('btnEssentiel').click(); return o}""")
    test("parcours : « Guidé » masque les réglages avancés et le labo expert, « Standard » les rend",
         r["defaut"] == "standard" and r["guide"] == "essentiel" and r["masques"] and r["revenus"] and "guidé" in r["note"], str(r))
    test("le « Mode essentiel » de la page masque les labos (un seul sens au mot « essentiel »)", r["essentiel"])

    # ───────────── 3. Chaque labo répond ─────────────
    r = pg.evaluate("""async()=>{const $=id=>document.getElementById(id),att=ms=>new Promise(z=>setTimeout(z,ms)),o={};
      $('sc-weather').value='.2'; $('sc-init').value='0'; $('sc-run').click(); await att(150);
      o.manque=$('sc-summary').textContent; o.courbes=$('sc-energyplot').querySelectorAll('polyline').length; o.lignes=$('sc-hourly').children.length;
      $('sc-pin').click(); $('sc-init').value='50'; $('sc-run').click(); await att(150); o.sans=$('sc-summary').textContent; o.compare=$('sc-compare').textContent;
      document.querySelector('[data-sc-scene=nightwalk]').click(); await att(150);
      o.flux=[...document.querySelectorAll('.sc-flows li')].map(l=>l.dataset.on).join(','); o.note=$('sc-flux-note').textContent;
      const q=$('sc-flow-q'); q.value='p'; $('sc-flow-check').click(); o.faux=$('sc-flow-out').textContent; q.value='c'; $('sc-flow-check').click(); o.juste=$('sc-flow-out').textContent;
      return o}""")
    test("SolarLab : ciel très couvert et batterie vide à minuit → il manque 24 Wh, dès 0 h",
         "a manqué : 24 Wh" in r["manque"] and "0 h" in r["manque"] and r["courbes"] == 3 and r["lignes"] == 24, r["manque"][:200])
    test("SolarLab : batterie à moitié pleine → plus rien ne manque, et la comparaison des deux essais s'affiche",
         "il n’a jamais manqué" in r["sans"] and "Essai mémorisé" in r["compare"] and "24 wattheures" in r["compare"], r["sans"][:120] + " | " + r["compare"][:160])
    test("Deux chaînes : la nuit avec un passage, les trois lignes sont actives ; la question se vérifie",
         r["flux"] == "true,true,true" and "quelqu’un passe" in r["note"] and r["faux"].startswith("Pas tout à fait") and r["juste"].startswith("Oui"), str(r)[:300])

    r = pg.evaluate("""async()=>{const $=id=>document.getElementById(id),att=ms=>new Promise(z=>setTimeout(z,ms)),p=document.getElementById('lab-pir'),o={};
      const regle=(id,v)=>{$(id).value=v;$(id).dispatchEvent(new Event('input',{bubbles:true}))},etat=()=>p.querySelector('.pir-state').textContent;
      regle('sc-temps','2'); p.querySelector('[data-pir=pass]').click(); await att(200); o.passe=etat(); o.x4=p.querySelector('.pir-pieton').getAttribute('transform');
      await att(2300); o.veille=etat(); o.duree=p.querySelector('.pir-time').textContent;
      regle('sc-dist','8'); p.querySelector('[data-pir=pass]').click(); await att(150); o.loin=etat(); o.x8=p.querySelector('.pir-pieton').getAttribute('transform');
      regle('sc-dist','4'); regle('sc-obs','1'); p.querySelector('[data-pir=pass]').click(); await att(150); o.mur=etat(); regle('sc-obs','0');
      regle('sc-lum','80'); p.querySelector('[data-pir=pass]').click(); await att(150); o.jour=etat();
      p.querySelector('[data-pir=reset]').click(); regle('sc-lum','10'); return o}""")
    test("Banc des capteurs : un piéton à 4 m est détecté, la lampe passe à pleine puissance puis revient en veille",
         "Passage détecté" in r["passe"] and "pleine puissance" in r["passe"] and "en veille" in r["veille"] and "2,0 secondes" in r["duree"], str(r)[:300])
    test("Banc des capteurs : trop loin, caché par un mur ou en plein jour → la lampe ne passe pas à pleine puissance ; le dessin suit",
         "trop loin" in r["loin"] and "mur" in r["mur"] and "il fait jour" in r["jour"] and r["x4"] != r["x8"], str(r)[:300])

    r = pg.evaluate("""async()=>{const root=document.getElementById('sc-telemetry'),$=n=>root.querySelector('[data-sc="'+n+'"]'),att=ms=>new Promise(z=>setTimeout(z,ms)),o={};
      const change=(e,v)=>{e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))};
      change($('filter'),'alert'); o.alertes=$('rows').children.length; change($('filter'),'all');
      const t=$('type'); t.value='date'; t.dispatchEvent(new Event('change',{bubbles:true})); o.typeFaux=$('typefb').textContent; t.value='int'; t.dispatchEvent(new Event('change',{bubbles:true})); o.typeJuste=$('typefb').textContent;
      const ping=async()=>{$('ping').click(); for(let i=0;i<6&&!$('step').disabled;i++){$('step').click()} await att(50); return $('pingresult').textContent};
      o.l3coupe=await ping();
      const coches=root.querySelectorAll('[data-sc=config] input[type=checkbox]'); coches[2].click(); await att(50); o.l3=await ping();
      const adr=root.querySelectorAll('[data-sc=config] input:not([type=checkbox])'); adr[0].value='192.168.10.12'; adr[0].dispatchEvent(new Event('input',{bubbles:true}));
      $('target').value='192.168.10.12'; o.double=await ping(); $('reset').click(); return o}""")
    test("Poste de la mairie : le filtre garde les 2 alertes ; le type de batterie_pct se vérifie sans donner la réponse",
         r["alertes"] == 2 and r["typeJuste"].startswith("Oui") and r["typeFaux"].startswith("Pas tout à fait") and "entier" not in r["typeFaux"], str(r)[:300])
    test("Poste de la mairie : L3 ne répond pas, puis répond une fois sa liaison rétablie ; deux adresses égales sont signalées",
         r["l3coupe"].startswith("Pas de réponse") and r["l3"].startswith("L3 a répondu") and r["double"].startswith("Deux appareils"), str(r)[:300])

    r = pg.evaluate("""async()=>{const m=document.getElementById('lab-maint'),$=id=>document.getElementById(id),fb=m.querySelector('.sc-retour'),o={};
      o.symptome=m.querySelector('.symptom').textContent;
      m.querySelector('[data-t="0"]').click(); o.sansHypothese=fb.textContent; o.visible=getComputedStyle(fb).display!=='none'&&fb.getBoundingClientRect().height>10;
      $('sc-m-hyp').value='La batterie est vide'; m.querySelector('[data-t="0"]').click(); m.querySelector('[data-m=check]').click(); o.unEssai=fb.textContent;
      m.querySelector('[data-t="1"]').click(); o.obs=m.querySelectorAll('.observations li').length; m.querySelector('[data-m=check]').click(); o.sansCause=fb.textContent;
      $('sc-m-cause').value='2'; m.querySelector('[data-m=check]').click(); o.mauvaise=fb.textContent;
      $('sc-m-cause').value='0'; m.querySelector('[data-m=check]').click(); o.bonne=fb.textContent; return o}""")
    test("Dépannage : chaque clic sur « Vérifier » affiche un retour visible (il était invisible avant le 19/12)", r["visible"] and r["sansHypothese"].startswith("Commence par"), str(r)[:200])
    test("Dépannage : deux essais exigés, une cause exigée, la mauvaise cause n'est pas validée, la bonne l'est avec ses deux preuves",
         r["unEssai"].startswith("Fais d’abord deux essais") and r["obs"] == 2 and r["sansCause"] == "Choisis une cause."
         and r["mauvaise"].startswith("Ce n’est pas cette cause") and r["bonne"].startswith("Bravo"), str(r)[:400])

    r = pg.evaluate("""()=>{const $=id=>document.getElementById(id),change=(e,v)=>{e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))},o={};
      o.sol=$('sc-night-result').textContent; change($('sc-angle'),'2'); o.plage=$('sc-night-result').textContent; change($('sc-mode'),'0'); o.eteint=$('sc-night-result').textContent; change($('sc-angle'),'0'); change($('sc-mode'),'1'); return o}""")
    test("Ciel de nuit : tournée vers la plage, la lampe y envoie 28 % de sa lumière et n'éclaire plus assez le sentier",
         "Vers la plage : 1 %" in r["sol"] and "Vers la plage : 28 %" in r["plage"] and "assez éclairé : non" in r["plage"] and "éteinte" in r["eteint"], str(r)[:300])

    # ───────────── 4. Le travail de l'élève se garde ─────────────
    pg.evaluate("""()=>{for(const [id,v] of [['sc-solar-trace','TRACE_SOLAR'],['sc-tel-trace','TRACE_TABLEAU'],['sc-net-trace','TRACE_RESEAU'],['sc-m-report','TRACE_RAPPORT']]){const e=document.getElementById(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}
      [...document.querySelectorAll('#sc-route input')].find(i=>i.value==='expert').click()}""")
    with pg.expect_download(timeout=8000) as dl:
        pg.evaluate("document.getElementById('sc-export').click()")
    chemin = dl.value.path()
    contenu = open(chemin, encoding="utf-8").read()
    test("le fichier enregistré contient les traces des labos et le parcours choisi",
         all(x in contenu for x in ("TRACE_SOLAR", "TRACE_TABLEAU", "TRACE_RESEAU", "TRACE_RAPPORT")) and '"sc-route-r": "expert"' in contenu, contenu[:200])
    pg.evaluate("if(typeof save==='function') save(false)")
    pg.wait_for_timeout(300)
    pg.reload(wait_until="load")
    try:   # la page relit sa sauvegarde à son chargement : on attend qu'elle l'ait fait (8 s au plus), au lieu de parier sur une durée
        pg.wait_for_function("document.readyState==='complete' && document.getElementById('sc-route') && document.getElementById('sc-route').value==='expert'", timeout=8000)
    except Exception:
        pass
    r = pg.evaluate("({route:document.getElementById('sc-route').value, trace:document.getElementById('sc-tel-trace').value})")
    test("après rechargement, le parcours et les traces sont retrouvés", r["route"] == "expert" and r["trace"] == "TRACE_TABLEAU", str(r))
    test("au fil des labos : aucune erreur JavaScript, aucun appel réseau", not pg.erreurs and not pg.requetes, str(pg.erreurs + pg.requetes)[:300])
    ctx.close()

    # une sauvegarde d'avant le 19/12 (le parcours était une liste déroulante) reste lue
    ctx, pg = page_neuve(nav, 1280, {"seq_5e_C4.1-C4.8_lampadaire": json.dumps({"inputs": {"sc-route": "expert"}, "radios": {}, "valid": {}, "exp": {}})})
    test("une sauvegarde d'avant le 19/12 (parcours en liste) est encore lue", pg.evaluate("document.getElementById('sc-route').value") == "expert")
    ctx.close()

    # ───────────── 5. Lire et toucher, à 390 px puis à 1 280 px ─────────────
    for largeur in (390, 1280):
        ctx, pg = page_neuve(nav, largeur, {"smartcity-maint-v1": "0"})
        pg.evaluate(OUVRIR_TOUT)
        pg.evaluate("""()=>{document.getElementById('sc-run').click();document.querySelector('[data-pir=pass]').click();
          const m=document.getElementById('lab-maint');m.querySelector('[data-m=check]').click();document.getElementById('sc-flow-check').click()}""")
        pg.wait_for_timeout(400)
        pires = pg.evaluate(CONTRASTE)
        test(f"{largeur} px : tout texte des labos a un contraste d'au moins 4,5 (aucun titre sombre sur fond sombre)", not pires, str(pires[:6]))
        m = pg.evaluate("""()=>{const petits=[];document.querySelectorAll('#smartcity :is(button,select,input,summary), .sc-plus :is(button,select,input,summary)').forEach(e=>{
            if(!e.offsetParent||e.closest('[inert]')||e.type==='radio'||e.type==='checkbox'||e.type==='file') return; const b=e.getBoundingClientRect(); if(b.height<43.5) petits.push((e.innerText||e.id||e.type).trim().slice(0,24)+' '+Math.round(b.height))});
          document.querySelectorAll('.choix-radio,.sc-coche').forEach(e=>{if(e.offsetParent&&e.getBoundingClientRect().height<43.5) petits.push('radio '+e.innerText.trim().slice(0,20))});
          return {petits, deborde:document.documentElement.scrollWidth-innerWidth}}""")
        test(f"{largeur} px : chaque commande des labos fait au moins 44 px de haut", not m["petits"], str(m["petits"][:8]))
        test(f"{largeur} px : la page ne défile pas de côté, tous les labos ouverts", m["deborde"] <= 0, str(m["deborde"]))
        if largeur == 390:
            minus = pg.evaluate(TEXTES_DESSINS)
            test("390 px : les textes des dessins des labos font au moins 13 px à l'écran", not minus, str(minus[:8]))
            mots = pg.evaluate("""()=>[...document.querySelectorAll('.sc-plus table')].filter(t=>t.offsetParent).map(t=>{const c=t.querySelector('th,td');return c?Math.round(c.getBoundingClientRect().height):0})""")
            test("390 px : les tableaux des labos défilent dans leur cadre au lieu de couper les mots lettre par lettre", all(h < 80 for h in mots), str(mots))
        test(f"{largeur} px : aucune erreur JavaScript, aucun appel réseau", not pg.erreurs and not pg.requetes, str(pg.erreurs + pg.requetes)[:300])
        ctx.close()
    nav.close()

print(f"\n{sum(RESULTATS)} / {len(RESULTATS)}")
sys.exit(0 if all(RESULTATS) else 1)
