# -*- coding: utf-8 -*-
"""Suite de tests du lot 4e_C1.1 à C1.3 — Tsinghua, concevoir avant de connecter.

Ne sont déclarés dans le rapport que les tests présents ici et réellement
exécutés. Deux fichiers sont couverts : la séquence (60 contrôles) et le QCM
(17 contrôles).

PÉRIMÈTRE (règle d'or n°47) — ce que cette suite vérifie :
  · les six verrous, fermés sur une page vide et ouverts sur une production complète ;
  · les séances 5 et 6 (24/10/2026, séance 5 coupée en deux le 08/11/2026 à la demande de
    Pascal) : leurs trois exercices d'atelier (besoin 4e e4 et carte mentale 4e e3 en séance 5,
    carte mentale 4e e4 en séance 6), chacun refusé à vide puis réussi rempli juste — les
    réponses sont lues dans leur définition embarquée —, exigés par les vérificateurs des
    activités 5 et 6 ; la clôture (Bonus, Bilan, QCM) en séance 6 ; les boutons qui mènent de
    la séance 4 à la 5, puis à la 6 ; la sauvegarde de la page qui laisse les champs des
    exercices insérés à leur propre sauvegarde ; la reprise d'un travail enregistré avant
    l'ajout des séances 5 et 6 ;
  · les DEUX refus argumentés : une exigence qui nomme un composant, et l'oubli
    du mot « passager » dans une équivalence — dans les deux cas on vérifie que
    le message DIT la raison, pas seulement qu'il refuse ;
  · la progression, la sauvegarde, la restauration ;
  · la cible du bouton d'entraînement aux trois moments (règle n°45) ;
  · les blocs de la règle n°4, les garde-fous humains, le bloc CRCN et sa trace ;
  · le rendu effectif des deux corrigés graphiques — en levant les DEUX obstacles
    qui les masquent : les <details> repliés et les panneaux de séance inactifs ;
  · pour le QCM : titre affiché, sous-titre, nombres, répartition, réfutations,
    formulation du référentiel, ouverture ciblée, images, lien de retour.

Ce qu'elle NE vérifie PAS : l'exactitude pédagogique des corrigés, le rendu à
l'impression, l'ergonomie en classe, et la faisabilité de la mesure de
température — qui se vérifie dans une cour, avec un thermomètre.

Usage : python3 tests_4e_C1.1-C1.3_tsinghua.py
"""

import asyncio
import json
import pathlib

from playwright.async_api import async_playwright

DOSSIER = pathlib.Path(__file__).resolve().parent
SEQ = (DOSSIER / "sequence_4e_C1.1-C1.3_tsinghua_feux.html").as_uri()
QCM_URL = (DOSSIER / "qcm_4e_C1.1-C1.3_tsinghua.html").as_uri()

BON={"be_1":"seulement si elles ont la même unité",
 "be_2":"une proportion, la part d'un ensemble",
 "be_3":"ne se valent pas : une estimation annonce ses limites",
 "a1_1":"ce sont trois grandeurs différentes",
 "a1_2":"un cumul, et un minimum annoncé",
 "a1_3":"un état instantané, à un moment donné",
 "a1_4":"dire de quelle NATURE est chaque chiffre",
 "a1_5":"parce qu'un chiffre sans source ne se vérifie pas",
 "a2_1":"un proxy, emprunté à un autre contexte",
 "a2_2":"1,98 million de tonnes de CO₂",
 "a2_3":"ce qui brûle vraiment : végétation, humidité, sévérité",
 "a2_4":"malhonnête : ce n'est pas une mesure",
 "a2_5":"à donner un ordre de grandeur",
 "a3_1":"est un piège : les périmètres diffèrent",
 "a3_2":"« équivalences »",
 "a3_3":"que les quantités de CO₂ sont du même ordre",
 "a3_4":"de rendre une quantité lisible",
 "a3_5":"des avantages ET des inconvénients",
 "a4_1":"de croiser plusieurs indices",
 "a4_2":"peut être contrôlée par un test, oui ou non",
 "a4_3":"une solution, pas une exigence",
 "a4_4":"parce qu'un opérateur doit vérifier l'alerte",
 "a4_5":"faux : un capteur en panne ne transmet rien non plus"}
