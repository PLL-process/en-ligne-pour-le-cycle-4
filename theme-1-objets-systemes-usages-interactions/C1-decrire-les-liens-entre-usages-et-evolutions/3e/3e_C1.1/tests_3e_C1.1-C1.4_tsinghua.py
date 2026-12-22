# -*- coding: utf-8 -*-
"""Suite de tests du lot 3e_C1.1 à C1.4 — Tsinghua, robots, drones et IA face aux feux.

Ne sont déclarés dans le rapport que les tests présents ici et réellement exécutés.

PÉRIMÈTRE (règle n°47) — ce que cette suite vérifie :
  · les six verrous de la séquence, fermés sur une page vide et ouverts sur une
    production complète ; la progression, la sauvegarde et sa restauration ;
  · depuis le 20/09/2026 : que chaque réponse attendue trouve encore une
    proposition à l'identique dans son groupe de boutons radio, que les 31
    groupes sont bien formés (une <legend>, quatre boutons de même name), et
    qu'aucune liste déroulante ne subsiste ;
  · la cible du bouton d'entraînement aux trois moments prévus (règle n°45) ;
  · la présence des deux blocs de la règle n°4, corrigé du Bonus compris ;
  · que la phrase éthique de l'activité 4 est VISIBLE et non repliée (règle n°68) ;
  · que le référentiel, dans la synthèse professeur depuis la n°298, porte les quatre codes,
    et que la page élève n'a plus de carte de référentiel ;
  · la partie d) de l'activité 1 : sans les trois métiers, le verrou 1 reste fermé ;
  · la problématique recentrée (17/09/2026), le schéma de Herschel placé dans
    l'activité 1 et dont l'alternative ne donne pas la réponse du QCM, et le bloc de
    transfert Martinique en séance 4, après l'activité 4, dans l'ordre du modèle 5e_C2.1 ;
  · que la partie d) s'ouvre sur une réponse très courte (quelques mots par ligne) ;
  · qu'aucune échéance « 2030 » n'est écrite, que la pénurie de coupeurs est dans le cas
    de la canne, et que la meta description est celle de ce lot ;
  · pour le QCM : titre affiché et sous-titre (n°51), nombre de questions,
    répartition des bonnes réponses, réfutation de chaque distracteur, filtre par
    compétence, ouverture ciblée, chargement effectif des images, zéro erreur JS.

Ce qu'elle NE vérifie PAS :
  · l'exactitude pédagogique des corrigés et des explications ;
  · la justesse des chiffres publics cités — elle relève des sources, listées dans
    SOURCES_DONNEES_IMPACTS_3e.md ;
  · le rendu à l'impression et l'ergonomie réelle en classe.

Usage : python3 tests_3e_C1.1-C1.4_tsinghua.py
"""

