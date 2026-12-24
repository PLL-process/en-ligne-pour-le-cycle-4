import re
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests_controle_relief.py — le banc de controle_relief.py et de poser_relief.py (skill mots-en-relief).

Autonome : Python 3, bibliothèque standard, aucun réseau, aucun fichier du dépôt (tout est écrit dans un dossier
temporaire). Chaque cas dit ce qu'il attend ; un contrôle se trompe dans les deux sens (n°277), donc chaque
mesure a son cas « écart » et son cas « pas d'écart ».

    python3 tests_controle_relief.py          # « N / N », code 0 si tout passe, 1 sinon
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import controle_relief as c  # noqa: E402
import poser_relief as p     # noqa: E402

DEF = ' data-def="Une définition."'
CAS = []


def cas(f):
    CAS.append(f)
    return f


def page(corps):
    return "<!doctype html><html lang=\"fr\"><head><title>t</title></head><body>%s</body></html>" % corps


def regles(corps, **seuils):
    return [e["regle"] for e in c.mesurer_html(page(corps), seuils or None)["ecarts"]]


def juges(corps):
    return [e["regle"] for e in c.mesurer_html(page(corps))["a_juger"]]


def remplissage(n):
    return " ".join(["mot"] * n)


@cas
def page_propre_sans_ecart():
    corps = ('<section class="card"><h3>Le lampadaire</h3><p><b data-relief="c">Compare</b> les deux lampadaires.</p>'
             '<p>Le <b data-relief="n"%s>capteur</b> mesure la lumière, <span data-relief="l">donc</span> la carte sait '
             'qu\'il fait nuit. Un capteur <strong data-relief="v">n\'agit pas</strong>. %s</p></section>' % (DEF, remplissage(40)))
    r = c.mesurer_html(page(corps))
    assert r["ecarts"] == [], r["ecarts"]
    assert r["reliefs"] == {"n": 1, "l": 1, "v": 1, "c": 1}, r["reliefs"]


@cas
def r1_notion_trop_longue():
    assert "R1" in regles('<p>La <b data-relief="n"%s>chaîne d\'énergie du lampadaire solaire</b> %s</p>' % (DEF, remplissage(60)))


@cas
def r1_quatre_mots_passent():
    assert "R1" not in regles('<p>Le <b data-relief="n"%s>cahier des charges fonctionnel</b> %s</p>' % (DEF, remplissage(60)))


@cas
def r1_consigne_et_lien_logique():
    assert "R1" in regles('<p><b data-relief="c">Compare bien les</b> lampes %s</p>' % remplissage(60))
    assert "R1" in regles('<p>Il pleut, <span data-relief="l">c\'est pour cela que</span> la lampe reste éteinte %s</p>' % remplissage(60))
    assert "R1" not in regles('<p>Il fait nuit, <span data-relief="l">c\'est pourquoi</span> la lampe s\'allume %s</p>' % remplissage(60))


@cas
def r1_relief_vide():
    assert "R1" in regles('<p>Le <b data-relief="v"></b> capteur %s</p>' % remplissage(60))


@cas
def r2_quatre_reliefs_dans_une_ligne():
    corps = ('<p><b data-relief="c">Relie</b> le <b data-relief="n"%s>capteur</b> <span data-relief="l">puis</span> la carte, '
             'qui <b data-relief="v">ne mesure pas</b>. %s</p>' % (DEF, remplissage(80)))
    assert "R2" in regles(corps)


@cas
def r2_trois_notions_dans_une_ligne():
    corps = '<p>Le <b data-relief="n"%s>capteur</b>, la <b data-relief="n"%s>carte</b> et l\'<b data-relief="n"%s>actionneur</b>. %s</p>' % (DEF, DEF, DEF, remplissage(80))
    assert "R2" in regles(corps)


@cas
def r2_paragraphes_non_fermes_font_deux_lignes():
    corps = ('<div class="card"><p><b data-relief="c">Relie</b> le <b data-relief="n"%s>capteur</b> à la carte.'
             '<p>La carte <span data-relief="l">donc</span> décide, elle <b data-relief="v">ne mesure pas</b>. %s</div>' % (DEF, remplissage(80)))
    assert "R2" not in regles(corps), regles(corps)


