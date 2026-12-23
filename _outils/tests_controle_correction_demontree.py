#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de controle_correction_demontree.py et de demonstration/poser.py (règle d'or n°394).

Usage : python3 _outils/tests_controle_correction_demontree.py
"""
import json, pathlib, sys, tempfile

ICI = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(ICI), str(ICI / "demonstration")]
import controle_correction_demontree as C  # noqa: E402
import poser as P  # noqa: E402

ok = ko = 0


def cas(titre, bon, vu=""):
    global ok, ko
    ok += bool(bon); ko += not bon
    print(("✅ " if bon else "❌ ") + titre + ("" if bon else " — vu : %s" % (vu,)))


def juger(corps):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "sequence_x.html"; p.write_text("<html><body>%s</body></html>" % corps, encoding="utf-8")
        return C.juger(p)


def cor(dedans): return '<details class="correction"><summary>Correction</summary>%s</details>' % dedans


r = juger(cor("<p>Question 1 → la carte Arduino</p><p>Question 2 → le capteur de lumière</p>"))
cas("D2 : deux réponses sans raison sont vues", len(r[0]) == 1, r)
r = juger(cor("<p>Question 1 → la carte, parce qu'elle décide</p><p>Question 2 → le capteur, car il mesure</p>"))
cas("D2 : deux réponses expliquées passent", not r[0], r)
_lu, DEUX = C.relues, "<p>Question 1 → la carte Arduino</p><p>Question 2 → le capteur de lumière</p>"
C.relues = lambda: {C.empreinte("<summary>Correction</summary>" + DEUX)}
r = juger(cor(DEUX)); cas("D2 : une correction relue ne compte plus", not r[0], r)
r = juger(cor(DEUX.replace("Arduino", "Uno"))); cas("D2 : si son texte change, elle redevient à relire", len(r[0]) == 1, r)
C.relues = _lu
r = juger(cor("<p>Prix total : 3 × 12 = 36 €, à payer</p>"))
cas("D2 : un calcul écrit vaut raison", not r[0], r)
r = juger(cor('<section class="demo"></section><p>Question 1 → la carte Arduino</p>'))
cas("D2 : une correction démontrée passe", not r[0], r)
r = juger("<p>1. Quel appareil ? → <b>le commutateur relie les appareils</b><br>Pourquoi : le commutateur relie les appareils.</p>")
cas("D3 : un pourquoi qui répète est vu", len(r[1]) == 1, r)
r = juger("<p>1. Quel appareil ? → <b>le commutateur</b><br>Pourquoi : chaque câble de la salle arrive dans cette boîte.</p>")
cas("D3 : un pourquoi qui apporte passe", not r[1], r)
g = "<p>Ouvre Packet Tracer et clique sur le PC. Dans Packet Tracer, tape le ping. Packet Tracer répond. Ferme Packet Tracer.</p>"
r = juger(g); cas("D4 : un logiciel manipulé sans guide est vu", r[2] == ["Packet Tracer"], r)
r = juger(g + '<section class="methode" data-logiciel="Packet Tracer"></section>'); cas("D4 : la méthode le guide", not r[2], r)
r = juger(g + '<section class="methode" data-logiciel="Vittascience"></section>'); cas("D4 : la méthode d'un autre logiciel ne compte pas", r[2] == ["Packet Tracer"], r)
r = juger("<p>Packet Tracer est un logiciel de réseau. Packet Tracer dessine. Packet Tracer simule. Packet Tracer existe.</p>")
cas("D4 : en parler n'est pas le faire manipuler", not r[2], r)
r = juger("<p>« Il bouge » : pC1 garde son adresse</p>"); cas("D5 : une majuscule perdue est vue", r[3] == ["pC1"], r)
r = juger("<p>« Il bouge » : PC1 garde son adresse</p>"); cas("D5 : la bonne majuscule passe", not r[3], r)

PAGE = '<html><head></head><body><div class="activite"><button data-check="7">Vérifier</button><details class="correction"><summary>Correction</summary><p>La réponse.</p></details></div><p>Ici le logiciel.</p></body></html>'
FICHE = {"page": "sequence_x.html", "demonstrations": [{"id": "demo-a", "correction": "7", "titre": "T", "cherche": "l'adresse", "sait": ["la rue"],
         "etapes": [{"fait": "Je compare.", "calcul": "20 ≠ 30", "pourquoi": "Les rues diffèrent."}], "resultat": "la passerelle", "verifie": "autrement"}],
         "methodes": [{"id": "methode-a", "logiciel": "Packet Tracer", "titre": "M", "place": {"apres": "<p>Ici le logiciel.</p>"},
         "etapes": [{"fais": "Clique.", "vois": "une fenêtre."}], "bloque": ["rien"], "credit": "c"}]}
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d); (d / "sequence_x.html").write_text(PAGE, encoding="utf-8"); f = d / "demonstrations_x.json"; f.write_text(json.dumps(FICHE), encoding="utf-8")
    cas("poser : la donnée se pose", P.main([str(f)]) == 0); s = (d / "sequence_x.html").read_text(encoding="utf-8")
    cas("poser : la démonstration est dans la correction", s.index("<details") < s.index('id="demo-a"') < s.index("</details>"))
    rang = [s.index(x, s.index('id="demo-a"')) for x in ("Hypothèses", "Démonstration", "Conclusion", 'class="demo-res"', "On vérifie")]
    cas("poser : hypothèses, démonstration, conclusion, résultat, dans l'ordre", rang == sorted(rang), rang)
    cas("poser : le résultat commence par une majuscule", 'class="demo-res">La passerelle' in s)
    cas("poser : le résultat est à droite", "margin:10px 0 8px auto" in s)
    cas("poser : la méthode est au bon endroit", s.index("Ici le logiciel") < s.index('id="methode-a"'))
    P.main([str(f)]); cas("poser : reposer ne change rien", (d / "sequence_x.html").read_text(encoding="utf-8") == s)
    cas("poser : --verifier dit vrai quand tout est à jour", P.main(["--verifier", str(f)]) == 0)
    (d / "sequence_x.html").write_text(s.replace("Les rues diffèrent", "Les rues changent"), encoding="utf-8")
    cas("poser : --verifier voit une retouche à la main", P.main(["--verifier", str(f)]) != 0)
    mauvais = json.loads(json.dumps(FICHE)); del mauvais["demonstrations"][0]["etapes"][0]["pourquoi"]; f.write_text(json.dumps(mauvais), encoding="utf-8")
    try: code = P.main([str(f)])
    except (SystemExit, Exception) as e: code = 1 if not isinstance(e, SystemExit) else (e.code or 0)
    cas("poser : une étape sans « pourquoi » est refusée", code != 0, code)
import corriger_billet as CB, questions as Q  # noqa: E402
QP = PAGE.replace('<button data-check', '<fieldset id="q1"><legend>Quoi ?</legend></fieldset><button data-check')
J = {"page": "x", "questions": [{"id": "q1", "question": "Quoi ?", "reponse": "la rue", "pourquoi": "Les nombres 1 980 000 vont ensemble."}]}
t = Q.poser(QP, J); cas("questions : le bloc est dans la correction", t.index("<details") < t.index('id="reponses-q1"') < t.index("</details>"))
cas("questions : reposer ne change rien", Q.poser(t, J) == t)
cas("questions : un grand nombre ne se coupe pas", "1&nbsp;980&nbsp;000" in t)
sans = P.poser_style("<title>x</title><style>p{}</style><p>Une page sans balise head</p>")
cas("style : une page sans </head> le reçoit quand même", sans.count('id="demonstration-394"') == 1 and P.poser_style(sans) == sans)
cas("style : avec </head>, il se pose avant", P.poser_style("<head></head><p>x</p>").index("demonstration-394") < P.poser_style("<head></head><p>x</p>").index("</head>"))
u = P.typo("700 × 150 ÷ 1023 ≈ 102,6 hPa et 247 N·m, 343 m/s, 2 min")
cas("typo : un nombre garde son unité", all(x in u for x in ("102,6&nbsp;hPa", "247&nbsp;N·m", "343&nbsp;m/s", "2&nbsp;min")), u)
cas("typo : une ligne ne finit pas sur « = » ou « ≈ »", "≈&nbsp;102,6" in u, u)
cas("typo : « 3 mâts » et « 2 machines » restent libres", P.typo("3 mâts, 2 machines, 4 hommes") == "3 mâts, 2 machines, 4 hommes")
try: Q.poser(QP, {"page": "x", "questions": [{**J["questions"][0], "pourquoi": " "}]}); vu = "accepté"
except SystemExit: vu = "refusé"
cas("questions : une réponse sans raison est refusée", vu == "refusé", vu)
CB._raisons = {"Quoi ? → la rue": "Parce que."}
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "sequence_x.html"; p.write_text('<ol class="corr-billet"><li><b>1. Quoi&nbsp;?</b>\n    <br>✅ <b>la rue</b>\n    <br>✘ «&nbsp;non&nbsp;»&nbsp;: non.</li></ol>', encoding="utf-8")
    cas("billet : la raison est à poser, puis en place", CB.poser_raisons(str(p), True)[:2] == (0, 1) and CB.poser_raisons(str(p), True)[:2] == (1, 0), p.read_text(encoding="utf-8"))
print("\n%d / %d" % (ok, ok + ko)); sys.exit(1 if ko else 0)