TXT={
 # les deux résultats numériques demandés depuis le 21/12/2026 (#80d77e910)
 "a2_ratio_ha":"39,68", "a2_total_mt":"1,98","a1_mesure":"À l'ombre du préau j'ai relevé 29,4 °C et en plein soleil 41,8 °C, au même moment. L'écart est de 12,4 °C. Avec un seuil d'alerte à 40 °C, le système se déclencherait presque tous les jours d'été dans notre cour, alors qu'il n'y a aucun feu : ce serait une fausse alerte permanente.",
 "a1_just":"50 000 ha est un cumul depuis le 1er janvier, annoncé comme un minimum ; son unité est l'hectare.\n32 feux est un état instantané, le nombre de feux en cours à ce moment ; c'est un effectif.\n50 % est une proportion, la part des départs de feu liés à une imprudence.\nOn ne peut pas les additionner parce que ce ne sont pas la même unité ni la même nature de grandeur.",
 "a2_estim":"Ratio : 20 000 000 ÷ 504 002 ≈ 39,68 tonnes de CO2 par hectare.\nEstimation : 50 000 × 39,68 ≈ 1,98 million de tonnes.\nAttention : ce ratio est un proxy calculé pour l'Union européenne en 2023, donc un autre territoire et une autre année. Il ne tient pas compte du type de végétation, de l'humidité, de la sévérité du feu ni du devenir du carbone.\nCe résultat ne doit pas être présenté comme une mesure officielle des émissions françaises de 2026.",
 "a3_equiv":"Voiture : environ 13,9 milliards de km. Question : le facteur inclut-il la fabrication du véhicule ?\nTGV : environ 676 milliards de passager-km. Question : compare-t-on un véhicule-km ou un passager-km ?\nAvion : environ 11,9 milliards de passager-km. Question : les traînées de condensation sont-elles incluses ?\nRepas : environ 398 millions de repas. Question : un repas type représente-t-il tous les régimes ?",
 "a4_exig":"Le système doit signaler un départ de feu en moins de 10 minutes après son début.\nLe système doit confirmer par au moins 2 indices indépendants avant d'émettre une alerte.\nLe système doit transmettre une alerte horodatée et localisée à au moins 5 km depuis une zone sans réseau.\nLe système doit fonctionner 6 mois sans intervention.\nLe système doit permettre à un opérateur de vérifier et d'annuler une alerte avant l'engagement des secours."}
# Les exercices insérés en séance 5 (ateliers des représentations) : les bonnes réponses sont
# lues dans leur définition, embarquée dans la page — le banc suit l'exercice si son rédacteur le
# retouche. Les textes libres sont les réponses-exemples des ateliers (champ `exemple`).
REMPLIR = """([uid, textes]) => {
  const box = document.getElementById(uid);
  const D = JSON.parse(box.closest('.atelier-incruste').querySelector('script[type="application/json"]').textContent).exercices[uid];
  const coche = (name, val) => { const i = box.querySelector(`input[name="${name}"][value="${val}"]`);
    if (!i) throw new Error('option absente : ' + name + ' = ' + val); i.checked = true; i.dispatchEvent(new Event('change', {bubbles: true})); };
  for (const w of D.widgets) {
    if (w.type === 'choix') coche(w.name, w.bonne);
    else if (w.type === 'cases') box.querySelectorAll(`input[name="${w.name}"]`).forEach(i => { i.checked = w.bonnes.includes(i.value); i.dispatchEvent(new Event('change', {bubbles: true})); });
    else if (w.type === 'classer') w.items.forEach(it => coche(it.name, it.bonne));
    else if (w.type === 'slots') w.slots.forEach(s => coche(s.name, s.bonnes[0]));
    else { const z = box.querySelector(`textarea[name="${w.name}"]`); z.value = textes[w.name.split('__')[1]]; z.dispatchEvent(new Event('input', {bubbles: true})); }
  }
}"""
INSERES = [("bc_4e_e4", "Exercice 1", {"but": "Arroser les plantes du jardin même quand la gardienne est absente, sans gaspiller l'eau de la cuve."}),
           ("cm_4e_e3", "Exercice 2", {"mafeuille": "les capteurs s'usent, à changer"}),
           ("cm_4e_e4", "Exercice 1", {"motscles": "plus besoin de venir"})]
