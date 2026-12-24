"""Banc : un bloc incrusté garde ce que d'autres outils y ont posé après coup (24/12/2026).

Le constat : `incrustations.py --verifier` disait « à mettre à jour » pour 24 séquences sur 25, et le lancer retirait en
silence les boutons 🔊 des consignes (n°379), les mots en relief (n°398) et les réponses justifiées (n°394) posés dans les
blocs depuis leur écriture. Cinq vrais retards se cachaient dans ce bruit, dont une note fausse sur les indices IP.

    python3 tests_incrustations_couches.py      # sortie 0 si tout passe, 1 sinon, 2 si l'outil ne se charge pas
"""
import pathlib
import sys
import types

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
try:
    import incrustations as I
    import reserve_choix as R
    I.nu, I.a_reposer, I.PERDU, R.PLACE, R.AIDE.PLACE, R.CASES.PLACE
except Exception as e:  # noqa: BLE001
    print("⛔ EN PANNE : incrustations.nu / a_reposer ou reserve_choix.PLACE introuvable (%s)" % e)
    raise SystemExit(2)

RES = []


def t(nom, ok, detail=""):
    RES.append(bool(ok))
    print(("✔ " if ok else "✘ ") + nom + ("" if ok else "\n   " + str(detail)[:300]))


# ── un bloc écrit par sa source, puis habillé par les autres outils ─────────────────────────
source = types.ModuleType("donnees_essai_couches")
source.TEXTE = ('<section class="card" id="rc_essai"><p>Le <b>besoin</b>, puis le <b>capteur</b>. <b>Compare</b> avec le QCM.</p>'
                "<p>Une LED suffit.</p></section>")
sys.modules["donnees_essai_couches"] = source
INC = {"id": "essai", "module": "essai_couches", "html": "TEXTE", "sequence": "x.html"}
d, f = I.marqueurs("essai")
page = "<body><h2>a</h2>\n%s\nvieux\n%s\n</body>" % (d, f)
nue = I.poser(INC, page)
t("la première écriture pose le texte de la source", source.TEXTE.split("<b>")[0] in nue and "vieux" not in nue, nue)

VOIX = ('<button type="button" class="voix-consigne" data-voix="voix/c1" aria-pressed="false" aria-label="Écouter la consigne">'
        '🔊 <span class="vc-txt">Écouter</span></button>')
REP = ("\n<!-- questions-394 « a1 » : début (questions.py, donnée raisons/) -->\n<section>Pourquoi ? <b>Relis.</b></section>"
       "\n<!-- questions-394 « a1 » : fin -->")
habillee = (nue.replace("<p>Le <b>besoin</b>", "<p>%sLe besoin" % VOIX)
               .replace("<b>capteur</b>", '<b data-relief="n" data-def="Il mesure.">capteur</b>')
               .replace("<b>Compare</b>", '<b data-relief="c">Compare</b>')
               .replace("le QCM", "le QCM (questionnaire à choix multiples)")
               .replace("Une LED", 'Une <abbr class="sigle" title="diode" tabindex="0">LED</abbr>')
               .replace('id="rc_essai"', 'id="rc_essai" data-reserve-cdc')
               .replace("</section>", REP + "</section>", 1))
I.PERDU.clear()
t("source inchangée : le bloc habillé reste, à l'octet près", I.poser(INC, habillee) == habillee, I.poser(INC, habillee))
t("… et rien n'est dit perdu", I.PERDU == [], I.PERDU)

