#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests_proposer_relief.py — le banc de proposer_relief.py (audit du gras, propositions, application).

Autonome : Python 3, bibliothèque standard, aucun réseau, aucun fichier du dépôt (tout est écrit dans un dossier
temporaire). Une heuristique se trompe dans les deux sens (n°277) : chaque proposition a son cas « proposé » et
son cas « non proposé », et l'application a ses refus.

    python3 _outils/relief/tests_proposer_relief.py     # « N / N », code 0 si tout passe, 1 sinon
"""
import io
import json
import os
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proposer_relief as pr  # noqa: E402

CAS = []
VOC = [{"mot": "capteur", "formes": ["capteurs"], "definition": "Il mesure une grandeur.", "seance": "s1", "source": "banc"},
       {"mot": "table de suivi", "formes": ["tables de suivi"], "definition": "Un tableau.", "seance": "s1", "source": "banc"}]


def cas(f):
    CAS.append(f)
    return f


def page(corps):
    return "<!doctype html><html lang=\"fr\"><head><title>t</title></head><body>\n%s\n</body></html>\n" % corps


def index():
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "vocabulaire_banc.json")
        with open(f, "w", encoding="utf-8") as h:
            json.dump(VOC, h)
        return pr.lire_vocabulaire([f])


def fil(corps):
    """Les gras du fil du texte, avec leur proposition."""
    return [(e["texte"], e["proposition"]) for e in pr.lire(page(corps), index())["gras"] if e["position"] == "fil"]


def jouer(corps, *args):
    """Applique des décisions à une page écrite dans un dossier temporaire : (code, page écrite, sortie)."""
    with tempfile.TemporaryDirectory() as d:
        chemin = os.path.join(d, "sequence_banc.html")
        with open(chemin, "w", encoding="utf-8") as h:
            h.write(page(corps))
        with open(os.path.join(d, "vocabulaire_banc.json"), "w", encoding="utf-8") as h:
            json.dump(VOC, h)
        sortie = io.StringIO()
        with redirect_stdout(sortie), redirect_stderr(sortie):
            code = pr.main(["appliquer", chemin] + list(args))
        with open(chemin, encoding="utf-8") as h:
            return code, h.read(), sortie.getvalue()


PHRASE = "<p>Dans ce montage que tu vois ici, le <b>capteur</b> mesure la lumière du jour.</p>"


# ------------------------------------------------------------------------------------------------ positions, zones
@cas
def structure_tete_et_fil():
    r = pr.lire(page("<h2><b>Titre</b></h2><p><b>À retenir :</b> le mot vient ensuite et encore <b>ici</b>.</p>"))
    assert [e["position"] for e in r["gras"]] == ["structure", "tête", "fil"], [e["position"] for e in r["gras"]]


@cas
def titre_par_classe_est_une_structure():
    r = pr.lire(page('<p class="doc-titre">La variable : une boîte dans la <b>mémoire</b></p>'))
    assert r["gras"][0]["position"] == "structure"


@cas
def zone_par_la_classe_d_un_ancetre():
    r = pr.lire(page('<div class="retenir"><p>un deux trois quatre <b>mot</b></p></div>'
                     '<details class="correction"><p>un deux trois quatre <b>réponse</b></p></details>'
                     '<p>un deux trois quatre <b>ailleurs</b></p>'))
    assert [e["zone"] for e in r["gras"]] == ["à retenir", "correction", "texte"], [e["zone"] for e in r["gras"]]


@cas
def bloc_d_outil_reconnu_et_ecarte():
    corps = ('<!-- questions-394 « a1 » : début (questions.py) -->\n<p>un deux trois quatre <b>dedans</b></p>\n'
             '<!-- questions-394 « a1 » : fin -->\n<p>un deux trois quatre <b>dehors</b></p>')
    r = pr.lire(page(corps))
    assert [(e["texte"], bool(e["bloc"]), e["proposition"]) for e in r["gras"]] == [("dedans", True, "·"), ("dehors", False, "?")]
    assert len(r["blocs"]) == 1 and r["blocs"][0][2] == "questions-394"


@cas
def bloc_sans_fin_n_avale_pas_la_page():
    r = pr.lire(page('<!-- truc : début -->\n<p>un deux trois quatre <b>libre</b></p>'))
    assert not r["blocs"] and not r["gras"][0]["bloc"]


@cas
def carte_posee_par_un_outil_sans_marqueurs():
    corps = ('<section class="card trois-lignes"><ul><li>Ce que tu vas voir ici : le <b>capteur</b> et la suite.</li></ul></section>'
             + PHRASE)
    r = pr.lire(page(corps), index())
    fil_ = [(e["texte"], e["proposition"], bool(e["bloc"])) for e in r["gras"] if e["position"] == "fil"]
    assert fil_ == [("capteur", "·", True), ("capteur", "n", False)], fil_
    code, apres, _ = jouer(corps)
    assert code == 0 and "voir ici : le <b>capteur</b> et" in apres, "la carte reste telle que ses données la posent"


# ------------------------------------------------------------------------------------------------ propositions
@cas
def notion_a_la_premiere_rencontre_puis_retrait():
    assert fil(PHRASE + "<p>Plus loin dans le texte, ce même <b>capteur</b> revient encore.</p>") == [("capteur", "n"), ("capteur", "-")]


@cas
def notion_une_fois_de_plus_dans_a_retenir():
    corps = PHRASE + '<div class="retenir"><p>Ce qu\'il faut garder : le <b>capteur</b> mesure.</p></div>'
    assert fil(corps) == [("capteur", "n"), ("capteur", "n")]


@cas
def mot_du_vocabulaire_dans_une_correction_reste_gras():
    assert fil('<details class="correction"><p>La bonne réponse est le <b>capteur</b> ici.</p></details>') == [("capteur", "=")]


@cas
def mot_hors_vocabulaire_n_est_pas_une_notion():
    assert fil("<p>Dans ce montage que tu vois, le <b>boîtier</b> protège la carte.</p>") == [("boîtier", "?")]


@cas
def negation_courte_et_negation_longue():
    r = fil("<p>Ici le moteur du portail <b>n'agit pas</b> tout seul.</p>"
            "<p>Ici le moteur du portail <b>ne peut jamais agir sans son relais</b> du tout.</p>")
    assert r == [("n'agit pas", "v"), ("ne peut jamais agir sans son relais", "?")], r


@cas
def pas_a_pas_n_est_pas_une_negation():
    assert fil("<p>Regarde bien le bouton nommé <b>Pas à pas</b> sous l'éditeur.</p>") == [("Pas à pas", "?")]


@cas
def verbe_de_consigne_et_mot_ordinaire():
    r = fil('<div class="consigne">Dans le tableau du haut, <b>compare</b> les deux <b>lignes</b>.</div>')
    assert r == [("compare", "c"), ("lignes", "?")], r


@cas
def un_nom_qui_ressemble_a_un_verbe_n_est_pas_une_consigne():
    # 24/12/2026, 3e_C6.1 : « tout se joue dans le programme » sortait en consigne
    assert fil('<div class="consigne">Ici, tout se joue dans le <b>programme</b> de la station.</div>') == [("programme", "?")]


@cas
def libelle_de_logiciel_et_citation_restent():
    r = fil("<p>Dans le menu du haut, clique <b>Fichier</b> puis <b>« ▶ Étape suivante »</b> et <b>▶ Exécuter</b>.</p>")
    assert [p for _, p in r] == ["=", "=", "="], r


@cas
def phrase_en_gras_en_tete_de_ligne_est_listee():
    r = pr.lire(page("<p><b>Un programme n'est pas fini quand il marche une fois</b> : il faut le tester.</p>"))
    e = r["gras"][0]
    assert e["position"] == "tête" and e["phrase_en_tete"] and e["proposition"] == "?"
    _, liste = pr.lister("x", page("<p><b>À retenir :</b> texte.</p>"), {})
    assert liste == [], "un repère de trois mots n'est pas à trier"


@cas
def gras_d_un_poseur_se_reprend_a_la_source():
    assert fil("<p>Le niveau attendu est <b>exactement le même</b> qu'avant.</p>") == [("exactement le même", "·")]


# ------------------------------------------------------------------------------------------------ candidats
@cas
def verbe_en_debut_de_ligne_de_consigne():
    r = pr.lire(page('<div class="consigne"><b>Consigne :</b> pour chaque essai : <br>① PRÉDIS le résultat ; <br>② ensuite clique ici.</div>'))
    assert [v["adresse"] for v in r["verbes"]] == ["L2:PRÉDIS#1"], r["verbes"]


@cas
def notion_en_texte_ordinaire_et_son_rang():
    corps = '<div class="retenir"><b>À retenir :</b> le capteur mesure ; un autre capteur compare, avec la table de suivi.</div>'
    r = pr.lire(page(corps), index())
    assert [n["adresse"] for n in r["notions"]] == ["L2:capteur#1", "L2:capteur#2", "L2:table de suivi#1"], r["notions"]
    assert r["notions"][0]["premiere"] and not r["notions"][1]["premiere"]


@cas
def lien_logique_seulement_dans_a_retenir():
    r = pr.lire(page('<div class="retenir">Il fait nuit, donc la lampe s\'allume.</div><p>Il pleut, donc on rentre.</p>'))
    assert [x["adresse"] for x in r["liens"]] == ["L2:donc#1"], r["liens"]


# ------------------------------------------------------------------------------------------------ appliquer
@cas
def appliquer_la_proposition_sans_changer_le_texte():
    code, apres, _ = jouer(PHRASE + "\n<p>Plus loin dans le texte, ce même <b>capteur</b> revient encore.</p>")
    assert code == 0
    assert '<b data-relief="n">capteur</b> mesure' in apres and "ce même capteur revient" in apres
    assert pr.texte_nu(apres) == pr.texte_nu(page(PHRASE + "\n<p>Plus loin dans le texte, ce même <b>capteur</b> revient encore.</p>"))


@cas
def a_juger_reste_en_gras_sans_decision():
    code, apres, _ = jouer("<p>Dans ce montage que tu vois, le <b>boîtier</b> protège la carte.</p>")
    assert code == 0 and "<b>boîtier</b>" in apres


@cas
def changer_une_decision_et_une_plage():
    corps = "<p>Dans ce montage que tu vois, le <b>boîtier</b> protège la <b>carte</b> et le <b>fil</b>.</p>"
    code, apres, _ = jouer(corps, "--changer", "1=v 2-3=-")
    assert code == 0 and '<b data-relief="v">boîtier</b>' in apres and "protège la carte et le fil." in apres


@cas
def retirer_garde_un_gras_qui_porte_un_attribut():
    code, apres, sortie = jouer('<p>Dans ce montage que tu vois, le <b class="cle">boîtier</b> protège.</p>', "--changer", "1=-")
    assert code == 0 and '<b class="cle">boîtier</b>' in apres and "le gras reste" in sortie


@cas
def envelopper_au_rang_demande_et_refus_sans_rang():
    corps = '<div class="retenir">Il fait nuit, donc la lampe s\'allume, donc on voit.</div>'
    code, apres, _ = jouer(corps, "--envelopper", "L2:donc#2=l")
    assert code == 0 and 's\'allume, <span data-relief="l">donc</span> on voit' in apres
    code, apres, sortie = jouer(corps, "--envelopper", "L2:donc=l")
    assert code == 1 and "data-relief" not in apres and "2 fois" in sortie


@cas
def envelopper_ne_touche_pas_un_attribut():
    corps = '<p title="donc voilà">Il fait nuit, donc la lampe s\'allume.</p>'
    code, apres, _ = jouer(corps, "--envelopper", "L2:donc=l")
    assert code == 0 and 'title="donc voilà"' in apres and '<span data-relief="l">donc</span> la lampe' in apres


@cas
def envelopper_un_mot_absent_est_refuse():
    code, apres, _ = jouer("<p>Il fait nuit.</p>", "--envelopper", "L2:donc=l")
    assert code == 1 and "data-relief" not in apres


@cas
def retirer_un_gras_hors_liste():
    corps = "<p>Puis ses <b>types</b>, et la suite du texte.</p>"
    code, apres, _ = jouer(corps, "--retirer", "L2:types")
    assert code == 0 and "Puis ses types, et" in apres
    code, _, _ = jouer(corps, "--retirer", "L2:autre")
    assert code == 1


@cas
def mots_caches_et_legende():
    corps = '<p>Avant.</p>\n<div class="retenir"><b>À retenir :</b> le capteur mesure.</div>'
    code, apres, _ = jouer(corps, "--envelopper", "L3:capteur=n", "--cacher", "L3", "--legende-apres", "L2")
    assert code == 0 and '<div class="retenir" data-relief-cache>' in apres
    assert '<p>Avant.</p>\n<div data-relief-legende></div>\n<div class="retenir"' in apres
    code, _, _ = jouer(corps, "--cacher", "L2")
    assert code == 1, "pas d'encadré « À retenir » sur cette ligne"


@cas
def decision_illisible_ou_hors_liste():
    assert jouer(PHRASE, "--changer", "1=z")[0] == 2
    assert jouer(PHRASE, "--changer", "9=n")[0] == 2


@cas
def essai_n_ecrit_rien():
    code, apres, _ = jouer(PHRASE, "--essai")
    assert code == 0 and "data-relief" not in apres


@cas
def rejouer_ne_change_plus_rien():
    with tempfile.TemporaryDirectory() as d:
        chemin = os.path.join(d, "sequence_banc.html")
        with open(chemin, "w", encoding="utf-8") as h:
            h.write(page(PHRASE))
        with open(os.path.join(d, "vocabulaire_banc.json"), "w", encoding="utf-8") as h:
            json.dump(VOC, h)
        with redirect_stdout(io.StringIO()):
            pr.main(["appliquer", chemin])
            une = open(chemin, encoding="utf-8").read()
            pr.main(["appliquer", chemin])
        assert open(chemin, encoding="utf-8").read() == une and une.count("data-relief") == 1


# ------------------------------------------------------------------------------------------------ vague
def pr_voc_avec(entree):
    return VOC + [entree]


def vaguer(corps, voc=None, options=()):
    """Joue une vague sur une page écrite dans un dossier temporaire : (code, page écrite, sortie)."""
    with tempfile.TemporaryDirectory() as d:
        chemin = os.path.join(d, "sequence_banc.html")
        with open(chemin, "w", encoding="utf-8") as h:
            h.write(page(corps))
        with open(os.path.join(d, "vocabulaire_banc.json"), "w", encoding="utf-8") as h:
            json.dump(voc or VOC, h)
        sortie = io.StringIO()
        with redirect_stdout(sortie), redirect_stderr(sortie):
            code = pr.main(["vague", chemin] + list(options))
        with open(chemin, encoding="utf-8") as h:
            return code, h.read(), sortie.getvalue()


CARTE = '<section class="card trois-lignes"><ul><li>Ce que tu vas apprendre ici.</li></ul></section>'


@cas
def vague_pose_ce_qui_est_sur_et_rien_d_autre():
    corps = (CARTE + '\n<div class="consigne"><b>Consigne :</b> compare les deux montages, puis note ton avis.</div>\n'
             '<p>Dans ce récit du club, un mot est <b>souligné</b> pour insister, et le wifi est <b>sans fil</b>.</p>\n'
             '<p class="piege">Le piège : croire que le moteur ne tourne pas tout seul.</p>\n'
             '<div class="retenir"><b>À retenir :</b> le capteur mesure, donc la carte décide. Il n\'agit pas sur le moteur.</div>')
    code, apres, sortie = vaguer(corps)
    assert code == 0, sortie
    assert '<b data-relief="c">compare</b> les deux' in apres
    assert 'le <b data-relief="n" data-def="Il mesure une grandeur.">capteur</b> mesure, <span data-relief="l">donc</span>' in apres
    assert 'Il <strong data-relief="v">n\'agit pas</strong> sur le moteur' in apres
    assert '<div class="retenir" data-relief-cache>' in apres and "<div data-relief-legende></div>" in apres
    assert "<b>souligné</b>" in apres and "<b>sans fil</b>" in apres, "une insistance, un terme : la vague ne juge pas"
    assert "ne tourne pas tout seul.</p>" in apres, "un piège est déjà une vigilance : la vague n'y choisit pas de mots"
    assert "relief v2 : début" in apres and pr.texte_nu(apres.split("</head>")[1]) == pr.texte_nu(page(corps).split("</head>")[1])


@cas
def vague_tient_les_reperes_et_les_mots_d_algorithme():
    corps = ('<div class="retenir"><b>À retenir :</b> un capteur, puis la table de suivi, puis un autre capteur encore, '
             'avec les mots SI et SINON du programme. Sinon, rien ne marche.</div>')
    code, apres, _ = vaguer(corps)
    corps_ecrit = apres.split("</head>")[1]   # le bloc de l'en-tête cite lui-même data-relief="n"
    assert code == 0 and corps_ecrit.count('data-relief="n"') == 2, "deux notions par ligne, la même pas deux fois dans l'écran"
    assert "et SINON du programme" in apres and '<span data-relief="l">Sinon</span>, rien' in apres


@cas
def vague_ne_repasse_pas_sur_une_page_triee_a_la_main():
    corps = '<div class="retenir">Le <b data-relief="n" data-def="x">capteur</b> mesure, donc la carte décide.</div>'
    code, apres, sortie = vaguer(corps)
    assert code == 0 and "déjà reprise" in sortie and 'data-relief="l"' not in apres


@cas
def vague_garde_le_mot_qui_limite_une_negation():
    # « ne correspondent pas tous » : marquer « ne correspondent pas » seul dirait le contraire de la phrase
    corps = ('<div class="retenir"><b>À retenir :</b> ces événements ne correspondent pas tous à des sauts.</div>\n'
             '<div class="retenir"><b>À retenir :</b> ce défaut ne se voit pas toujours à l\'œil. La carte n\'agit pas seule.</div>')
    code, apres, sortie = vaguer(corps)
    assert code == 0, sortie
    assert '<strong data-relief="v">ne correspondent pas tous</strong> à des sauts' in apres
    assert "ne se voit pas toujours à l'œil" in apres, "cinq mots : une négation partielle trop longue se juge à la main"
    assert "n'agit pas seule" in apres and apres.split("</head>")[1].count('data-relief="v"') == 1, \
        "et l'encadré ne reçoit pas à la place la négation suivante, qui n'est pas le piège"


@cas
def vague_laisse_un_encadre_qui_parle_de_la_page():
    # relevé le 24/12/2026 sur les lots C7 : la classe « retenir » sert aussi au mode d'emploi des parcours
    corps = ('<div class="retenir"><b>Aucun parcours ne retire de question.</b> Le sélecteur en haut de page masque seulement\n'
             'ce qui ne te concerne pas ; tout reste demandé, donc rien ne se perd.</div>\n'
             '<div class="retenir"><b>À retenir :</b> le capteur n\'agit pas sur le moteur.</div>')
    code, apres, sortie = vaguer(corps)
    assert code == 0, sortie
    assert "ce qui ne te concerne pas ;" in apres and "demandé, donc rien" in apres, "ni vigilance ni lien dans un mode d'emploi"
    assert '<strong data-relief="v">n\'agit pas</strong>' in apres, "l'encadré suivant, lui, est un savoir"


@cas
def vague_ne_prend_pas_une_locution_pour_la_notion():
    # 5e_C2.1, 24/12/2026 : « n'a pas besoin d'être visible » avait reçu le relief de la notion « besoin »
    voc = pr_voc_avec({"mot": "besoin", "formes": ["besoins"], "definition": "Ce qui manque à quelqu'un.", "seance": "s1", "source": "banc"})
    corps = ('<div class="retenir"><b>À retenir :</b> un interacteur a besoin d\'un lien, pas d\'être visible ; au besoin, on le nomme.</div>\n'
             '<div class="retenir"><b>À retenir :</b> la bête à cornes exprime le besoin en trois questions.</div>')
    code, apres, sortie = vaguer(corps, voc)
    assert code == 0, sortie
    assert "a besoin d'un lien" in apres and "au besoin, on" in apres, "la locution reste du texte"
    assert 'exprime le <b data-relief="n" data-def="Ce qui manque à quelqu\'un.">besoin</b> en trois' in apres or \
           'exprime le <b data-relief="n" data-def="Ce qui manque à quelqu&#x27;un.">besoin</b> en trois' in apres, "la notion, elle, est marquée"
    assert apres.split("</head>")[1].count('data-relief="n"') == 1


@cas
def vague_complete_une_page_deja_reprise_quand_son_vocabulaire_arrive():
    # 24/12/2026 : 24 séquences reprises sans vocabulaire ; leurs notions viennent après lexique-sequence
    corps = (CARTE + '\n<div data-relief-legende></div>\n<div class="consigne"><b>Consigne :</b> <b data-relief="c">compare</b> les deux montages.</div>\n'
             '<div class="retenir"><b>À retenir :</b> le capteur mesure, donc la carte décide. Il n\'agit pas sur le moteur.</div>')
    code, apres, sortie = vaguer(corps)
    assert code == 0 and "déjà reprise" in sortie and 'data-relief="n"' not in apres.split("</head>")[-1], "sans l'option, la vague ne repasse pas"
    code, apres, sortie = vaguer(corps, options=["--completer"])
    corps_ecrit = apres.split("</head>")[1]
    assert code == 0, sortie
    assert 'le <b data-relief="n" data-def="Il mesure une grandeur.">capteur</b> mesure, donc la carte' in corps_ecrit, "la notion est ajoutée"
    assert 'data-relief="l"' not in corps_ecrit and 'data-relief="v"' not in corps_ecrit, "et elle seule : ni lien ni vigilance"
    assert corps_ecrit.count('<b data-relief="c">compare</b>') == 1 and corps_ecrit.count("data-relief-legende") == 1, "ce qui était posé ne bouge pas"
    assert pr.texte_nu(corps_ecrit) == pr.texte_nu(page(corps).split("</head>")[1])


@cas
def vague_ne_marque_pas_un_mot_pris_dans_un_identifiant():
    # 5e_C4.1, 24/12/2026 : « batterie_pct » faisait proposer « batterie », que l'application refusait ensuite en bloc
    corps = ('<div class="retenir"><b>À retenir :</b> capteur_pct est un nombre entier, écrit sans espace.</div>\n'
             '<section><div class="retenir"><b>À retenir :</b> le capteur mesure.</div></section>')
    code, apres, sortie = vaguer(corps)
    corps_ecrit = apres.split("</head>")[1]
    assert code == 0, sortie
    assert "capteur_pct est un nombre" in corps_ecrit, "l'identifiant reste entier"
    assert 'le <b data-relief="n" data-def="Il mesure une grandeur.">capteur</b> mesure' in corps_ecrit and corps_ecrit.count('data-relief="n"') == 1


@cas
def vague_ne_prend_pas_un_participe_pour_le_nom():
    # 5e_C6.1, 24/12/2026 : « les objets programmés » recevait la définition du nom « programme »
    voc = [{"mot": "mesure", "formes": ["mesure", "mesures"], "seance": "s1", "definition": "Le nombre lu sur un appareil.", "source": "essai"},
           {"mot": "galvanisé", "formes": ["galvanisé", "galvanisée"], "seance": "s1", "definition": "Recouvert de zinc.", "source": "essai"},
           {"mot": "justifier", "formes": ["justifier", "justifie"], "seance": "s1", "definition": "Donner la raison.", "source": "essai"}]
    corps = ('<div class="retenir"><b>À retenir :</b> le courant mesuré dépend de la lampe.</div>\n'
             '<section><div class="retenir"><b>À retenir :</b> une mesure se note avec son unité ; la tôle galvanisée résiste.</div></section>\n'
             '<section><div class="retenir"><b>À retenir :</b> un choix justifié se défend.</div></section>')
    code, apres, sortie = vaguer(corps, voc=voc)
    corps_ecrit = apres.split("</head>")[1]
    assert code == 0, sortie
    assert "le courant mesuré dépend" in corps_ecrit, "le participe « mesuré » n'est pas la notion « mesure »"
    assert '>mesure</b> se note' in corps_ecrit, "le nom, lui, est marqué"
    assert '>galvanisée</b>' in corps_ecrit, "un mot du vocabulaire qui est un participe reste reconnu"
    assert '>justifié</b>' in corps_ecrit, "la forme d'un verbe du vocabulaire reste reconnue"


@cas
def vague_sans_rien_de_sur_ne_touche_pas_la_page():
    corps = "<p>Un texte sans consigne, sans encadré et sans mot du lexique.</p>"
    code, apres, _ = vaguer(corps)
    assert code == 0 and apres == page(corps)


# ------------------------------------------------------------------------------------------------ audit
@cas
def audit_compte_et_codes_de_sortie():
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "sequence_banc.html"), "w", encoding="utf-8") as h:
            h.write(page("<h2><b>Titre</b></h2>" + PHRASE))
        js = os.path.join(d, "a.json")
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            assert pr.main(["audit", d, "--json", js, "--md", os.path.join(d, "a.md")]) == 0
            assert pr.main(["audit", os.path.join(d, "vide")]) == 2, "aucune page lue : en panne, pas vert (n°299)"
        s = json.load(open(js, encoding="utf-8"))[0]
        assert (s["gras"], s["structure"], s["fil"], s["fil_main"]) == (2, 1, 1, 1), s
        assert "| Séquence |" in open(os.path.join(d, "a.md"), encoding="utf-8").read()


@cas
def ecran_charge_par_le_fil_du_texte():
    plein = "<section><p>" + " ".join("mot <b>gras</b> texte suite" for _ in range(12)) + "</p></section>"
    leger = "<section><p>" + " ".join("mot texte suite encore" for _ in range(12)) + " et un <b>seul</b> ici.</p></section>"
    assert len(pr.lire(page(plein))["charges_fil"]) == 1 and pr.lire(page(leger))["charges_fil"] == []


def main():
    echecs = 0
    for f in CAS:
        try:
            f()
        except Exception as e:  # noqa: BLE001 — un banc dit quel cas échoue, il ne s'arrête pas au premier
            echecs += 1
            print("✘ %s — %s: %s" % (f.__name__, type(e).__name__, str(e)[:300]))
    print("%d / %d" % (len(CAS) - echecs, len(CAS)))
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