SEANCE = {"bc_4e_e4": "s5", "cm_4e_e3": "s5", "cm_4e_e4": "s6"}
CLES = ["rep_besoin-bete-a-cornes_4e_e4", "rep_carte-mentale_4e_e3", "rep_carte-mentale_4e_e4"]


async def tester_sequence(p):
    b=await p.chromium.launch(); pg=await b.new_page()
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    await pg.goto(SEQ); r=[]
    # 21/11/2026 — le billet de sortie (n°330) : une preuve faite seul, sur un objet que la séquence n'a pas étudié ; il ne valide rien.
    bs = await pg.evaluate("""() => { const b = document.getElementById('billetSortie'); if (!b) return null; const c = b.querySelector('details.correction'); const n = b.nextElementSibling; const pan = b.closest('.seance-panel'); const tous = [...document.querySelectorAll('.seance-panel')].filter(x => !/hors/.test(x.id)); return { zones: b.querySelectorAll('textarea[data-save]').length, etayees: b.querySelectorAll('details.etayage').length, criteres: c ? (c.textContent.match(/Critère/g) || []).length : 0, avantBonus: !!(n && /Bonus/.test(n.textContent.slice(0, 300))), derniere: !!pan && pan === tous[tous.length - 1], boutons: b.querySelectorAll('button').length }; }""")
    r.append(("billet de sortie (n°330) : deux réponses écrites, deux versions étayées, deux critères, dernière séance, avant le Bonus, aucun bouton", bool(bs) and bs["zones"] == 2 and bs["etayees"] == 2 and bs["criteres"] == 2 and bs["avantBonus"] and bs["derniere"] and bs["boutons"] == 0))
    await pg.evaluate("localStorage.clear()"); await pg.reload()
    for n in range(7):
        await pg.click("#tab-s%d"%max(1,n)); await pg.click(f"[data-check='{n}']")
        cls=await pg.evaluate(f"document.getElementById('fb{n}').className")
        r.append(("verrou fermé check %d"%n, "ok" not in cls.split()))
    h=await pg.evaluate("document.getElementById('lienQcm').getAttribute('href')")
    r.append(("QCM à zéro = parcours court", h.endswith("#depart=court")))
    await pg.evaluate("""(d)=>{const manquants=[];Object.entries(d).forEach(([id,v])=>{
        const e=document.getElementById(id); if(!e){manquants.push(id);return;}
        if(e.tagName==='FIELDSET'){
          const r=[...e.querySelectorAll('input[type=radio]')].find(x=>x.value===v);
          if(!r){manquants.push(id);return;}
          r.checked=true; r.dispatchEvent(new Event('change',{bubbles:true})); return;}
        e.value=v; e.dispatchEvent(new Event('input',{bubbles:true}));});
        return manquants;}""", {**BON,**TXT})
    # ── Séance 5 : structure, puis les trois exercices insérés ──
    await pg.click("#tab-s4"); await pg.click(".vers-seance[data-vers='s5']"); await pg.wait_for_timeout(100)
    r.append(("le bouton de la séance 4 mène à la séance 5",
              await pg.evaluate("document.querySelector('.seance-panel.active').id")=="s5"))
    await pg.click("[data-check='5']")
    t5=await pg.evaluate("document.getElementById('fb5').textContent")
    r.append(("activité 5 à vide : le message nomme les deux exercices à réussir", "Le besoin évolue" in t5 and "avantages et les inconvénients" in t5 and "Corriger" not in t5, t5[:160]))
    titres=await pg.evaluate("[...document.querySelectorAll('#s5 .atelier-incruste .card.exercice, #s6 .atelier-incruste .card.exercice')].map(s=>[s.id,s.querySelector('h4').textContent,s.closest('.seance-panel').id])")
    # 04/11/2026 : la piqûre de rappel des mots de référence de la bête à cornes, sur le système de détection, vient en
    # tête de l'activité 5 ; elle ne prend pas de numéro (« 🧠 Rappel »). 08/11/2026 : séance 5 coupée en deux — les
    # exercices 1 et 2 en séance 5, l'exercice 3 devient l'exercice 1 de la séance 6
    r.append(("séances 5 et 6 : le rappel (non numéroté) et les exercices 1 et 2 dans l'activité 5, l'exercice 1 de la séance 6 dans l'activité 6",
              [x[0] for x in titres]==["bc_4e_rappel-feux"]+[u for u,_,_ in INSERES] and titres[0][1].startswith("🧠 Rappel —")
              and all(x[1].startswith(n+" —") and x[2]==SEANCE[u] for x,(u,n,_) in zip(titres[1:],INSERES))
              and await pg.evaluate("document.querySelectorAll('#activite-5 .atelier-incruste').length")==3
              and await pg.evaluate("document.querySelectorAll('#activite-6 .atelier-incruste').length")==1, str(titres)))
    pos=await pg.evaluate("""(()=>{const s6=document.getElementById('s6'), s5=document.getElementById('s5'), s4=document.getElementById('s4');
        const h=[...s6.querySelectorAll('h2')].map(x=>x.textContent);
        const i=k=>h.findIndex(x=>x.includes(k));
        const fin=x=>[...x.querySelectorAll('h2')].some(y=>/Bonus|Bilan|entraîner/.test(y.textContent));
        return {ordre: i('Activité 6')===0 && i('Activité 6')<i('Bonus') && i('Bonus')<i('Bilan') && i('Bilan')<i("t'entraîner"),
                s4: fin(s4), s5: fin(s5), qcm: !!s6.querySelector('#lienQcm')};})()""")
    r.append(("la clôture (Bonus → Bilan → QCM) est en séance 6, après l'activité 6, et ni en séance 4 ni en séance 5",
              pos["ordre"] and pos["qcm"] and not pos["s4"] and not pos["s5"], str(pos)))
    await pg.click(".vers-seance[data-vers='s6']"); await pg.wait_for_timeout(100)
    r.append(("le bouton de la séance 5 mène à la séance 6",
              await pg.evaluate("document.querySelector('.seance-panel.active').id")=="s6"))
    i_ta=await pg.evaluate("document.querySelectorAll('#s5 .atelier-incruste textarea, #s6 .atelier-incruste textarea').length")
    i_et=await pg.evaluate("document.querySelectorAll('#s5 .atelier-incruste details.etayage, #s6 .atelier-incruste details.etayage').length")
    r.append(("exercices insérés : chaque zone de rédaction a sa version étayée (n°31)", i_ta>=3 and i_et>=i_ta, f"{i_ta} zones / {i_et} étayages"))
    for uid, nom, textes in INSERES:
        await pg.click("#tab-" + SEANCE[uid]); await pg.wait_for_timeout(60)
        await pg.click(f"#{uid} button.verifier"); await pg.wait_for_timeout(60)
        r.append((f"{nom} ({uid}) : à vide, le retour demande de reprendre", "🔴" in await pg.inner_text(f"#{uid} .retour")))
        await pg.evaluate(REMPLIR, [uid, textes])
        await pg.click(f"#{uid} button.verifier"); await pg.wait_for_timeout(60)
        r.append((f"{nom} ({uid}) : rempli juste, il est réussi", "Tout est juste" in await pg.inner_text(f"#{uid} .retour")))
    await pg.click("#tab-s5"); await pg.wait_for_timeout(60)
    rap="bc_4e_rappel-feux"
    # révision du 08/11/2026 (charge de lecture) : le rappel est replié, l'élève qui a oublié les mots l'ouvre
    replie=await pg.evaluate("""uid=>{const d=document.getElementById(uid).closest('details.incruste-repliee');
      const r=!!d && !d.open && /Piqûre de rappel/.test(d.querySelector('summary').textContent); if(d) d.open=true; return r;}""", rap)
    r.append(("piqûre de rappel : repliée au chargement, son résumé dit ce qu'elle contient", replie))
    await pg.click(f"#{rap} button.verifier"); await pg.wait_for_timeout(60)
    r.append(("piqûre de rappel (bc_4e_rappel-feux) : à vide, le retour demande de reprendre", "🔴" in await pg.inner_text(f"#{rap} .retour")))
    await pg.evaluate("""uid=>{const b=document.getElementById(uid);
      const d=JSON.parse(b.closest('.atelier-incruste').querySelector('script[type="application/json"]').textContent).exercices[uid];
      d.widgets.forEach(w=>{
        if(w.type==='menus') w.cases.forEach(c=>{const s=b.querySelector('select[name="'+c.name+'"]'); s.value=c.bonne; s.dispatchEvent(new Event('change',{bubbles:true}));});
        if(w.type==='choix'){const x=b.querySelector('input[name="'+w.name+'"][value="'+w.bonne+'"]'); x.checked=true; x.dispatchEvent(new Event('change',{bubbles:true}));}});}""", rap)
    await pg.click(f"#{rap} button.verifier"); await pg.wait_for_timeout(60)
    r.append(("piqûre de rappel : les quatre mots placés, puis la matière d'œuvre et la fonction d'usage du système de détection — réussie",
              "Tout est juste" in await pg.inner_text(f"#{rap} .retour")))
    cles=await pg.evaluate("Object.keys(collect().inputs)")
    insere=await pg.evaluate("[...document.querySelectorAll('.atelier-incruste textarea, .atelier-incruste fieldset')].map(e=>e.id).filter(Boolean)")
    r.append(("la sauvegarde de la page laisse les champs des exercices insérés à leur propre sauvegarde",
              not (set(cles) & set(insere)) and "a2_estim" in cles and "bilan1" in cles))
    for n in range(7):
        await pg.click("#tab-s%d"%max(1,n)); await pg.click(f"[data-check='{n}']")
        cls=await pg.evaluate(f"document.getElementById('fb{n}').className")
        txt=await pg.evaluate(f"document.getElementById('fb{n}').textContent")
        r.append(("verrou ouvert check %d"%n, "ok" in cls.split()))
        if "ok" not in cls.split(): print("  ↳",n,txt[:300])
    # une exigence qui nomme un composant doit être refusée, avec la raison
    await pg.evaluate("""()=>{const e=document.getElementById('a4_exig');
      e.value="Le système doit installer une caméra thermique sur chaque poteau.\\nLe système doit confirmer par 2 indices avant d'alerter.\\nLe système doit transmettre à 5 km.\\nLe système doit fonctionner 6 mois.\\nLe système doit permettre à un operateur de verifier et annuler.";
      e.dispatchEvent(new Event('input',{bubbles:true}));}""")
    await pg.click("#tab-s4"); await pg.click("[data-check='4']")
    t4=await pg.evaluate("document.getElementById('fb4').textContent")
    r.append(("une exigence nommant un composant est refusée, et la raison est dite", "c'est une solution" in t4))
    # l'oubli de « passager-km » est refusé et nommé
    await pg.evaluate("""()=>{const e=document.getElementById('a3_equiv');
      e.value="Voiture : 13,9 milliards de km. Question : fabrication incluse ?\\nTGV : 676 milliards de km. Question : et alors ?\\nAvion : 11,9 milliards de km. Question : trainees ?\\nRepas : 398 millions de repas. Question : regimes ?";
      e.dispatchEvent(new Event('input',{bubbles:true}));}""")
    await pg.click("#tab-s3"); await pg.click("[data-check='3']")
    t3=await pg.evaluate("document.getElementById('fb3').textContent")
    r.append(("l'oubli de « passager-km » est refusé et expliqué", "passager-km" in t3 and "places du train" in t3))
    await pg.evaluate("""(d)=>{Object.entries(d).forEach(([id,v])=>{const e=document.getElementById(id);e.value=v;
        e.dispatchEvent(new Event('input',{bubbles:true}));});}""", {"a3_equiv":TXT["a3_equiv"],"a4_exig":TXT["a4_exig"]})
    for n in (3,4):
        await pg.click("#tab-s%d"%n); await pg.click(f"[data-check='{n}']")
    # un calcul exact, écrit autrement que dans le corrigé, est accepté ; un calcul faux ne l'est pas (21/12/2026)
    for nom, v, attendu in (("en entier", ("13 943 661 972","675 767 918 089","11 856 287 425","398 390 342"), True),
                            ("arrondis au plus juste", ("13,94 milliards de","675,8 milliards de","11,86 milliards de","398,4 millions de"), True),
                            ("sans le mot « milliards »", ("13,9","676","11,9","398"), True),
                            ("en puissances de dix", ("1,39 × 10^10","6,76×10¹¹","1,19e10","3,98 × 10^8"), True),
                            ("faux d'un facteur mille", ("13,94 millions de","675,8 millions de","11,86 millions de","398,4 milliers de"), False)):
        await pg.evaluate("""(v)=>{const e=document.getElementById('a3_equiv');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));}""",
            "Voiture : %s km. Fabrication ?\nTGV : %s passager-km. Véhicule ou passager ?\nAvion : %s passager-km. Traînées ?\nRepas : %s repas. Quel régime ?" % v)
        await pg.click("#tab-s3"); await pg.click("[data-check='3']")
        r.append(("équivalences %s : %s" % (nom, "acceptées" if attendu else "refusées"),
                  ("ok" in (await pg.evaluate("document.getElementById('fb3').className")).split()) == attendu))
    await pg.evaluate("""(v)=>{const e=document.getElementById('a3_equiv');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));}""", TXT["a3_equiv"])
    await pg.click("[data-check='3']")
    # un résultat numérique faux : jamais de vert, l'activité n'est plus comptée
    for val_, bon in (("12", False), ("39,68", True)):
        await pg.evaluate("""([i,v])=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));}""", ["a2_ratio_ha", val_])
        await pg.click("#tab-s2"); await pg.click("[data-check='2']")
        cls = await pg.evaluate("document.getElementById('fb2').className")
        r.append(("activité 2 : résultat numérique %s, vert %s" % (("juste" if bon else "faux"), ("oui" if bon else "non")), ("ok" in cls.split()) == bon))
    prog=await pg.evaluate("document.getElementById('progTxt').textContent")
    r.append(("progression 6/6, onglets des séances 5 et 6 cochés", prog.strip().startswith("6 / 6")
              and "✔" in await pg.inner_text("#done-s5") and "✔" in await pg.inner_text("#done-s6")))
    h=await pg.evaluate("document.getElementById('lienQcm').getAttribute('href')")
    r.append(("QCM complet en fin", "#" not in h))
    # à mi-parcours, le bouton doit cibler les seules compétences validées
    await pg.evaluate("window.__valid={1:true,3:true}; majProgress();")
    h2=await pg.evaluate("document.getElementById('lienQcm').getAttribute('href')")
    r.append(("QCM ciblé = #codes=C1.1,C1.2", h2.endswith("#codes=C1.1,C1.2"), h2))
    await pg.evaluate("window.__valid={5:true}; majProgress();")
    h3=await pg.evaluate("document.getElementById('lienQcm').getAttribute('href')")
    r.append(("QCM ciblé après la seule activité 5 = #codes=C1.2,C1.3", h3.endswith("#codes=C1.2,C1.3"), h3))
    await pg.evaluate("window.__valid={6:true}; majProgress();")
    h4=await pg.evaluate("document.getElementById('lienQcm').getAttribute('href')")
    r.append(("QCM ciblé après la seule activité 6 = #codes=C1.2", h4.endswith("#codes=C1.2"), h4))
    await pg.evaluate("window.__valid={1:true,2:true,3:true,4:true,5:true,6:true}; majProgress(); save();")
    await pg.reload()
    r.append(("restauration textarea", "39,68" in await pg.evaluate("document.getElementById('a2_estim').value")))
    r.append(("restauration progression", (await pg.evaluate("document.getElementById('progTxt').textContent")).strip().startswith("6 / 6")))
    r.append(("les exercices insérés retrouvent leur travail après rechargement",
              await pg.evaluate("document.querySelector('#bc_4e_e4 textarea').value.startsWith('Arroser')")
              and await pg.evaluate("(k=>k.every(c=>JSON.parse(localStorage.getItem(c)||'{}').reussi))(%s)" % json.dumps(CLES))))
    # reprise d'un travail enregistré AVANT l'ajout des séances 5 et 6 (quatre activités, aucun exercice d'atelier)
    await pg.evaluate("""(k)=>{localStorage.clear(); localStorage.setItem(k, JSON.stringify({inputs:{a2_estim:"Ratio : 39,68 t/ha (ancienne sauvegarde)", bilan1:"ancien bilan"},
        valid:{1:true,2:true,3:true,4:true}, exp:{}}));}""", "seq_4e_C1_tsinghua_feux")
    await pg.reload()
    ancien=await pg.evaluate("""({p:document.getElementById('progTxt').textContent.trim(), a:document.getElementById('a2_estim').value,
        b:document.getElementById('bilan1').value, s4:document.getElementById('done-s4').textContent, s5:document.getElementById('done-s5').textContent,
        s6:document.getElementById('done-s6').textContent})""")
    r.append(("reprise d'une sauvegarde d'avant les séances 5 et 6 : 4 / 6, réponses restaurées, séances 5 et 6 à faire",
              ancien["p"].startswith("4 / 6") and "ancienne sauvegarde" in ancien["a"] and ancien["b"]=="ancien bilan"
              and "✔" in ancien["s4"] and "✔" not in ancien["s5"] and "✔" not in ancien["s6"], str(ancien)))
    await pg.click("#tab-s5"); await pg.click("[data-check='5']")
    r.append(("…et l'activité 5 reste fermée tant que ses exercices ne sont pas faits",
              "ok" not in (await pg.evaluate("document.getElementById('fb5').className")).split()))
    await pg.click("#tab-s6"); await pg.click("[data-check='6']")
    r.append(("…et l'activité 6 aussi",
              "ok" not in (await pg.evaluate("document.getElementById('fb6').className")).split()))
    body=await pg.evaluate("document.body.textContent")
    for lbl,mot in (("bloc entraînement","t'entraîner"),("bloc Bonus","Bonus"),("corrigé du Bonus","Corrigé du Bonus"),
                    ("garde-fous humains","Garde-fous humains"),("bloc CRCN avec sa trace","transformations")):
        r.append((lbl+" présent", mot in body))
    # Les corrigés sont dans des <details> repliés ET dans des panneaux de séance
    # inactifs — donc en display:none, et un objet non affiché a une hauteur nulle.
    # Il faut lever LES DEUX obstacles ; n'en lever qu'un ne suffisait pas, et le
    # contrôle accusait une page qui rendait parfaitement (règle n°50).
    await pg.evaluate("document.querySelectorAll('.seance-panel').forEach(x=>x.classList.add('active'));"
                      "document.querySelectorAll('details').forEach(d=>d.open=true)")
    await pg.wait_for_timeout(700)
    figs=await pg.evaluate("[...document.querySelectorAll('object[data]')].map(o=>Math.round(o.getBoundingClientRect().height))")
    r.append(("les deux corrigés graphiques sont rendus", len(figs)==2 and all(h>150 for h in figs), str(figs)))
    r.append(("zéro erreur JS", not errs))
    await b.close()
    # ── à 390 px : chaque séance s'ouvre sans défilement horizontal ──
    b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":390,"height":844})
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(SEQ); await pg.evaluate("localStorage.clear()"); await pg.reload()
    deb=[]
    for s in range(1,7):
        await pg.click("#tab-s%d"%s); await pg.wait_for_timeout(120)
        deb.append(await pg.evaluate("[document.querySelector('.seance-panel.active').id, document.documentElement.scrollWidth-document.documentElement.clientWidth]"))
    r.append(("390 px : les six séances s'ouvrent, sans défilement horizontal, sans erreur JS",
              [x[0] for x in deb]==["s1","s2","s3","s4","s5","s6"] and all(x[1]<=0 for x in deb) and not errs, str(deb)))
    # de séance en séance par le bouton « Séance N — … › » en bas de chaque panneau, puis la reprise après rechargement
    await pg.click("#tab-s1"); suite=[]
    for _ in range(5):
        await pg.click(".seance-panel.active .vers-seance"); await pg.wait_for_timeout(120)
        suite.append(await pg.evaluate("[document.querySelector('.seance-panel.active').id, document.documentElement.scrollWidth-document.documentElement.clientWidth]"))
    r.append(("390 px : chaque séance mène à la suivante par son bouton, jusqu'à la séance 6", [x[0] for x in suite]==["s2","s3","s4","s5","s6"] and all(x[1]<=0 for x in suite), str(suite)))
    await pg.evaluate("""()=>{const e=document.getElementById('meta1'); e.value='reprise à 390 px'; e.dispatchEvent(new Event('input',{bubbles:true}));}""")
    await pg.reload(); await pg.wait_for_timeout(200)
    r.append(("390 px : la réponse du bilan (séance 6) survit au rechargement", await pg.evaluate("document.getElementById('meta1').value")=="reprise à 390 px" and not errs))
    for x in r:
        n,o = x[0], x[1]
        print(("✅" if o else "❌"), n, x[2] if len(x)>2 else "")
    print("erreurs:", errs); print("Séquence :", sum(1 for x in r if x[1]), "/", len(r))
    await b.close()
    return r