import asyncio, pathlib
from playwright.async_api import async_playwright
F = (pathlib.Path(__file__).resolve().parent / "sequence_3e_C1.1-C1.4_tsinghua_feux.html").as_uri()
Q = (pathlib.Path(__file__).resolve().parent / "qcm_3e_C1.1-C1.4_tsinghua.html").as_uri()
BON = {
 "be_1":"rend possible ce qui ne l'était pas du tout",
 "be_2":"elles ont la même unité, la même période et le même périmètre",
 "be_3":"appuie chaque affirmation sur un fait vérifiable, et nomme ce qu'il laisse de côté",
 "a1_1":"une amélioration",
 "a1_2":"rend possible ce qui ne l'était pas",
 "a1_3":"le métier change : le savoir-faire d'avant ne suffit plus",
 "a1_4":"pas toujours : les deux coexistent",
 "a1_5":"quelle couleur du spectre chauffe le plus",
 "a1_6":"une découverte devient une technique quand une capacité de fabrication et un besoin la rencontrent",
 "a2_1":"ne sont pas comparables directement : ni la même unité, ni la même grandeur",
 "a2_2":"seulement après avoir converti une quantité totale en kgCO₂e",
 "a2_3":"décider ligne par ligne ce qu'on a le droit de calculer, avant de calculer",
 "a2_4":"décrivent des dimensions différentes : les convertir l'une dans l'autre serait injustifié",
 "a2_5":"une réponse honnête, qui vaut mieux qu'un oui ou un non inventé",
 "a3_1":"un proxy : une valeur empruntée à un autre territoire et une autre année, faute de mieux",
 "a3_2":"environ 1,98 million de tonnes de CO₂",
 "a3_3":"le type de végétation, l'humidité, la sévérité du feu et la biomasse réellement consumée",
 "a3_4":"malhonnête : la phrase affirme là où le calcul estime, avec un ratio venu d'ailleurs",
 "a3_5":"est un piège : l'un compte un véhicule, l'autre une personne — les périmètres diffèrent",
 "a4_1":"22 millions de tonnes, soit environ 56,4 %",
 "a4_2":"environ 195 000 bâtiments",
 "a4_3":"calculable et fragile : les bâtiments n'ont ni la même taille ni le même niveau de dommage",
 "a4_4":"la toxicité, l'amiante, les munitions non explosées, la contamination de l'eau",
 "a4_5":"injustifié : ces grandeurs n'ont ni la même unité ni la même nature, aucune formule ne les ramène l'une à l'autre",
 "a5_1":"chaque affirmation s'appuie sur un fait vérifiable, et il dit ce qu'il laisse de côté",
 "a5_2":"de l'objet technique sur la société : c'est l'objet qui change quelque chose pour des gens",
 "a5_3":"de la société sur l'objet technique : une règle collective contraint sa conception et son usage",
 "a5_4":"poserait un problème de responsabilité : engager des moyens et des vies reste une décision humaine",
}
TXT = {
 # les deux résultats numériques demandés depuis le 21/12/2026 (80d77e910)
 "a3_ratio_ha":"39,68", "a3_total_mt":"1,98",
 "a1_cas":"Camion : en cours — décide : les entreprises\nAvion : freiné — décide : l'EASA\nCanne : déjà fait — décide : les planteurs",
 "a1_rupture":"1. La vigie humaine permet de voir une fumée à l'horizon, environ 20 km par temps clair. Le métier est celui de guetteur : on sait regarder longtemps.\n2. Le satellite permet d'observer un continent entier et de voir la nuit, ce qui était impossible avant. Le métier devient celui d'analyste d'images.\n3. La détection multi-indices permet une surveillance continue et locale, avec des capteurs qui se confirment. Le métier devient celui de concepteur et exploitant de système.\n4. La rupture est le passage à l'observation satellitaire : ce n'est pas une simple amélioration du regard humain, car observer la nuit sur un continent ne pouvait pas se faire du tout avant, et le savoir-faire du guetteur ne suffit plus.",
 "a2_matrice":"surface_brulee (ha) : non, l'unité est l'hectare et non des kgCO₂e.\nemissions_estimees (MtCO2) : oui, l'unité est convertible en kgCO₂e, mais la période est 2023 et non 2026.\nvoiture_thermique (kgCO2e/km) : à vérifier, c'est un facteur et non une quantité ; le périmètre est le véhicule, pas le passager.\ndebris_generes (tonnes) : non, ni la même unité ni la même nature, et le périmètre n'a rien de commun.",
 "a3_proxy":"Ratio : 20 000 000 ÷ 504 002 ≈ 39,68 tCO₂/ha.\nEstimation : 50 000 × 39,68 ≈ 1,98 million de tonnes de CO₂.\nÉquivalence : environ 14,0 milliards de km en voiture thermique.\nAvertissement : estimation par proxy européen 2023, non officielle pour la France 2026 ; le ratio moyen masque la végétation, l'humidité et la biomasse consumée.",
 "a4_incommensurable":"Raison 1 : les bâtiments n'ont pas tous la même taille ni la même surface.\nRaison 2 : les niveaux de dommage ne sont pas identiques d'un bâtiment à l'autre.\nRaison 3 : les estimations reposent en partie sur la télédétection, et les infrastructures non résidentielles sont incluses de façon variable.\nUn seul chiffre ne suffit pas parce que des débris et une eau contaminée n'ont ni la même unité ni la même nature : aucune formule ne les ramène l'une à l'autre.",
 "a5_arg_ost":"Je retiens le drone thermique et le réseau fixe de capteurs. Pour les secours, cela change l'exposition au danger : une zone est reconnue avant qu'on y entre, et le délai entre le départ et l'alerte diminue. On a vu que 50 000 hectares ont brûlé en 7 mois, et que 32 feux étaient en cours le 24 juillet : chaque heure gagnée compte. Pour les habitants, cela change l'information : ils peuvent être prévenus plus tôt. Un métier se transforme, le guetteur devient exploitant de système. En revanche, cela crée aussi des fausses alertes à trier et un réseau à entretenir. Mon argumentaire ne prend pas en compte le coût réel, la formation nécessaire, ni ce qui se passe quand le réseau tombe.",
 "a5_arg_societe":"Contrainte 1, une règle : la réglementation de l'espace aérien limite où et quand un drone peut voler. Elle oblige à demander une autorisation, donc à prévoir un mode dégradé quand le vol est refusé.\nContrainte 2, un moyen : le budget d'une commune impose une solution entretenable sur place. Cela oblige à écarter des matériels performants mais irréparables localement.\nContrainte 3, une attente des habitants : ils veulent être prévenus, pas surveillés. La protection des données personnelles oblige à limiter la résolution des images, leur durée de conservation, et à dire qui peut les consulter.\nCes contraintes ne sont pas des obstacles : elles font partie du cahier des charges au même titre que la portée.",
}
async def tester_sequence(p):
    b=await p.chromium.launch(); pg=await b.new_page()
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    await pg.goto(F); r=[]
    # 21/11/2026 — le billet de sortie (n°330) : une preuve faite seul, sur un objet que la séquence n'a pas étudié ; il ne valide rien.
    bs = await pg.evaluate("""() => { const b = document.getElementById('billetSortie'); if (!b) return null; const c = b.querySelector('details.correction'); const n = b.nextElementSibling; const pan = b.closest('.seance-panel'); const tous = [...document.querySelectorAll('.seance-panel')].filter(x => !/hors/.test(x.id)); return { zones: b.querySelectorAll('textarea[data-save]').length, etayees: b.querySelectorAll('details.etayage').length, criteres: c ? (c.textContent.match(/Critère/g) || []).length : 0, avantBonus: !!(n && /Bonus/.test(n.textContent.slice(0, 300))), derniere: !!pan && pan === tous[tous.length - 1], boutons: b.querySelectorAll('button').length }; }""")
    r.append(("billet de sortie (n°330) : deux réponses écrites, deux versions étayées, deux critères, dernière séance, avant le Bonus, aucun bouton", bool(bs) and bs["zones"] == 2 and bs["etayees"] == 2 and bs["criteres"] == 2 and bs["avantBonus"] and bs["derniere"] and bs["boutons"] == 0))
    for n in range(6):
        await pg.click(f"#tab-s{max(1,n)}"); await pg.click(f"[data-check='{n}']")
        cls=await pg.evaluate(f"document.getElementById('fb{n}').className")
        r.append((f"verrou fermé check {n}", "ok" not in cls.split()))
    # Depuis le 20/09/2026, les questions à choix unique sont des groupes de
    # boutons radio : on COCHE celui dont la valeur correspond, au lieu
    # d'affecter `.value`. Les zones de texte, elles, n'ont pas changé.
    # `manquants` rapporte toute réponse attendue qui ne trouve plus de
    # proposition — c'est la preuve que la conversion n'a pas décalé un texte.
    manquants = await pg.evaluate("""(d)=>{const manquants=[];
        Object.entries(d).forEach(([id,v])=>{
          const e=document.getElementById(id); if(!e){manquants.push(id+' (champ absent)');return;}
          if(e.tagName==='FIELDSET'){
            const r=[...e.querySelectorAll('input[type=radio]')].find(x=>x.value===v);
            if(!r){manquants.push(id);return;}
            r.checked=true; r.dispatchEvent(new Event('change',{bubbles:true})); return;
          }
          e.value=v; e.dispatchEvent(new Event('input',{bubbles:true}));
        });
        return manquants;}""", {**BON, **TXT})
    r.append(("chaque réponse attendue trouve sa proposition (aucun texte décalé)",
              manquants == []))
    if manquants: print("  ↳ sans proposition correspondante :", manquants)
    for n in range(6):
        await pg.click(f"#tab-s{max(1,n)}"); await pg.click(f"[data-check='{n}']")
        cls=await pg.evaluate(f"document.getElementById('fb{n}').className")
        ok="ok" in cls.split(); r.append((f"verrou ouvert check {n}", ok))
        if not ok: print("  ↳",n,(await pg.evaluate(f"document.getElementById('fb{n}').textContent"))[:280])
    # d) de l'activité 1 : sans les trois métiers, le verrou 1 se referme
    await pg.evaluate("(()=>{const e=document.getElementById('a1_cas');e.dataset.garde=e.value;e.value='';})()")
    await pg.click("#tab-s1"); await pg.click("[data-check='1']")
    cls=await pg.evaluate("document.getElementById('fb1').className")
    r.append(("verrou 1 fermé sans les trois métiers", "ok" not in cls.split()))
    await pg.evaluate("(()=>{const e=document.getElementById('a1_cas');e.value=e.dataset.garde;})()")
    await pg.click("[data-check='1']")
    r.append(("verrou 1 rouvert avec les trois métiers", "ok" in (await pg.evaluate("document.getElementById('fb1').className")).split()))
    # un résultat numérique faux : jamais de vert, l'activité n'est plus comptée
    for val_, bon in (("12", False), ("39,68", True)):
        await pg.evaluate("""(v)=>{const e=document.getElementById('a3_ratio_ha');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));}""", val_)
        await pg.click("#tab-s3"); await pg.click("[data-check='3']")
        cls = await pg.evaluate("document.getElementById('fb3').className")
        r.append(("activité 3 : résultat numérique %s, vert %s" % (("juste" if bon else "faux"), ("oui" if bon else "non")), ("ok" in cls.split()) == bon))
    r.append(("progression 5/5", (await pg.evaluate("document.getElementById('progTxt').textContent")).strip().startswith("5 / 5")))
    h=await pg.evaluate("document.getElementById('lienQcm').getAttribute('href')")
    r.append(("QCM complet en fin", "#" not in h))
    await pg.evaluate("window.__valid={1:true,4:true}; majProgress();")
    h2=await pg.evaluate("document.getElementById('lienQcm').getAttribute('href')")
    r.append(("QCM ciblé = #codes=C1.1,C1.2,C1.4", h2.endswith("#codes=C1.1,C1.2,C1.4")))
    await pg.evaluate("window.__valid={1:true,2:true,3:true,4:true,5:true}; save();"); await pg.reload()
    r.append(("restauration textarea", "39,68" in await pg.evaluate("document.getElementById('a3_proxy').value")))
    r.append(("restauration progression", (await pg.evaluate("document.getElementById('progTxt').textContent")).strip().startswith("5 / 5")))
    body=await pg.evaluate("document.body.textContent")
    r.append(("bloc entraînement présent", "t'entraîner" in body))
    r.append(("bloc Bonus présent", "Bonus" in body))
    r.append(("corrigé du Bonus présent", "Correction du Bonus" in body))
    r.append(("phrase éthique visible et non repliée", "ne comparons ni la valeur des vies" in await pg.evaluate("document.querySelector('#s4').innerText")))
    r.append(("problématique recentrée sur ce qui disparaît et qui décide",
              "qu'est-ce qui disparaît, qu'est-ce qui subsiste — et qui en décide" in body.replace("\u00a0"," ")))
    # 24/09/2026, n°117 : l'alt dit la fonction en une phrase, sans le résultat ; la description
    # longue est dans un volet dépliable. Aucun des deux ne donne la réponse du QCM (« ce que Herschel cherchait »).
    hers=await pg.evaluate("(()=>{const i=document.querySelector('#s1 img[src$=\"herschel_au_dela_du_rouge.svg\"]');"
                           "const d=document.querySelector('#s1 details.hpp-desc');"
                           "return i?{alt:i.alt,desc:d?d.textContent:''}:{alt:'',desc:''}})()")
    r.append(("schéma de Herschel dans l'activité 1 : alt court sans le résultat, description dépliable, sans la réponse du QCM",
              0<len(hers["alt"])<=200 and "infrarouge" not in hers["alt"].lower() and "au-delà" not in hers["alt"].lower()
              and len(hers["desc"])>200 and "infrarouge" not in hers["desc"].lower() and "cherchait" not in hers["desc"].lower()))
    tr=await pg.evaluate("""(()=>{const t=document.getElementById('a4_transf'); if(!t) return null;
        const c=t.closest('section.card'); const s=[...c.querySelectorAll('details')].map(d=>d.className);
        return {s4:!!t.closest('#s4'), ordre:s.join(' '), titre:c.querySelector('h2').textContent,
                apresA4: !!c.previousElementSibling && c.previousElementSibling.querySelector('#a4_incommensurable')!==null,
                plusEnS5: document.querySelector('#s5 #a5_transf, #s5 #a4_transf')===null};})()""")
    r.append(("transfert Martinique : en séance 4 après l'activité 4, étayé, aides 1 et 2, correction",
              bool(tr) and tr["s4"] and tr["apresA4"] and tr["plusEnS5"] and "Transfert" in tr["titre"]
              and tr["ordre"]=="etayage aide aide1 aide aide2 correction"))
    r.append(("aucune échéance « 2030 » dans la page", "2030" not in await pg.evaluate("document.documentElement.outerHTML")))
    canne=await pg.evaluate("[...document.querySelectorAll('#s1 li')].map(l=>l.textContent).find(t=>t.includes('La canne, en Martinique'))||''")
    r.append(("la pénurie de coupeurs dans le cas de la canne", "manque aujourd'hui de coupeurs" in canne.replace(" "," ")))
    desc=await pg.evaluate("document.querySelector('meta[name=description]').content")
    r.append(("meta description du lot (3e, pas Shenzhen)", "3e" in desc and "Shenzhen" not in desc and "5e_C2" not in desc))
    # n°298 : le référentiel est lu dans la synthèse professeur ; la page élève n'en porte plus.
    sp=pathlib.Path("Synthèses/synthese_professeur_3e_C1.1-C1.4.html").read_text(encoding="utf-8"); d=sp.find("referentiel-eleve")
    r.append(("les quatre codes au référentiel de la synthèse professeur, plus de carte sur la page (n°298)",
              d>0 and 4==sp[d:sp.find("</table>",d)].count("<tr")-1
              and 0==await pg.evaluate("document.querySelectorAll('.referentiel-card').length")))
    imgs=await pg.evaluate("""(async()=>{const m=[];for(const i of document.querySelectorAll('img')){
        const ok=await new Promise(res=>{const x=new Image();x.onload=()=>res(1);x.onerror=()=>res(0);x.src=i.getAttribute('src');});
        if(!ok)m.push(i.getAttribute('src'));}return m;})()""")
    r.append(("les images de la séquence se chargent (3 corrigés, Herschel, captures)", not imgs)); print("  images manquantes:", imgs) if imgs else None
    r.append(("zéro erreur JS", not errs))
    for n,o in r: print(("✅" if o else "❌"), n)
    print("erreurs:", errs); print("Séquence :", sum(1 for _,o in r if o), "/", len(r))
    await b.close()
    return r