@cas
def r2_un_br_ouvre_une_nouvelle_ligne():
    trois = ('<p class="retenir">À retenir<br>Le <b data-relief="n"%s>capteur</b> mesure.<br>La <b data-relief="n"%s>carte</b> décide.<br>'
             'L\'<b data-relief="n"%s>actionneur</b> agit.</p><p>%s</p>' % (DEF, DEF, DEF, remplissage(80)))
    assert "R2" not in regles(trois), regles(trois)
    assert "R2" in regles(trois.replace("<br>", " "))


@cas
def r3_part_de_relief():
    corps = '<section><p>%s <b data-relief="v">un deux trois quatre</b></p><p>%s <b data-relief="v">cinq six sept</b></p></section>'
    assert "R3" in regles(corps % (remplissage(20), remplissage(20)))            # 7 mots sur 47 : 15 %
    assert "R3" not in regles(corps % (remplissage(60), remplissage(60)))        # 7 sur 127 : 6 %


@cas
def r3_pas_mesuree_sur_un_petit_ecran():
    assert "R3" not in regles('<section><p><b data-relief="c">Compare</b> les deux lampes.</p></section>')


@cas
def r3_quatre_notions_nouvelles_dans_un_ecran():
    mots = ["capteur", "actionneur", "carte", "batterie"]
    corps = "<section>%s<p>%s</p></section>" % ("".join('<p>Le <b data-relief="n"%s>%s</b> sert.</p>' % (DEF, m) for m in mots), remplissage(90))
    assert "R3" in regles(corps)
    assert "R3" not in regles(corps, notions_ecran=4)


@cas
def r3_trois_vigilances_dans_un_ecran():
    corps = "<section>%s<p>%s</p></section>" % ("".join('<p>Elle <b data-relief="v">ne %s pas</b>.</p>' % m for m in ("mesure", "décide", "agit")), remplissage(120))
    assert "R3" in regles(corps)


@cas
def r4_notion_sans_definition():
    assert "R4" in regles('<p>Le <b data-relief="n">capteur</b> %s</p>' % remplissage(60))
    assert "R4" in regles('<p>Le <b data-relief="n" data-def="  ">capteur</b> %s</p>' % remplissage(60))
    assert "R4" not in regles('<p>Le <b data-relief="n"%s>capteur</b> %s</p>' % (DEF, remplissage(60)))


@cas
def r5_meme_notion_deux_fois_dans_un_ecran():
    deux = '<p>Le <b data-relief="n"%s>capteur</b> mesure.</p><p>Les <b data-relief="n"%s>capteurs</b> mesurent. %s</p>' % (DEF, DEF, remplissage(80))
    assert "R5" in regles("<section>%s</section>" % deux)
    ailleurs = ('<section><p>Le <b data-relief="n"%s>capteur</b> mesure. %s</p></section>'
                '<section><p>Les <b data-relief="n"%s>capteurs</b> mesurent. %s</p></section>' % (DEF, remplissage(60), DEF, remplissage(60)))
    assert "R5" not in regles(ailleurs)


@cas
def r6_relief_mal_place():
    for corps in ('<h3>Le <b data-relief="n"%s>capteur</b></h3>' % DEF,
                  '<button type="button"><b data-relief="c">Vérifie</b></button>',
                  '<label><input type="radio"> Le <b data-relief="n"%s>capteur</b></label>' % DEF,
                  '<a href="x.html">le <b data-relief="n"%s>capteur</b></a>' % DEF,
                  '<pre>si <b data-relief="l">alors</b></pre>',
                  '<p>Le <b data-relief="v">capteur <b data-relief="n"%s>solaire</b></b></p>' % DEF,
                  '<div class="qcm-option">Le <b data-relief="n"%s>capteur</b></div>' % DEF):
        assert "R6" in regles(corps), corps


@cas
def r6_le_relief_peut_etre_un_lien_vers_le_lexique():
    assert "R6" not in regles('<p>Le <a href="lexique.html#capteur" data-relief="n"%s>capteur</a> mesure. %s</p>' % (DEF, remplissage(60)))


@cas
def r7_code_inconnu():
    assert "R7" in regles('<p>Le <b data-relief="x">capteur</b> %s</p>' % remplissage(60))


