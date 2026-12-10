# -*- coding: utf-8 -*-
"""Contrôles réellement exécutés sur l'atelier de planification (règle n°43).

Ne déclare que ce qui a été lancé : chaque ligne imprimée correspond à une
assertion qui vient de passer, sur la page telle qu'elle est engagée.
"""
import json
import pathlib
import re
import sys

from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).resolve().parent
PAGES = [D / ("atelier_%s_C7.1_planification_taches.html" % n) for n in ("5e","4e","3e")]
# Onglets attendus, page par page : un onglet disparu (ou en trop) doit faire échouer le banc.
ONGLETS = {"5e": ["p5", "gp", "pm"], "4e": ["p4", "gp", "pm"], "3e": ["p3", "gp", "pm"]}
COR = json.loads((D / "_corrige_calcule.json").read_text(encoding="utf-8"))
P5, P4, P3 = COR["indicateur-rangement-hall"], COR["jardin-connecte-brooklyn"], COR["capteur-confort-ny"]
JALON4 = sorted(P4["libelle"])[-1]
faits = []


def ok(msg):
    faits.append(msg)
    print("  ✔ " + msg)


def main():
    for niveau, page in zip(("5e", "4e", "3e"), PAGES):
        print("── page %s" % niveau)
        verifier(niveau, page)
    print("\n%d contrôles exécutés, %d réussis." % (len(faits), len(faits)))
    return 0