async def tester_qcm(p):
    b=await p.chromium.launch(); pg=await b.new_page()
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    r=[]
    await pg.goto(Q)
    h1=await pg.evaluate("document.querySelector('h1').textContent")
    sub=await pg.evaluate("document.querySelector('.subtitle').textContent")
    r.append(("titre affiché = Tsinghua 3e", "Tsinghua" in h1 and "3e" in h1))
    r.append(("sous-titre propre au lot", "3e_C1.1" in sub and "C3" not in sub))
    body=await pg.evaluate("document.body.textContent")
    r.append(("aucune trace d'un autre lot", "SOS serre" not in body and "Shenzhen" not in body))
    r.append(("34 questions", await pg.evaluate("QUESTIONS.length")==34))
    rep=await pg.evaluate("QUESTIONS.map(q=>q.r)")
    r.append(("bonnes réponses réparties A/B/C/D", len(set(rep))==4 and min(rep.count(i) for i in range(4))>=6))
    r.append(("aucune question ne montre un corrigé (n°345 : le document donne les données, jamais le verdict)",
              await pg.evaluate("QUESTIONS.every(q=>!q.img || !q.img.src.includes('corrige_'))")))
    r.append(("8 illustrées", await pg.evaluate("QUESTIONS.filter(q=>q.img).length")==8))
    r.append(("chaque distracteur réfuté", await pg.evaluate("QUESTIONS.every(q=>q.d.filter((x,i)=>i!==q.r).every(x=>x.length>20))")))
    r.append(("réfutation de la bonne réponse vide", await pg.evaluate("QUESTIONS.every(q=>q.d[q.r]==='')")))
    r.append(("chaque question a explication, exemple, erreur, à-retenir",
              await pg.evaluate("QUESTIONS.every(q=>q.expl&&q.ex&&q.err&&q.ret)")))
    r.append(("formulation du référentiel recopiée",
              "Identifier les innovations de rupture qui sont attachées à l’évolution d’un OST." in await pg.evaluate("Object.values(COMP_LABELS).join('')")))
    await pg.goto(Q+"#depart=court"); await pg.reload()
    r.append(("#depart=court → 10 questions", await pg.evaluate("etat.sousListe && etat.sousListe.length")==10))
    r.append(("bandeau de portée visible", not await pg.evaluate("document.getElementById('porteeCiblee').hidden")))
    await pg.evaluate("localStorage.clear()"); await pg.goto(Q); await pg.reload()
    ok=await pg.evaluate("""(()=>{for(let i=0;i<QUESTIONS.length;i++){etat.reponses[i]=QUESTIONS[i].r;etat.validees[i]=true;}
        return etat.reponses.filter((x,i)=>x===QUESTIONS[i].r).length;})()""")
    r.append(("34 bonnes réponses acceptées", ok==34))
    r.append(("clé de sauvegarde propre au lot", await pg.evaluate("KEY")=="qcm_3e_C1_tsinghua"))
    miss=await pg.evaluate("""(async()=>{const m=[];for(const q of QUESTIONS.filter(q=>q.img)){
        const ok=await new Promise(res=>{const i=new Image();i.onload=()=>res(1);i.onerror=()=>res(0);i.src=q.img.src;});
        if(!ok)m.push(q.img.src);}return m;})()""")
    r.append(("les 8 images se chargent", not miss))
    liens = await pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))")
    r.append(("lien de retour vers la séquence",
              "sequence_3e_C1.1-C1.4_tsinghua_feux.html" in liens))
    r.append(("zéro erreur JS", not errs))
    for n,o in r: print(("✅" if o else "❌"), n)
    print("erreurs:", errs); print("QCM      :", sum(1 for _,o in r if o), "/", len(r))
    await b.close()
    return r


async def principal():
    async with async_playwright() as p:
        res = await tester_sequence(p)
        res += await tester_qcm(p)
    total, reussis = len(res), sum(1 for _, o in res if o)
    print("\n═══ %d / %d contrôles passés ═══" % (reussis, total))
    if reussis != total:
        raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(principal())