@cas
def r8_trois_consignes_dans_une_ligne():
    assert "R8" in regles('<p><b data-relief="c">Observe</b>, <b data-relief="c">compare</b> puis <b data-relief="c">justifie</b>. %s</p>' % remplissage(80))
    assert "R8" not in regles('<p><b data-relief="c">Observe</b> puis <b data-relief="c">justifie</b>. %s</p>' % remplissage(80))


@cas
def r9_huit_notions_dans_une_seance():
    huit = "".join('<section><p>Mot <b data-relief="n"%s>notion%s</b> ici. %s</p></section>' % (DEF, "abcdefgh"[i], remplissage(50)) for i in range(8))
    assert "R9" in regles('<div class="seance-panel" id="s1">%s</div>' % huit)
    assert "R9" not in regles(huit)                    # sans séance : à juger, pas un écart
    assert "R9" in juges(huit)


@cas
def r10_zone_de_mots_caches():
    assert "R10" in regles('<p class="retenir" data-relief-cache>Rien à cacher ici. %s</p>' % remplissage(50))
    neuf = " ".join('<b data-relief="n"%s>mot%s</b> et' % (DEF, "abcdefghi"[i]) for i in range(9))
    assert "R10" in regles('<div data-relief-cache><p>%s</p><p>%s</p></div>' % (neuf, remplissage(200)))
    assert "R10" not in regles('<p data-relief-cache>Le <b data-relief="n"%s>capteur</b> mesure. %s</p>' % (DEF, remplissage(50)))


@cas
def r11_soulignement_et_surlignage_hors_code():
    assert regles('<p>Un mot <u>souligné</u> et un mot <mark>surligné</mark>. %s</p>' % remplissage(50)).count("R11") == 2
    assert "R11" not in regles('<p>Un <u data-relief="l">donc</u> codé. %s</p>' % remplissage(50))


@cas
def j1_reprises_comptees_avec_pluriel_et_elision():
    corps = ('<p>L\'<b data-relief="n"%s>actionneur</b> agit.</p><p>Deux actionneurs. Puis l\'actionneur du store. %s</p>' % (DEF, remplissage(50)))
    r = c.mesurer_html(page(corps))
    assert r["notions"][0]["reprises"] == 2, r["notions"]
    assert "J1" not in [e["regle"] for e in r["a_juger"]]
    assert "J1" in juges('<p>L\'<b data-relief="n"%s>actionneur</b> agit. %s</p>' % (DEF, remplissage(50)))


@cas
def j2_mot_ecrit_avant_son_relief():
    corps = '<p>Un capteur mesure.</p><p>Le <b data-relief="n"%s>capteur</b> de lumière. %s</p>' % (DEF, remplissage(50))
    assert "J2" in juges(corps)
    assert "J2" not in juges('<p>Le <b data-relief="n"%s>capteur</b> mesure. Ce capteur est petit. %s</p>' % (DEF, remplissage(50)))


@cas
def j3_gras_sans_code():
    corps = ('<h3><b>Titre</b></h3><table><tr><th><b>Colonne</b></th></tr></table>'
             '<p><b>Ce que tu dois voir :</b> la lampe s\'allume.<br><b>Puis :</b> elle s\'éteint.</p>'
             '<p>La lampe est vraiment <b>très importante</b> dans ce montage. %s</p>' % remplissage(50))
    g = c.mesurer_html(page(corps))["gras"]
    assert (g["structure"], g["tete_de_ligne"], g["fil_du_texte"], g["mots_fil"]) == (2, 2, 1, 2), g


@cas
def zone_eteinte_non_mesuree():
    corps = '<section data-relief-zone="aucun"><p>Le <b data-relief="n">capteur</b> <b data-relief="x">mesure</b>. %s</p></section>' % remplissage(50)
    r = c.mesurer_html(page(corps))
    assert r["ecarts"] == [] and r["nb_reliefs"] == 0 and r["eteints"] == 2, r


@cas
def scripts_styles_et_svg_ignores():
    corps = ('<script>var t = \'<b data-relief="x">faux</b>\';</script><style>[data-relief="n"]{color:red}</style>'
             '<svg><text><tspan data-relief="x">faux</tspan></text></svg><p>Rien. %s</p>' % remplissage(50))
    r = c.mesurer_html(page(corps))
    assert r["ecarts"] == [] and r["nb_reliefs"] == 0, r