def verifier(niveau, PAGE):
    src = PAGE.read_text(encoding="utf-8")

    # ── statique
    for n in range(1, 6):
        m = re.search(r'src="(Images/ganttproject_%d[^"]+)"' % n, src)
        assert m, "image %d absente du HTML" % n
        assert (D / m.group(1)).exists(), "fichier %s absent du disque" % m.group(1)
    ok("les cinq captures sont référencées ET présentes sur le disque")

    for m in re.finditer(r"<img\b[^>]*>", src):
        assert 'alt="' in m.group(0) and len(re.search(r'alt="([^"]*)"', m.group(0)).group(1)) > 120, \
            "une image sans alternative textuelle longue : " + m.group(0)[:80]
    ok("chaque image porte une alternative textuelle qui la DÉCRIT (règle n°1)")

    assert "Prêt" in src and "qcm_C7.1_planification_taches.html" in src
    # Le bouton « Ouvrir le QCM » : un seul (règle n°4). Le lien de la barre de navigation harmonisée
    # (« 🧠 Le QCM ») est un autre lien, voulu : il se vérifie à part (05/10/2026, le « == 1 » comptait les deux).
    assert len(re.findall(r'<a class="btn qcm" href="qcm_C7.1_planification_taches.html"', src)) == 1
    ok("un seul bouton QCM dans toute la page (règle n°4)")
    # « QCM » peut y porter son infobulle (n°44, barre de navigation en dernier recours, 22/11/2026).
    assert len(re.findall(r'<a href="qcm_C7.1_planification_taches.html">[^<]*Le (?:<abbr [^>]*>)?QCM', src)) == 1
    ok("la barre de navigation pointe aussi vers le QCM (un lien, hors bouton)")
    assert "Bonus (facultatif" in src
    ok("le bloc Bonus est présent, annoncé hors parcours obligatoire")
    i_bilan, i_qcm, i_bonus = src.index("Bilan —"), src.index("Prêt"), src.index("Bonus (facultatif")
    # Règles d'or n°4, n°301, n°306 : Bonus → Bilan → renvoi au QCM. L'ancien ordre (bilan → QCM → bonus) était
    # vérifié ici tel que le générateur l'écrivait ; l'audit du 22/11/2026 l'a corrigé dans `build_atelier.py`.
    assert i_bonus < i_bilan < i_qcm, "l'ordre Bonus → Bilan → QCM n'est pas respecté (n°306)"
    ok("l'ordre Bonus → Bilan → entraînement ferme la page (règles n°4 et n°306)")

    assert "230" not in src and "secteur" not in src.lower()
    ok("aucune mention du secteur : l'activité est en papier et en logiciel")

    # tolérés, parce qu'ils ne chargent rien : l'espace de noms des SVG construits en JavaScript, et le LIEN vers la
    # licence CC BY-NC-SA du pied de page (posé sur tout le site ; un lien n'est pas un appel réseau)
    reseau = src.replace("http://www.w3.org/2000/svg", "").replace(
        'href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr"', "")
    assert "http://" not in reseau and "https://" not in reseau
    ok("aucun appel réseau : la page fonctionne hors ligne (règle n°40)")

    # ── dynamique
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pg = nav.new_page()
        erreurs = []
        pg.on("pageerror", lambda e: erreurs.append(str(e)))
        pg.on("console", lambda m: erreurs.append(m.text) if m.type == "error" else None)
        pg.goto(PAGE.as_uri())
        pg.wait_for_timeout(300)
        assert not erreurs, "erreurs JS : %s" % erreurs
        ok("aucune erreur JavaScript au chargement")

        # onglets : exactement ceux attendus pour ce niveau, chacun ouvre son panneau
        presents = pg.eval_on_selector_all("[id^='tab-']", "l=>l.map(e=>e.id.slice(4))")
        assert sorted(presents) == sorted(ONGLETS[niveau]),             "onglets de la page %s : %s au lieu de %s" % (niveau, sorted(presents), sorted(ONGLETS[niveau]))
        for p in ONGLETS[niveau]:
            pg.click("#tab-" + p)
            assert pg.eval_on_selector("#" + p, "e=>e.classList.contains('active')"), "panneau %s fermé" % p
        ok("%s : les onglets %s sont les seuls présents et s'ouvrent" % (niveau, ", ".join(ONGLETS[niveau])))

        # verrou expérientiel : la bonne réponse ne suffit pas sans les bandes
        pg.click("#tab-pm")
        if niveau == "5e":
            # 5e — SUIVRE : l'activité 1 met à plat le planning FOURNI et y fait lire trois dates
            # (audit du 10/12/2026 : elle faisait inventer un planning, geste de 3e)
            assert pg.locator("#a1_taches").count() == 0, "la 5e écrit encore son propre planning"
            justes = {"a1_5_1": str(P5["debut_au_plus_tot"]["D"] + 1),
                      "a1_5_2": str(P5["debut_au_plus_tot"]["E"] + P5["duree_tache"]["E"]),
                      "a1_5_3": str(P5["duree_totale"])}
            for k, v in justes.items():
                pg.select_option("#" + k, label=v)
        else:
            assert "Prends <b>ton</b> projet" not in src
            pg.fill("#a1_taches",
                    "Câbler le capteur — 2 séances — après : choisir les grandeurs\n"
                    "Fabriquer le support — 3 séances — après : choisir les grandeurs\n"
                    "Écrire le programme — 2 séances — après : relever les besoins\n"
                    "Le jardin s'arrose seul — jalon, aucune durée")
        pg.click('[data-check="1"]')
        assert "class" in pg.eval_on_selector("#fb1", "e=>e.outerHTML")
        assert not pg.evaluate("window.__valid['1']"), "validé sans avoir découpé les bandes"
        ok("le verrou expérientiel tient : sans les bandes découpées, rien n'est validé")

        pg.select_option("#exp_bandes", index=2)
        pg.click('[data-check="1"]')
        assert pg.evaluate("window.__valid['1']"), "toujours pas validé alors que tout est fait"
        ok("une fois les bandes déclarées faites, l'activité 1 se valide")

        if niveau == "5e":
            pg.select_option("#a1_5_2", label=str(P5["debut_au_plus_tot"]["E"] + 1))   # le début, pas la fin
            pg.click('[data-check="1"]')
            assert not pg.evaluate("window.__valid['1']"), "une date fausse lue sur la frise passe"
            ok("5e : une date mal lue sur la frise est refusée (aucune tolérance)")
            pg.select_option("#a1_5_2", label=justes["a1_5_2"])
            pg.click('[data-check="1"]')
            assert pg.evaluate("window.__valid['1']")

        if niveau == "4e":
            # les dates au plus tôt : les réponses justes viennent du corrigé calculé
            pg.click("#tab-p4")
            # 4e — ORGANISER : la colonne des antériorités est à remplir (audit du 10/12/2026)
            def ant(i):
                a = sorted(P4["anteriorite"][i])
                return a[0] if len(a) == 1 else ", ".join(a[:-1]) + " et " + a[-1]
            menus = [i for i in sorted(P4["libelle"]) if P4["anteriorite"][i]]
            assert pg.locator("[id^='p4a_']").count() == len(menus), "une ligne de contrainte n'a pas son menu"
            for i in menus:
                pg.select_option("#p4a_" + i, label=ant(i))
            pg.select_option("#p4_1", label="une seule : A")
            pg.select_option("#p4_2", label="C et E")
            pg.select_option("#p4_3", label="qu'elle peut être écrite très tôt, pendant que d'autres câblent ou fabriquent")
            for i in sorted(P4["libelle"]):
                if i in ("A", JALON4):
                    continue
                pg.select_option("#p4d_" + i, label=str(P4["debut_au_plus_tot"][i] + 1))
            pg.select_option("#p4_fin", label=str(P4["duree_totale"]))
            pg.fill("#p4_para",
                    "C et E peuvent avancer en même temps parce qu'elles n'attendent que B "
                    "et qu'aucune contrainte ne les relie entre elles.\n"
                    "Dans mon groupe, deux élèves câblent le capteur pendant que les deux autres "
                    "fabriquent le support étanche.")
            pg.click('[data-check="3"]')
            assert pg.evaluate("window.__valid['3']"), pg.inner_text("#fb3")
            ok("les dates au plus tôt du corrigé calculé sont bien celles que la page accepte")

            # une seule date fausse doit faire échouer
            faux = str(P4["debut_au_plus_tot"]["E"] + 3)
            pg.select_option("#p4d_E", label=faux)
            pg.click('[data-check="3"]')
            assert not pg.evaluate("window.__valid['3']"), "une date fausse passe quand même"
            ok("une date fausse est refusée — le vérificateur vérifie vraiment")
            pg.select_option("#p4d_E", label=str(P4["debut_au_plus_tot"]["E"] + 1))
            pg.select_option("#p4a_D", label="C")      # l'ordre de la liste pris pour une contrainte
            pg.click('[data-check="3"]')
            assert not pg.evaluate("window.__valid['3']"), "une contrainte fausse passe quand même"
            ok("une contrainte fausse (« D attend C », la tâche du dessus) est refusée")

        if niveau == "3e":
            # 3e : le chemin le plus long proposé est celui que calcule le script
            pg.click("#tab-p3")
            pg.select_option("#p3_3", label=" → ".join(P3["chemin"]))
            assert pg.input_value("#p3_3") == " → ".join(P3["chemin"])
            ok("le chemin le plus long offert en réponse est exactement celui du calcul")
            opts1 = pg.eval_on_selector_all("#p3_1 option", "l=>l.map(o=>o.textContent).filter(t=>!t.startsWith('—'))")
            assert len(opts1) == len(set(opts1)) == 4, "menu de la durée : %s" % opts1
            assert "ne dure-t-il pas" not in src, "la question de la somme souffle encore la réponse"
            ok("3e : le menu de la durée propose quatre nombres différents, la somme ne souffle plus rien")

        # sauvegarde / restauration
        champ = "#a1_5_1" if niveau == "5e" else "#a1_taches"
        avant = pg.input_value(champ)
        pg.reload()
        pg.wait_for_timeout(300)
        assert pg.input_value(champ) == avant, "la sauvegarde locale ne revient pas"
        assert pg.evaluate("window.__valid['1']") is True
        ok("les réponses et les validations reviennent après rechargement")

        # mode essentiel — n°298 (28/10/2026) : la page n'a plus de carte de référentiel ; le témoin est la
        # carte « Deux noms pour le même dessin », visible avant, masquée après, comme l'était le référentiel
        assert pg.locator(".referentiel-card").count() == 0, "la page porte encore une carte de référentiel (n°298)"
        assert pg.is_visible("#deux-noms"), "la carte « Deux noms pour le même dessin » n'est pas visible"
        pg.click("#btnEssentiel")
        assert pg.eval_on_selector("body", "e=>e.classList.contains('essentiel')")
        assert pg.eval_on_selector("#deux-noms", "e=>getComputedStyle(e).display==='none'")
        assert not pg.is_visible("details.correction")
        ok("le mode essentiel masque bien les compléments et les corrections (la page n'a plus de référentiel, n°298)")

        # impression : aucun panneau caché
        pg.emulate_media(media="print")
        caches = pg.eval_on_selector_all(
            ".seance-panel", "l=>l.filter(e=>getComputedStyle(e).display==='none').length")
        assert caches == 0, "%d panneaux resteraient invisibles à l'impression" % caches
        ok("à l'impression, aucun panneau n'est caché")

        nav.close()


if __name__ == "__main__":
    sys.exit(main())
