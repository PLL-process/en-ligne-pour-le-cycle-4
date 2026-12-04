# -*- coding: utf-8 -*-
"""Banc de l'entraînement « Bit par bit — binaire et hexadécimal » (3e_C4.5).

    python3 tests_3e_C4.5_binaire_hexadecimal.py

Joue la page dans Chromium (Playwright), telle que le navigateur la rend : d'abord la page complète (ce qu'un robot de
test reçoit), puis la page telle qu'un élève la reçoit, mode mission allumé. Les réponses attendues des 20 exercices
sont RECALCULÉES ici, sans lire le champ `answer` de la page.

Sortie : 0 tout est juste · 1 au moins un point faux · 2 rien n'a pu être vérifié (Playwright ou la page manquent) —
règle d'or n°299.
"""
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
PAGE = ICI / "entrainement_3e_C4.5_binaire_et_hexadecimal.html"

try:
    from playwright.sync_api import sync_playwright
except Exception as e:  # noqa: BLE001
    print("EN PANNE : Playwright manque (%s) — rien n'a été vérifié." % e)
    sys.exit(2)
if not PAGE.is_file():
    print("EN PANNE : la page manque — %s" % PAGE)
    sys.exit(2)

POINTS = []


def point(nom, vrai, detail=""):
    POINTS.append(bool(vrai))
    print(("✔ " if vrai else "✘ ") + nom + ((" — " + str(detail)) if detail and not vrai else ""))


# Les 20 réponses, recalculées : (identifiant, valeur attendue)
ATTENDU = {
    "b1": str(int("0101", 2)), "b2": str(int("1011", 2)), "b3": str(int("1101", 2)), "b4": format(9, "b"),
    "b5": format(22, "b"), "b6": str(int("10100101", 2)), "b7": format(255, "08b"), "b8": str(int("01000000", 2)),
    "b9": format(128, "08b"), "b10": str(int("00101010", 2)),
    "h1": str(int("A", 16)), "h2": str(int("F", 16)), "h3": str(int("1A", 16)), "h4": format(47, "X"),
    "h5": format(100, "X"), "h6": format(255, "X"), "h7": format(int("AC", 16), "08b"),
    "h8": format(int("01111011", 2), "X"), "h9": str(int("FFF", 16)), "h10": format(60, "X"),
}
VISIBLES = "[...document.querySelectorAll('main > section')].filter(s => s.getClientRects().length).map(s => s.id || s.getAttribute('aria-labelledby'))"
DEBORDE = "document.documentElement.scrollWidth - document.documentElement.clientWidth"
CLE = "bit-par-bit-v1"