@cas
def codes_de_sortie_du_controle():
    with tempfile.TemporaryDirectory() as d:
        bonne, mauvaise = os.path.join(d, "bonne.html"), os.path.join(d, "mauvaise.html")
        open(bonne, "w", encoding="utf-8").write(page('<p>Le <b data-relief="n"%s>capteur</b> mesure. %s</p>' % (DEF, remplissage(50))))
        open(mauvaise, "w", encoding="utf-8").write(page('<p>Le <b data-relief="n">capteur</b> mesure. %s</p>' % remplissage(50)))
        muet = open(os.devnull, "w")
        sortie, sys.stdout = sys.stdout, muet
        erreur, sys.stderr = sys.stderr, muet
        try:
            assert c.main([bonne, "--strict"]) == 0
            assert c.main([mauvaise]) == 0              # règle en essai : sans --strict, rien n'est refusé
            assert c.main([mauvaise, "--strict"]) == 1
            assert c.main([os.path.join(d, "absente.html")]) == 2
            assert c.main([]) == 2
            assert c.main([d, "--motif", "bonne*.html", "--strict"]) == 0
        finally:
            sys.stdout, sys.stderr = sortie, erreur
            muet.close()


# ------------------------------------------------------------------------------------------- poser_relief.py

def bloc():
    return p.fabriquer_bloc(*p.trouver_sources())


@cas
def poser_avant_head_puis_a_jour():
    b = bloc()
    source = page('<p>Le <b data-relief="n"%s>capteur</b> mesure.</p>' % DEF)
    posee, etat = p.poser_bloc(source, b)
    assert etat == "posé" and posee.index(p.FIN) < posee.index("</head>") and p.DEBUT in posee
    encore, etat = p.poser_bloc(posee, b)
    assert etat == "à jour" and encore == posee
    assert posee.replace(b, "") == source              # rien d'autre n'a changé dans la page


@cas
def poser_ne_touche_pas_une_page_sans_relief():
    b = bloc()
    source = page("<p>Rien en relief.</p><script>var s = 'data-relief=\"n\"';</script>")
    posee, etat = p.poser_bloc(source, b)
    assert etat == "sans relief" and posee == source
    assert p.poser_bloc(source, b, forcer=True)[1] == "posé"
    assert p.poser_bloc(page('<div data-relief-legende></div>'), b)[1] == "posé"


@cas
def poser_met_a_jour_un_ancien_bloc():
    b = bloc()
    ancien = "<!-- relief v0 : début — ancien -->\n<style>x{}</style>\n<!-- relief : fin -->\n"
    source = page('<p><b data-relief="c">Compare</b>.</p>').replace("</head>", ancien + "</head>")
    posee, etat = p.poser_bloc(source, b)
    assert etat == "mis à jour" and "relief v0" not in posee and posee.count(p.FIN) == 1


@cas
def poser_sans_head():
    assert p.poser_bloc('<p><b data-relief="c">Compare</b>.</p>', bloc())[1] == "sans </head>"


@cas
def css_allegee_garde_ses_regles():
    css = p.alleger_css("/* c */ a , b > c { color : red ; width : calc(100vw - 24px) ; }\n@media (pointer: coarse) { d { e : f } }")
    assert css == "a,b>c{color : red;width : calc(100vw - 24px)}@media (pointer: coarse){d{e : f}}", css
    b = bloc()
    assert "/*" not in b.split("<script>")[0] and "calc(100vw - 24px)" in b and "</script>" in b


@cas
def renvoi_a_la_notion_soeur():
    # un bloc écrit par un outil ne porte pas la définition : il renvoie à la même notion, définie ailleurs dans la page
    avec = '<p>Les <b data-relief="n" data-relief-renvoi data-terme="capteur">capteurs</b> du toit.</p>'
    soeur = '<section><p>Un <b data-relief="n"%s>capteur</b> mesure.</p></section>' % DEF
    assert "R4" not in regles(avec + soeur)
    assert "R4" in regles(avec), "un renvoi sans notion définie dans la page reste un écart"
    assert "R4" in regles('<p>Un <b data-relief="n">capteur</b> mesure.</p>' + soeur), "sans renvoi déclaré, la règle tient"
    index = {p.cle("capteur"): ("capteur", "Il mesure.", "")}
    nouvelle, posees, _ = p.remplir_definitions(page(avec), index)
    assert posees == [] and "data-def" not in nouvelle, "le poseur ne remplit pas un renvoi : le bloc de l'outil resterait à reposer"