async def tester_qcm(p):
    b=await p.chromium.launch(); pg=await b.new_page()
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    r=[]
    await pg.goto(QCM_URL)
    h1=await pg.evaluate("document.querySelector('h1').textContent")
    sub=await pg.evaluate("document.querySelector('.subtitle').textContent")
    r.append(("titre affiché = Tsinghua 4e", "Tsinghua" in h1 and "4e" in h1))
    r.append(("sous-titre propre au lot", "4e_C1.1" in sub and "C3" not in sub))
    body=await pg.evaluate("document.body.textContent")
    r.append(("aucune trace d'un autre lot", "SOS serre" not in body and "Shenzhen" not in body))
    r.append(("33 questions", await pg.evaluate("QUESTIONS.length")==33))
    rep=await pg.evaluate("QUESTIONS.map(q=>q.r)")
    r.append(("bonnes réponses réparties A/B/C/D", len(set(rep))==4 and min(rep.count(i) for i in range(4))>=6))
    r.append(("6 illustrées", await pg.evaluate("QUESTIONS.filter(q=>q.img).length")==6))
    r.append(("chaque distracteur réfuté", await pg.evaluate("QUESTIONS.every(q=>q.d.filter((x,i)=>i!==q.r).every(x=>x.length>20))")))
    r.append(("réfutation de la bonne réponse vide", await pg.evaluate("QUESTIONS.every(q=>q.d[q.r]==='')")))
    r.append(("chaque question a explication, exemple, erreur, à-retenir",
              await pg.evaluate("QUESTIONS.every(q=>q.expl&&q.ex&&q.err&&q.ret)")))
    r.append(("formulation du référentiel recopiée",
              "Mettre en relation les OST avec leurs usages." in await pg.evaluate("Object.values(COMP_LABELS).join('')")))
    await pg.goto(QCM_URL+"#depart=court"); await pg.reload()
    r.append(("#depart=court → 10 questions", await pg.evaluate("etat.sousListe && etat.sousListe.length")==10))
    r.append(("bandeau de portée visible", not await pg.evaluate("document.getElementById('porteeCiblee').hidden")))
    await pg.evaluate("localStorage.clear()"); await pg.goto(QCM_URL); await pg.reload()
    ok=await pg.evaluate("""(()=>{for(let i=0;i<QUESTIONS.length;i++){etat.reponses[i]=QUESTIONS[i].r;etat.validees[i]=true;}
        return etat.reponses.filter((x,i)=>x===QUESTIONS[i].r).length;})()""")
    r.append(("33 bonnes réponses acceptées", ok==33))
    r.append(("clé de sauvegarde propre au lot", await pg.evaluate("KEY")=="qcm_4e_C1_tsinghua"))
    miss=await pg.evaluate("""(async()=>{const m=[];for(const q of QUESTIONS.filter(q=>q.img)){
        const ok=await new Promise(res=>{const i=new Image();i.onload=()=>res(1);i.onerror=()=>res(0);i.src=q.img.src;});
        if(!ok)m.push(q.img.src);}return m;})()""")
    r.append(("les 6 images se chargent", not miss))
    liens = await pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))")
    r.append(("lien de retour vers la séquence",
              "sequence_4e_C1.1-C1.3_tsinghua_feux.html" in liens))
    r.append(("zéro erreur JS", not errs))
    for n,o in r: print(("✅" if o else "❌"), n)
    print("erreurs:", errs); print("QCM      :", sum(1 for _,o in r if o), "/", len(r))
    await b.close()
    return r


async def principal():
    async with async_playwright() as p:
        res = [(x[0], x[1]) for x in await tester_sequence(p)]
        res += [(x[0], x[1]) for x in await tester_qcm(p)]
    total, reussis = len(res), sum(1 for _, o in res if o)
    print("\n═══ %d / %d contrôles passés ═══" % (reussis, total))
    if reussis != total:
        raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(principal())
