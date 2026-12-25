#!/usr/bin/env python3
"""Suite de tests du lot Shanghai 5e_C3.1 à C3.4.  python3 tests_5e_C3.1-C3.4_shanghai.py"""
from playwright.sync_api import sync_playwright
import pathlib, sys
# 22/11/2026 (chantier 2 du thème 1) : un exercice d'atelier se replie sous son résumé ; l'élève l'ouvre, le banc aussi
OUVRIR_INCRUSTES = "document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('details.incruste-repliee').forEach(d=>d.open=true))"
SEQ = pathlib.Path("sequence_5e_C3.1-C3.4_shanghai.html").resolve().as_uri()
QCM = pathlib.Path("qcm_5e_C3.1-C3.4_shanghai.html").resolve().as_uri()
res = []
def t(n, ok, d=""): res.append((n, bool(ok))); print(("✔" if ok else "✘"), n, d)

# Les exercices insérés (atelier « Le besoin ») : les bonnes réponses sont lues dans leurs définitions,
# embarquées dans la page — le banc suit l'exercice si son rédacteur le retouche.
REMPLIR = """([uid, textes]) => {
  const box = document.getElementById(uid);
  const D = JSON.parse(box.closest('.atelier-incruste').querySelector('script[type="application/json"]').textContent).exercices[uid];
  const coche = (name, val) => { const i = box.querySelector(`input[name="${name}"][value="${val}"]`);
    if (!i) throw new Error('option absente : ' + name + ' = ' + val); i.checked = true; i.dispatchEvent(new Event('change', {bubbles: true})); };
  for (const w of D.widgets) {
    if (w.type === 'choix') coche(w.name, w.bonne);
    else if (w.type === 'cases') box.querySelectorAll(`input[name="${w.name}"]`).forEach(i => { i.checked = w.bonnes.includes(i.value); });
    else if (w.type === 'classer') w.items.forEach(it => coche(it.name, it.bonne));
    else if (w.type === 'slots') w.slots.forEach(s => coche(s.name, s.bonnes[0]));
    else { const z = box.querySelector(`textarea[name="${w.name}"]`); z.value = textes[w.name.split('__')[1]]; z.dispatchEvent(new Event('input', {bubbles: true})); }
  }
}"""
def exercice_insere(pg, uid, nom, textes=None):
    """Vérifié à vide (retour 🔴), puis rempli juste (« Tout est juste »)."""
    pg.click(f"#{uid} button.verifier"); pg.wait_for_timeout(80)
    t(f"{nom} : à vide, le retour demande de reprendre", "🔴" in pg.inner_text(f"#{uid} .retour"))
    pg.evaluate(REMPLIR, [uid, textes or {}])
    pg.click(f"#{uid} button.verifier"); pg.wait_for_timeout(80)
    t(f"{nom} : rempli juste, il est réussi", "Tout est juste" in pg.inner_text(f"#{uid} .retour"))

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1280,"height":900}); pg.add_init_script(OUVRIR_INCRUSTES)
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))

    pg.goto(SEQ); pg.wait_for_timeout(600)
    t("séquence : aucune erreur JS", not errs, str(errs))
    # 21/11/2026 — le billet de sortie (n°330) : deux réponses écrites, chacune sa version étayée, une correction avec
    # ses deux critères, posé juste avant le Bonus, et aucun bouton : il ne valide rien.
    bs = pg.evaluate("""() => { const b = document.getElementById('billetSortie'); if (!b) return null;
      const c = b.querySelector('details.correction');
      return { zones: b.querySelectorAll('textarea[data-save]').length, etayees: b.querySelectorAll('details.etayage').length,
               criteres: c ? (c.textContent.match(/Critère/g) || []).length : 0,
               avantBonus: !!(b.nextElementSibling && b.nextElementSibling.classList.contains('approfondissement')),
               boutons: b.querySelectorAll('button').length }; }""")
    t("billet de sortie : deux réponses écrites, deux versions étayées, deux critères, avant le Bonus, aucun bouton",
      bool(bs) and bs["zones"] == 2 and bs["etayees"] == 2 and bs["criteres"] == 2 and bs["avantBonus"] and bs["boutons"] == 0, str(bs))
    # `pg.content()` sérialise le DOM : chaque SVG en ligne y porte son
    # `xmlns="http://www.w3.org/2000/svg"`, qui est un identifiant d'espace de noms
    # et non une ressource — aucun navigateur ne le demande. Chercher « http:// »
    # dans le HTML rendait donc ce contrôle rouge dès qu'un schéma était dessiné
    # dans la page. On regarde maintenant ce que la page IRAIT CHERCHER : les
    # attributs de chargement, sans les hyperliens, qui eux ont le droit d'être
    # distants (règle d'or n°40, correction du 31/08/2026).
    distantes = pg.eval_on_selector_all(
        "[src], link[href], object[data], iframe[src], use[href]",
        "l=>l.map(e=>e.getAttribute('src')||e.getAttribute('href')||e.getAttribute('data'))"
        ".filter(u=>u && /^(https?:)?\/\//i.test(u))")
    t("séquence : hors ligne, aucune ressource distante (n°40)",
      "fonts.googleapis" not in pg.content() and not distantes, str(distantes))
    t("bandeau de tâches affiché (n°30)", "Séance 1" in pg.inner_text("#tachesBandeau"))
    # Les exercices insérés (atelier des représentations) apportent leurs propres zones : comptées à part.
    n_ta = pg.evaluate("document.querySelectorAll(\'textarea:not(.atelier-incruste textarea)\').length")
    n_et = pg.eval_on_selector_all("details.etayage:not(.atelier-incruste details)", "a=>a.length")
    # L'exercice « Mon premier raisonnement, puis ma révision » (#preuve-t1) vit dans un composant isolé (shadow DOM) que
    # Playwright traverse : ses deux zones ont leur aide propre — indice, puis démarche avec un début de phrase.
    aide = pg.evaluate("""() => { const v = (document.getElementById('preuve-t1') || {}).shadowRoot; if (!v) return null;
      return [v.querySelectorAll('textarea').length, !!v.querySelector('#aide #indice').textContent.trim(), !!v.querySelector('#aide #methode').textContent.trim()]; }""")
    t("exercice avant / après : ses deux zones ont un indice et une démarche (n°31)", aide in (None, [2, True, True]), str(aide))
    t("chaque zone de rédaction a sa version étayée (n°31)",
      n_ta >= 8 and n_et >= n_ta, f"{n_ta} zones / {n_et} étayages")
    i_ta = pg.eval_on_selector_all(".atelier-incruste textarea", "a=>a.length")
    i_et = pg.eval_on_selector_all(".atelier-incruste details.etayage", "a=>a.length")
    t("exercices insérés : chaque zone de rédaction a sa version étayée (n°31)",
      i_ta >= 1 and i_ta == i_et, f"{i_ta} zones / {i_et} étayages")
    t("chaque champ porte une étiquette (n°34)",
      pg.evaluate("[...document.querySelectorAll('select,textarea')].every(e=>!e.id||"
                  "document.querySelector(`label[for=\"${e.id}\"]`)||e.getAttribute('aria-label'))"))
    t("chaque figure a une alternative longue",
      pg.evaluate("[...document.querySelectorAll('.fig img')].every(i=>i.alt.length>120)"))
    # billet d'entrée : oriente sans sanctionner
    pg.click('[data-check="0"]'); pg.wait_for_timeout(150)
    t("billet d'entrée : oriente sans note (n°26)",
      "aucune note" in pg.inner_text("#fb0"), pg.inner_text("#fb0")[:60])
    # activité 1 complète
    pg.evaluate("['a1_1','a1_2','a1_3','a1_4','a1_5','a1_6','a1_7']"
                ".forEach(i=>{const g=document.getElementById(i);const m=[...document.scripts].map(x=>x.textContent).join('\\n').match(new RegExp(i+':\"([^\"]*)\"'));const r=m&&[...g.querySelectorAll('input[type=radio]')].find(x=>x.value===m[1]);if(!r)throw new Error('aucune proposition dans '+i);r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}));})")
    pg.click('[data-check="1"]'); pg.wait_for_timeout(150)
    t("activité 1 : les exercices de la bête à cornes sont exigés",
      "bête à cornes" in pg.inner_text("#fb1") and "0 / 5" in pg.inner_text("#progTxt"), pg.inner_text("#fb1")[-90:])
    # les deux exercices insérés en tête de l'activité 1 (atelier « Le besoin », 5e)
    exercice_insere(pg, "bc_5e_e1", "activité 1 : la bête à cornes du vélo-cargo")
    exercice_insere(pg, "bc_5e_e3", "activité 1 : choisir l'objet qui répond au besoin")
    pg.click('[data-check="1"]'); pg.wait_for_timeout(150)
    t("activité 1 : score parfait reconnu", "7 / 7" in pg.inner_text("#fb1"))
    t("progression mise à jour", "1 / 5" in pg.inner_text("#progTxt"))
    # verrou de rédaction : l'activité 2 refuse sans texte
    pg.click("#tab-s2"); pg.wait_for_timeout(150)
    pg.evaluate("['a2_1','a2_2','a2_3','a2_4','a2_5','a2_6']"
                ".forEach(i=>{const g=document.getElementById(i);const m=[...document.scripts].map(x=>x.textContent).join('\\n').match(new RegExp(i+':\"([^\"]*)\"'));const r=m&&[...g.querySelectorAll('input[type=radio]')].find(x=>x.value===m[1]);if(!r)throw new Error('aucune proposition dans '+i);r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}));})")
    pg.click('[data-check="2"]'); pg.wait_for_timeout(150)
    t("activité 2 : la justification écrite est exigée",
      "justification" in pg.inner_text("#fb2"), pg.inner_text("#fb2")[-60:])
    pg.fill("#a2_just", "Je prends la solution S1. Ses choix pèsent surtout sur l'utilisation, "
                        "parce que 18 Wh par km se répètent chaque jour pendant huit ans.")
    pg.click('[data-check="2"]'); pg.wait_for_timeout(150)
    t("activité 2 : validée une fois rédigée", "6 / 6" in pg.inner_text("#fb2"))
    # mode essentiel
    # n°298 : la page n'a plus de carte de référentiel ; le témoin est le nombre de corrections visibles
    avant = pg.locator("details.correction:visible").count()
    pg.click("#btnEssentiel"); pg.wait_for_timeout(150)
    t("mode essentiel masque les corrections, et la page n'a plus de carte de référentiel (n°29, n°298)",
      avant > 0 and not pg.is_visible("details.correction") and pg.locator(".referentiel-card").count() == 0)
    t("mode essentiel laisse les versions étayées visibles",
      pg.is_visible(".seance-panel.active details.etayage"))
    pg.click("#btnEssentiel")
    # sauvegarde
    pg.reload(); pg.wait_for_timeout(600)
    t("sauvegarde et restauration après rechargement",
      "1 / 5" in pg.inner_text("#progTxt") or "2 / 5" in pg.inner_text("#progTxt"))
    # innerText ignore les panneaux masqués : on interroge le document, pas l'affichage.
    contenu = pg.content()
    t("blocs de la règle n°4 présents",
      "Prêt·e à t'entraîner" in contenu and "Bonus (facultatif" in contenu)
    t("un seul bouton QCM",
      pg.eval_on_selector_all('a.btn.qcm',"a=>a.length")==1)
    t("pas de défilement horizontal à 1280 px",
      pg.evaluate("document.documentElement.scrollWidth<=window.innerWidth+1"))
    pg.set_viewport_size({"width":390,"height":844}); pg.wait_for_timeout(300)
    t("pas de défilement horizontal à 390 px",
      pg.evaluate("document.documentElement.scrollWidth<=window.innerWidth+2"))
    pg.set_viewport_size({"width":1280,"height":900})

    # 25/12 : les relevés déterminés et le dépôt déclaré sont distincts.
    ATT3 = {"a3_1":"parce qu'on ne change qu'une chose à la fois",
            "a3_2":"parce qu'une mesure seule peut être ratée",
            "a3_3":"rien : il compare deux conditions différentes, pas deux véhicules", "a3_4":"S3, le robot",
            "a3_5":"que, de ces deux-là, le plus lourd freine le plus long",
            "a3_6":"le rayon de braquage"}
    def verif3(conclusion, mesures, relues):
        return pg.evaluate("""([att, conc, mesures, relues])=>{
            for (const [id,v] of Object.entries(att)) document.getElementById(id).querySelectorAll('input[type=radio]').forEach(r=>r.checked=r.value===v);
            document.getElementById('a3_conc').value=conc;
            mesures.forEach((v,i)=>document.getElementById('a3_mesure_'+(i+1)).value=v);
            relues.forEach((v,i)=>document.getElementById('a3_relue_'+(i+1)).checked=v);
            return CHECKS[3](); }""", [ATT3, conclusion, mesures, relues])
    pg.goto(SEQ); pg.wait_for_timeout(300)
    bon = "S3 s’arrête le plus court. Conditions identiques. La pluie n’a pas été étudiée."
    t("activité 3 : trois distances exactes et relecture déclarée", verif3(bon,["3,2","5.8","1,60"],[True]*3)["valide"])
    t("activité 3 : mesures inventées refusées", not verif3("99 m, 88 m. "+"On ne sait pas pourquoi. "*8,["99","88","1,6"],[True]*3)["valide"])
    t("activité 3 : saisie ambiguë refusée", not verif3(bon,["3,2","5,8","1,6; 2,0"],[True]*3)["valide"])
    t("activité 3 : relecture incomplète refusée", not verif3(bon,["3,2","5,8","1,6"],[True,False,True])["valide"])
    def verif5(note, relues):
        return pg.evaluate("""([note, relues])=>{
            const att={a5_1:'S2, la fourgonnette',a5_2:"qu'une solution n'est bonne que pour un besoin donné"};
            for (const [id,v] of Object.entries(att)) document.getElementById(id).querySelectorAll('input[type=radio]').forEach(r=>r.checked=r.value===v);
            document.getElementById('a5_choix').value=note;
            relues.forEach((v,i)=>document.getElementById('a5_relue_'+(i+1)).checked=v);
            return CHECKS[5](); }""", [note,relues])
    t("activité 5 : chiffres répétés ne valent pas relecture", not verif5("12. "*45,[False]*4)["valide"])
    t("activité 5 : note concise déposée après relecture", verif5("S2 : 650 kg, 210 km. Limite 165 Wh/km. Protéger des embruns.",[True]*4)["valide"])

    errs.clear(); pg.goto(QCM); pg.wait_for_timeout(600)
    t("QCM : aucune erreur JS", not errs, str(errs))
    t("QCM : hors ligne (n°40)", "fonts.googleapis" not in pg.content())
    t("QCM : 30 questions", pg.evaluate("QUESTIONS.length")==30)
    t("QCM : 7 illustrées avec alternative longue",
      pg.evaluate("QUESTIONS.filter(q=>q.img).length")==7
      and pg.evaluate("QUESTIONS.filter(q=>q.img).every(q=>q.img.alt.length>80)"))
    rep = pg.evaluate("QUESTIONS.reduce((a,q)=>(a[q.r]=(a[q.r]||0)+1,a),{})")
    t("QCM : bonnes réponses réparties sur A/B/C/D", min(rep.values())>=7, str(rep))
    t("QCM : aucune réfutation en face de la bonne réponse",
      pg.evaluate("QUESTIONS.every(q=>q.d[q.r]==='')"))
    t("QCM : chaque distracteur réfuté",
      pg.evaluate("QUESTIONS.every(q=>q.d.filter((x,i)=>i!==q.r).every(x=>x&&x.length>20))"))
    t("QCM : les quatre codes sont couverts",
      set(pg.evaluate("[...new Set(QUESTIONS.map(q=>q.c))]"))=={"C3.1","C3.2","C3.3","C3.4"})
    t("QCM : les cinq champs de correction sont remplis",
      pg.evaluate("QUESTIONS.every(q=>q.expl&&q.ex&&q.err&&q.ret&&q.n)"))
    b.close()

print(f"\n{sum(1 for _,o in res if o)} / {len(res)} tests passés")
sys.exit(0 if all(o for _,o in res) else 1)