@cas
def mot_cle_declare_de_la_sequence():
    deux = ('<section class="card"><p>Une <b data-relief="n"%s>rupture</b> change tout.</p>'
            '<p>À retenir : la <b data-relief="n"%s%s>rupture</b> ouvre un usage.</p></section>')
    assert "R5" in regles(deux % (DEF, DEF, ""))
    assert "R5" not in regles(deux % (DEF, DEF, " data-relief-cle")), "le mot-clé déclaré se marque partout où il s'enseigne"
    trois = "".join('<section><p>Le mot <b data-relief="n" data-relief-cle%s>%s</b> ici.</p></section>' % (DEF, m) for m in ("alpha", "bêta", "gamma"))
    assert "J5" in juges(trois) and "J5" not in juges(trois.replace("gamma", "alpha"))


@cas
def bloc_version_3_survol_et_boutons_lisibles():
    with tempfile.TemporaryDirectory() as d:
        css, js = p.trouver_sources()
        bloc = p.fabriquer_bloc(css, js)
        assert "relief v3 : début" in bloc and "mouseover" in bloc and "data-relief-renvoi" in bloc
        # 24/12/2026 : 13 séquences ne nomment pas --btn ; le gris du système sous le texte clair de la page donnait 1,05:1
        # … et 3e_C1.5 ne nomme pas --panel2 : sa fiche de définition sortait blanche (Canvas) sous le texte clair, 1,21:1
        assert not re.search(r"var\(--[\w-]+,\s*(Canvas|CanvasText|Field|FieldText|ButtonFace|ButtonText)\)", bloc), "le repli d'une couleur du relief est une valeur de la palette, jamais une couleur du système"
        assert "var(--panel2,#0a1b3d)" in bloc and "var(--text,#e4eaf5)" in bloc
        assert bloc.count("var(--btn,#1d4e89)") == 2 and bloc.count("color: #e4eaf5") == 2      # le bloc resserre la feuille
        for v in ("1", "2"):
            ancienne = page('<p><b data-relief="c">Lis</b></p>').replace("</head>", "<!-- relief v%s : début — x -->\n<style>a{}</style>\n<!-- relief : fin -->\n</head>" % v)
            nouvelle, etat = p.poser_bloc(ancienne, bloc)
            assert etat == "mis à jour" and "relief v%s" % v not in nouvelle and nouvelle.count("relief v3 : début") == 1


@cas
def definitions_remises_a_jour_sur_demande():
    # 24/12/2026, 4e_C6.2 : la définition d'« analogique », corrigée dans le vocabulaire, restait l'ancienne dans la page
    index = {p.cle("capteur"): ("capteur", "Il mesure une grandeur.", "")}
    source = page('<p>Le <b data-relief="n" data-def="Ancienne définition.">capteur</b>, les <b data-relief="n" data-def="Ancienne." data-terme="capteur">capteurs</b>, '
                  'le <b data-relief="n" data-def="Écrite à la main.">gyrophare</b>, le <b data-relief="n" data-relief-renvoi>capteur</b>, '
                  'le <b data-relief="n" data-def="Il mesure une grandeur.">capteur</b>.</p>')
    meme, posees, _ = p.remplir_definitions(source, index)
    assert meme == source and posees == [], "sans l'option, une définition déjà posée ne bouge pas"
    nouvelle, posees, _ = p.remplir_definitions(source, index, rafraichir=True)
    assert nouvelle.count('data-def="Il mesure une grandeur."') == 3 and "Ancienne" not in nouvelle, nouvelle
    assert posees == ["capteur", "capteur"], posees
    assert 'data-def="Écrite à la main.">gyrophare</b>' in nouvelle, "un mot hors du vocabulaire garde sa définition"
    assert '<b data-relief="n" data-relief-renvoi>capteur</b>' in nouvelle, "un renvoi reste un renvoi"
    assert 'data-terme="capteur">capteurs</b>' in nouvelle