# ── la source change : le bloc suit, et l'outil dit ce qu'il faut reposer ───────────────────
source.TEXTE = source.TEXTE.replace("Une LED suffit.", "Deux LED suffisent.")
I.PERDU.clear()
apres = I.poser(INC, habillee)
t("source changée : le nouveau texte arrive", "suffisent." in apres and "Une <abbr" not in apres, apres)
t("source changée : l'infobulle du sigle passe dans le nouveau bloc", '<abbr class="sigle" title="diode"' in apres, apres)
t("source changée : la voix, les réponses et les reliefs à reposer sont nommés, avec leur outil",
  len(I.PERDU) == 1 and I.PERDU[0][0] == "essai" and len(I.PERDU[0][1]) == 3
  and "boutons 🔊 : 1" in I.PERDU[0][1][0] and "mots en relief : 2" in I.PERDU[0][1][1]
  and "réponses justifiées : 1" in I.PERDU[0][1][2], I.PERDU)

# un mot changé dans une phrase déjà habillée se voit : l'habillage ne cache pas un vrai retard
t("un mot de la source qui change n'est jamais pris pour de l'habillage",
  I.nu("<p>Le <b>besoin</b>.</p>") != I.nu('<p>Le <b data-relief="n">client</b>.</p>'))

# ── les trois blocs communs se mettent à jour à leur place ───────────────────────────────
corps = ('<main><section id="rc_exigences_4e"></section><script id="donnees-page"></script>'
         '<input type="checkbox" name="cu_5e_e2__batterie"></main>')
une = R.poser("<html><head><title>t</title></head><body>%s</body></html>" % corps)
t("les trois blocs se posent avant </head>", all(b.DEBUT in une for b in (R, R.AIDE, R.CASES)))
suite = une.replace("</head>", "<!-- un autre outil est passé après -->\n</head>")
t("relancés, ils restent où ils sont : un bloc posé depuis par un autre outil reste derrière eux", R.poser(suite) == suite)
vieille = suite.replace(R.DEBUT + "\n<style>\n", R.DEBUT + "\n<style>\n/* une vieille règle */\n", 1)
t("un bloc en retard est remis à jour, à la même place", R.poser(vieille) == suite)
t("aucun repère de travail ne reste dans la page", not any(b.PLACE in R.poser(vieille) for b in (R, R.AIDE, R.CASES)))

# ── un générateur de pages entières : la garde commune (_outils/couches_posees.py) ───────────────────────
import contextlib  # noqa: E402
import io  # noqa: E402
import tempfile  # noqa: E402

import couches_posees as C  # noqa: E402


def refus(chemin, neuf, **k):
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        r = C.refuser(chemin, neuf, **k)
    return r, s.getvalue()


with tempfile.TemporaryDirectory() as tmp:
    p = pathlib.Path(tmp) / "page.html"
    t("une page qui n'existe pas encore s'écrit", refus(p, "<p>a</p>") == (False, ""))
    p.write_text("<p>%sLis.</p><p><b data-relief=\"c\">Compare</b></p>" % VOIX, encoding="utf-8")
    r, dit = refus(p, "<p>Lis.</p><p><b>Compare</b></p>")
    t("une page qui perdrait sa voix et son relief est refusée, et la raison est dite",
      r and "boutons 🔊 : 1" in dit and "mots en relief : 1" in dit and "voix_consignes/poser.py" in dit, dit)
    r, dit = refus(p, "<p>Lis.</p>", forcer=True)
    t("forcée, elle s'écrit, et l'outil dit quoi reposer", not r and "à reposer maintenant" in dit, dit)
    p.write_text("<!-- transfert t1 v1 début --><section>x</section><!-- transfert t1 v1 fin -->", encoding="utf-8")
    r, dit = refus(p, "<section>y</section>")
    t("un bloc posé entre deux marqueurs compte, quel que soit l'outil", r and "bloc « transfert t1 » : 1" in dit, dit)
    t("rien à perdre : pas un mot", refus(p, p.read_text(encoding="utf-8") + "<p>b</p>") == (False, ""))

# ── le dépôt : chaque page qui porte une incrustation est à jour ─────────────────────────
t("chaque séquence du dépôt porte le texte de sa source (incrustations.py --verifier)", I.main(["", "--verifier"]) == 0)

print("\n%d / %d" % (sum(RES), len(RES)))
raise SystemExit(0 if all(RES) else 1)