with sync_playwright() as pw:
    nav = pw.chromium.launch()

    # ── A. La page complète ────────────────────────────────────────────────────────────────────────────────────────
    ctx = nav.new_context(viewport={"width": 1280, "height": 900})
    p = ctx.new_page()
    erreurs = []
    p.on("pageerror", lambda e: erreurs.append(str(e)))
    p.on("console", lambda m: erreurs.append(m.text) if m.type == "error" else None)
    p.on("requestfailed", lambda r: erreurs.append("requête : " + r.url))
    p.goto(PAGE.as_uri())
    p.wait_for_timeout(300)

    ex = p.evaluate("ModuleNumeration.exercises.map(e => ({id: e.id, group: e.group, answer: e.answer, hint: e.hint, correction: e.correction}))")
    point("20 exercices : 10 en binaire, 10 en hexadécimal",
          len(ex) == 20 and sum(e["group"] == "binary" for e in ex) == 10 and sum(e["group"] == "hex" for e in ex) == 10)
    faux = [e["id"] for e in ex if ATTENDU.get(e["id"]) != e["answer"]]
    point("les 20 réponses attendues sont celles que le calcul donne", not faux, faux)
    point("chaque exercice a son indice et sa correction rédigée", all(e["hint"] and len(e["correction"]) > 15 for e in ex))

    note = "(a) => ModuleNumeration.gradeAnswers(a).score"
    justes = dict(ATTENDU)
    point("barème : tout juste 20 / 20, rien 0 / 20, les 10 premiers 10 / 20",
          [p.evaluate(note, justes), p.evaluate(note, {}), p.evaluate(note, {k: v for k, v in list(justes.items())[:10]})] == [20, 0, 10])
    point("une réponse juste écrite en minuscules, avec des espaces ou des zéros devant, compte",
          p.evaluate(note, {"h4": " 2f ", "h7": "1010 1100", "b4": "00001001", "b1": "05"}) == 4)
    point("un zéro seul ou un champ vide ne compte pas", p.evaluate(note, {"b4": "0", "b1": "0000", "h1": "  "}) == 0)
    point("niveaux de maîtrise : 0-4, 5-9, 10-14, 15-20",
          p.evaluate("[0,4,5,9,10,14,15,20].map(n => ModuleNumeration.masteryForScore(n).key)")
          == ["insufficient", "insufficient", "fragile", "fragile", "satisfactory", "satisfactory", "very-good", "very-good"])

    # « À quoi ça sert ? »
    ordre = p.evaluate("[...document.querySelectorAll('main > section')].map(s => s.id || '')")
    point("« À quoi ça sert ? » vient juste après l'accueil, avant le cours", ordre[:3] == ["accueil", "a-quoi-ca-sert", "cours-binaire"], ordre)
    for canal, v in (("r", "255"), ("g", "165"), ("b", "0")):
        p.fill("#col-%s-num" % canal, v)
    point("couleur : 255, 165, 0 donne #FFA500, ses 3 octets, la pastille orange et le message du défi",
          [p.inner_text("#col-hex"), p.inner_text("#col-bin"), p.evaluate("getComputedStyle(document.querySelector('#col-swatch')).backgroundColor")]
          == ["#FFA500", "11111111 10100101 00000000", "rgb(255, 165, 0)"] and "FFA500" in p.inner_text("#color-challenge-feedback"))
    p.click("[data-color='0,0,255']")
    point("couleur : « Bleu pur » donne #0000FF et retire le message du défi",
          p.inner_text("#col-hex") == "#0000FF" and p.inner_text("#color-challenge-feedback") == "")
    p.locator("#col-r").fill("17")
    point("couleur : le curseur et la case du même canal restent d'accord", [p.inner_text("#col-hex"), p.input_value("#col-r-num")] == ["#1100FF", "17"])
    p.fill("#name-input", "Zoé")
    lignes = p.evaluate("[...document.querySelectorAll('#name-rows tr')].map(r => [...r.cells].map(c => c.textContent))")
    point("prénom : « Zoé » donne 3 lignes, et é = 233 = 11101001 = E9",
          len(lignes) == 3 and lignes[2] == ["é", "233", "11101001", "E9"] and "3 octets = 24 bits" in p.inner_text("#name-summary"), lignes)
    p.fill("#name-input", "😀")
    point("prénom : un emoji est annoncé « plus d'un octet », sans faux code", "plus d’un octet" in p.inner_text("#name-rows"))
    p.fill("#name-input", "<b>x</b>")
    point("prénom : ce qui est tapé reste du texte (aucune balise créée)", p.locator("#name-rows b").count() == 0)
    p.fill("#name-input", "")
    point("prénom : un champ vide le dit", "au moins une lettre" in p.inner_text("#name-summary"))
    p.fill("#dl-speed", "80")
    p.fill("#dl-size", "40")
    point("téléchargement : 80 mégabits par seconde et 40 gigaoctets donnent 4 000 secondes, environ 1 h 07 min",
          "10 mégaoctets par seconde" in p.inner_text("#dl-result") and "1 h 07 min" in p.inner_text("#dl-result"))
    p.fill("#dl-size", "2,5")
    p.fill("#dl-speed", "300")
    point("téléchargement : la virgule française est lue (2,5 gigaoctets à 300 mégabits par seconde : 67 secondes)", "67 secondes" in p.inner_text("#dl-result"))
    p.fill("#dl-speed", "abc")
    point("téléchargement : une saisie fausse le dit", "plus grands que 0" in p.inner_text("#dl-result"))

    # le laboratoire et le convertisseur
    for poids in ("8", "2", "1"):
        p.click(".bit-control[data-weight='%s']" % poids)
    point("laboratoire 8 bits : 8 + 2 + 1 donne 00001011, 11 et 0B",
          [p.inner_text("#binary-output"), p.inner_text("#decimal-output"), p.inner_text("#hex-output")] == ["00001011", "11", "0B"])
    p.fill("#conv-hex", "FF")
    point("convertisseur : FF donne 255 et 11111111", [p.input_value("#conv-dec"), p.input_value("#conv-bin")] == ["255", "11111111"])
    p.fill("#conv-dec", "256")
    point("convertisseur : 256 est refusé (0 à 255)", "entre 0 et 255" in p.inner_text("#converter-feedback"))

    # la partie complète : 20 réponses, la note, la remise à zéro
    saisie = dict(ATTENDU)
    saisie["b4"], saisie["h4"] = "00001001", "2f"
    for k, v in saisie.items():
        p.fill("#answer-" + k, v)
    point("le compteur suit la saisie", p.inner_text("#answered-count") == "20 réponses sur 20")
    p.click("#exercise-form button[type=submit]")
    p.wait_for_timeout(700)
    point("correction : 20 / 20, « Très bonne maîtrise », 20 corrections affichées",
          [p.inner_text("#score-value"), p.inner_text("#mastery-label"), p.locator(".exercise.correct").count(),
           p.locator(".exercise .correction:not([hidden])").count()] == ["20/20", "Très bonne maîtrise", 20, 20])
    p.fill("#answer-b6", "160")
    p.fill("#answer-h7", "")
    p.click("#exercise-form button[type=submit]")
    p.wait_for_timeout(700)
    point("correction : une erreur et un blanc donnent 18 / 20, et la réponse attendue s'affiche",
          p.inner_text("#score-value") == "18/20" and p.locator(".exercise.incorrect").count() == 2 and "165" in p.inner_text("#correction-b6"))
    p.check("#save-toggle")
    point("sauvegarde : rien n'est gardé avant de l'activer, puis la clé existe", p.evaluate("localStorage.getItem('%s') !== null" % CLE))
    p.reload()
    p.wait_for_timeout(300)
    point("sauvegarde : au rechargement, les réponses reviennent", p.input_value("#answer-b2") == "11" and p.is_checked("#save-toggle"))
    p.click("#btnReset")
    etat = p.evaluate("""() => ({cle: localStorage.getItem('%s'), reponses: [...document.querySelectorAll('.exercise input')].filter(i => i.value).length,
        note: !!document.querySelector('#result-panel.visible'), couleur: document.querySelector('#col-hex').textContent,
        prenom: document.querySelector('#name-input').value, bits: document.querySelector('#binary-output').textContent,
        garde: document.querySelector('#save-toggle').checked})""" % CLE)
    point("« Recommencer à zéro » efface tout : réponses, note, sauvegarde, et les essais reviennent au départ",
          etat == {"cle": None, "reponses": 0, "note": False, "couleur": "#2A7FD4", "prenom": "Léa", "bits": "00000000", "garde": False}, etat)

    # ce que la page dit du programme, et ses mentions
    comp = p.inner_text("#competences")
    point("compétences : 3e_C4.5, 3e_C4.6, domaine 1.3 du socle et CRCN 1.3 Traiter des données, en toutes lettres",
          all(t in comp for t in ("3e_C4.5", "3e_C4.6", "Représenter sous forme de données les informations de diverses natures",
                                  "langages mathématiques, scientifiques et informatiques", "CRCN 1.3 Traiter des données")))
    lien = p.get_attribute("#competences a[href*='sequence_3e_C4.3']", "href")
    point("le lien vers la séquence « Station d'alerte cyclonique » mène à un fichier qui existe", bool(lien) and (ICI / lien).is_file(), lien)
    point("mention de licence et note « ordinateur partagé » présentes",
          p.locator("[data-licence='cc-by-nc-sa']").count() == 1 and p.locator("[data-note='poste-partage']").count() == 1)
    largeurs = {}
    for w in (1280, 390, 320):
        p.set_viewport_size({"width": w, "height": 844})
        p.wait_for_timeout(120)
        largeurs[w] = p.evaluate(DEBORDE)
    point("aucun défilement de côté à 1 280, 390 et 320 px", not any(largeurs.values()), largeurs)

    # l'impression
    p.set_viewport_size({"width": 1280, "height": 900})
    p.emulate_media(media="print")
    pdf = p.pdf(format="A4", margin={"top": "10mm", "bottom": "10mm", "left": "10mm", "right": "10mm"}, print_background=True)
    pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf))
    point("impression : la page vierge tient sur 8 pages A4 au plus", 0 < pages <= 8, "%d page(s)" % pages)
    point("aucune erreur JavaScript, aucune requête échouée, page complète", not erreurs, erreurs[:3])
    ctx.close()

    # ── B. La page telle qu'un élève la reçoit : mode mission allumé ──────────────────────────────────────────────
    for largeur in (390, 1280):
        ctx = nav.new_context(viewport={"width": largeur, "height": 844})
        ctx.add_init_script("Object.defineProperty(Navigator.prototype, 'webdriver', {get: () => false});")
        p = ctx.new_page()
        erreurs = []
        p.on("pageerror", lambda e: erreurs.append(str(e)))
        p.goto(PAGE.as_uri())
        p.wait_for_timeout(500)
        nom = "mode mission, %d px : " % largeur
        point(nom + "un écran à la fois, l'accueil d'abord, 9 écrans", p.evaluate(VISIBLES) == ["accueil"] and p.locator(".ms-pas").count() == 9,
              [p.evaluate(VISIBLES), p.locator(".ms-pas").count()])
        p.click("a.button[href='#a-quoi-ca-sert']")
        p.wait_for_timeout(300)
        point(nom + "un lien de la page mène à l'écran de sa partie", p.evaluate(VISIBLES) == ["a-quoi-ca-sert"])
        for _ in range(4):
            p.click("#msSuiv")
            p.wait_for_timeout(120)
        point(nom + "« Suivant » mène jusqu'aux 20 exercices", p.evaluate(VISIBLES) == ["exercices"])
        for k, v in ATTENDU.items():
            p.fill("#answer-" + k, v)
        p.locator("#exercise-form button[type=submit]").scroll_into_view_if_needed()
        p.wait_for_timeout(200)
        dessus = p.evaluate("""() => { const b = document.querySelector('#exercise-form button[type=submit]'), r = b.getBoundingClientRect();
            const e = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return e === b || b.contains(e); }""")
        point(nom + "le bouton « Corriger » n'est pas recouvert par la barre du mode", dessus)
        p.click("#exercise-form button[type=submit]")
        p.wait_for_timeout(800)
        point(nom + "après la correction, l'écran du bilan s'ouvre avec la note",
              p.evaluate(VISIBLES) == ["bilan"] and p.locator("#result-panel").is_visible() and p.inner_text("#score-value") == "20/20")
        p.click("#msQuitter")
        p.wait_for_timeout(300)
        point(nom + "« Page complète » rend toute la page", len(p.evaluate(VISIBLES)) == 9)
        point(nom + "aucun défilement de côté, aucune erreur JavaScript", p.evaluate(DEBORDE) == 0 and not erreurs, erreurs[:3])
        ctx.close()
    nav.close()

if not POINTS:
    print("EN PANNE : aucun point joué.")
    sys.exit(2)
print("\n%d / %d points justes" % (sum(POINTS), len(POINTS)))
sys.exit(0 if all(POINTS) else 1)