@cas
def definitions_depuis_le_vocabulaire():
    index = {p.cle("capteur"): ("capteur", "Composant qui mesure une grandeur & l'envoie.", "Le capteur de lumière du lampadaire."),
             p.cle("capteurs"): ("capteur", "Composant qui mesure une grandeur & l'envoie.", "")}
    source = page('<p>Les <b data-relief="n">capteurs</b> et l\'<b data-relief="n">actionneur</b>, le <b data-relief="n" data-def="Déjà là.">capteur</b>, '
                  'le <b data-relief="n" data-def="">capteur</b>.</p><script>var t = \'<b data-relief="n">capteur</b>\';</script>')
    nouvelle, posees, manquantes = p.remplir_definitions(source, index)
    assert posees == ["capteur", "capteur"] and manquantes == ["actionneur"], (posees, manquantes)
    assert 'data-def="Composant qui mesure une grandeur &amp; l&#x27;envoie." data-terme="capteur">capteurs</b>' in nouvelle, nouvelle
    assert 'data-def="Déjà là.">capteur</b>' in nouvelle
    assert nouvelle.count('data-def=""') == 0
    assert "var t = '<b data-relief=\"n\">capteur</b>';" in nouvelle       # un script n'est jamais réécrit
    assert c.mesurer_html(nouvelle)["notions"][0]["definie"]


@cas
def vocabulaire_du_lot_et_vocabulaire_commun():
    import json
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "_outils"))
        lot = os.path.join(d, "theme", "5e_X")
        os.makedirs(lot)
        json.dump([{"mot": "objet technique", "formes": ["objet technique", "objets techniques"],
                    "definition": "Objet fabriqué par l'être humain pour répondre à un besoin.", "source": "s"}],
                  open(os.path.join(d, "_outils", "vocabulaire_commun.json"), "w", encoding="utf-8"), ensure_ascii=False)
        json.dump([{"mot": "objet technique", "commun": True, "seance": "ouverture", "exemple": "Le lampadaire."},
                   {"mot": "capteur", "formes": ["capteur", "capteurs"], "definition": "Il mesure.", "seance": "s1", "source": "s"}],
                  open(os.path.join(lot, "vocabulaire_5e_X.json"), "w", encoding="utf-8"), ensure_ascii=False)
        chemin = os.path.join(lot, "sequence_5e_X.html")
        texte = page('<p>Des <b data-relief="n">objets techniques</b> et un <b data-relief="n">capteur</b>, puis un <b data-relief="n">relais</b>.</p>')
        open(chemin, "w", encoding="utf-8", newline="").write(texte.replace("<p>", "<p>\r\n"))
        muet = open(os.devnull, "w")
        sortie, sys.stdout = sys.stdout, muet
        try:
            assert p.main([chemin, "--verifier"]) == 1                    # le bloc manque
            assert open(chemin, encoding="utf-8", newline="").read().count("relief v") == 0   # --verifier n'écrit rien
            assert p.main([chemin, "--definitions", "--strict"]) == 1     # « relais » n'a pas d'entrée
            assert p.main([chemin, "--definitions"]) == 0
            assert p.main([chemin, "--verifier"]) == 0
        finally:
            sys.stdout = sortie
            muet.close()
        ecrit = open(chemin, encoding="utf-8", newline="").read()
        assert "\r\n" in ecrit                                            # les fins de ligne de la page sont gardées
        assert 'data-def="Objet fabriqué par l&#x27;être humain pour répondre à un besoin." data-terme="objet technique" data-ex="Le lampadaire."' in ecrit, ecrit[:900]
        assert 'data-def="Il mesure.">capteur</b>' in ecrit and '<b data-relief="n">relais</b>' in ecrit
        assert ecrit.count(p.DEBUT) == 1


def main():
    echecs = 0
    for f in CAS:
        try:
            f()
        except Exception as e:  # un cas qui casse est un cas qui échoue, et le banc continue
            echecs += 1
            print("✘ %s — %s: %s" % (f.__name__, type(e).__name__, str(e)[:300]))
    print("%d / %d" % (len(CAS) - echecs, len(CAS)))
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
