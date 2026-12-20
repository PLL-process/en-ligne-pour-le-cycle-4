# -*- coding: utf-8 -*-
"""Engendre un TP de prise en main d'un logiciel à partir d'un scénario JSON.

Ce générateur est **indépendant du logiciel** : Onshape, mBlock 5, un simulateur
de circuits, un tableur. On réécrit le contenu, jamais la forme.

Il rend mécaniques les règles d'or n°72 à n°82 (journal, 9 août 2026) :

  · n°72 — chaque étape porte OBLIGATOIREMENT un champ `voir` : ce que l'élève
    doit constater à l'écran. Le générateur REFUSE d'écrire une étape sans lui.
  · n°73 — le nom du bouton se cite en gras dans `action`, et son icône est
    affichée à côté si `icone` est fourni.
  · n°74 — `avertissement` produit l'encadré « on a le droit d'être imprécis ».
  · n°75 — `exemple: true` ajoute la mention « cette valeur est un exemple »
    sous l'image de l'étape.
  · n°76 — un palier déclare son `niveau_aide` : detaille / allege / resultat.
    Le vérificateur contrôle que l'aide décroît.
  · n°77 — `image_resultat` d'un palier : ce que l'élève doit obtenir.
  · n°79 — le premier palier doit être de type `rangement`.
  · n°80 — `enregistrer: true` sur un palier ajoute le rituel avec son icône.
  · n°81 — aucun champ « question » n'existe dans le format : un TP de prise en
    main ne pose pas de question de cours. C'est une impossibilité, pas une
    consigne.
  · n°82 — le dernier palier doit être de type `recompense`.

Champ facultatif hors règles n°72-82 :

  · `cote_maths` (palier) — l'encart « 📐 Côté maths » : ce que le geste qu'on
    vient de faire veut dire en mathématiques, en CONSTATANT, jamais en interrogeant
    (n°81). Il se place après le critère du palier. Un TP sans ce champ est
    engendré à l'identique.

  · `objet_fini` (scénario) — l'image de l'objet terminé, posée EN TÊTE du TP, sous
    les étiquettes : « 🎯 Ce que tu vas construire ». Demande de Pascal du 03/12/2026
    (« je ne vois pas l'image complète du dé avec le socle complet ») : l'objet fini
    ne se voyait qu'au dernier palier, écran 13 sur 17 du TP de 4e. Trois champs :
    `image` (un fichier de `Images/`, qui doit exister), `alt` (obligatoire), et
    `legende` (obligatoire : elle dit la nature de l'image, « Capture d'écran » ou
    « Image Onshape », comme `SOURCES_MEDIAS.md`). `titre` remplace l'intitulé.
    À l'écran seulement : sur le papier, l'objet fini s'imprime au dernier palier.
    Un TP sans ce champ est engendré à l'identique.

Usage :
    python3 build_tp.py ../scenarios/<scenario>.json
"""
import sys as _sys_ic
_sys_ic.path.insert(0, next(str(d / "_outils") for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "intituler_codes.py").is_file()))
import intituler_codes  # noqa: E402
from expliquer_sigles import infobuller  # noqa: E402  (n°44, décision de Pascal du 22/11/2026)
import html
import os
import json
import pathlib
import re
import sys

G = pathlib.Path(__file__).resolve().parent
D = G.parent
CSS = (G / "gabarit_style.css").read_text(encoding="utf-8")

# Règle d'or n°321 (08/11/2026) : chaque page porte la mention de licence en pied. La mention
# vient de `_outils/licence_cc.py`, source unique ; le générateur la pose lui-même, sinon la
# page régénérée la perd et `verif_chaine.py` dit faux (constaté le 08/11/2026 : 4 écarts sur 4).
sys.path.insert(0, str(D.parents[2] / "_outils"))
from licence_cc import MENTION as MENTION_LICENCE  # noqa: E402

# Le mode mission (un écran à la fois) se pose par SA source unique, `_outils/mode_mission/poser.py` : une page engendrée
# ne se retouche pas à la main (n°283). Décision de Pascal du 25/11/2026 : le mode mission sur tous les documents élèves.
import importlib.util as _iu_mission
_spec_mission = _iu_mission.spec_from_file_location("poser_mission", next(d / "_outils" / "mode_mission" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "mode_mission" / "poser.py").is_file()))
MODE_MISSION = _iu_mission.module_from_spec(_spec_mission); _spec_mission.loader.exec_module(MODE_MISSION)
import importlib.util as _iu_lis  # la lisibilité à l'écran, source unique `_outils/lisibilite_ecran/` : posée ici,
_spec_lis = _iu_lis.spec_from_file_location("poser_lisibilite", next(d / "_outils" / "lisibilite_ecran" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "lisibilite_ecran" / "poser.py").is_file()))
LISIBILITE = _iu_lis.module_from_spec(_spec_lis); _spec_lis.loader.exec_module(LISIBILITE)  # une régénération ne l'efface pas (n°283)
# Les essais prédits (audit ChatGPT du 05/12/2026, n°374) : un palier peut porter `"essai_predit": "<id>"` ; le bloc vient
# de `_generation/essais_predits/<id>.ep` (sa source, écrite à la main) et le moteur commun de `_outils/essai_predit/`.
# Dans un TP de prise en main, la figure porte `data-ep-tp` : on prévoit ce que fera le logiciel, sans question de cours (n°81).
_spec_ep = _iu_lis.spec_from_file_location("poser_essai_predit", next(d / "_outils" / "essai_predit" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "essai_predit" / "poser.py").is_file()))
ESSAI_PREDIT = _iu_lis.module_from_spec(_spec_ep); _spec_ep.loader.exec_module(ESSAI_PREDIT)
# La bulle des compétences (n°388) : posée ici, sinon une régénération l'efface (n°283)
_spec_ib = _iu_lis.spec_from_file_location("poser_infobulle", next(d / "_outils" / "infobulle_competences" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "infobulle_competences" / "poser.py").is_file()))
INFOBULLE = _iu_lis.module_from_spec(_spec_ib); _spec_ib.loader.exec_module(INFOBULLE)
_spec_fr = _iu_lis.spec_from_file_location("poser_film_reperes", next(d / "_outils" / "film_reperes" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "film_reperes" / "poser.py").is_file()))
FILM_REPERES = _iu_lis.module_from_spec(_spec_fr); _spec_fr.loader.exec_module(FILM_REPERES)
_spec_fp = _iu_lis.spec_from_file_location("poser_film_pieces", next(d / "_outils" / "film_2d" / "objets.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "film_2d" / "objets.py").is_file()))
FILM_PIECES = _iu_lis.module_from_spec(_spec_fp); _spec_fp.loader.exec_module(FILM_PIECES)


def essai_predit_html(ident):
    """Le bloc d'un essai prédit, lu dans sa source ; refuse une source absente ou sans `data-ep-tp` (n°81)."""
    src = G / "essais_predits" / (ident + ".ep")
    if not src.is_file():
        raise SystemExit("Essai prédit « %s » : source absente (%s)." % (ident, src))
    bloc = src.read_text(encoding="utf-8").strip()
    if 'id="%s"' % ident not in bloc or not re.search(r'data-ep-tp="[^"]{20,}"', bloc):
        raise SystemExit("Essai prédit « %s » : la figure doit porter id=\"%s\" et data-ep-tp=\"<raison>\" "
                         "(un TP de prise en main ne pose pas de question de cours, n°81)." % (ident, ident))
    return '<div class="essai-predit-tp">' + bloc + EFFACER_PREVISION + "</div>"


# Une page qui garde la prévision de l'élève dans le navigateur sait l'effacer et prévient du poste
# partagé (`_outils/controle_sauvegarde_locale.py` ; deux TP étaient refusés, audit du 10/12/2026).
# Le texte de la note est celui du contrôle (NOTE_POSTE_PARTAGE) ; l'effacement se fait en deux
# clics, sans boîte modale, et retire toutes les clés « atelier-cao: » que le moteur a écrites.
EFFACER_PREVISION = (
    '<p class="saved-note" data-note="poste-partage">🖥️ <b>Ordinateur partagé</b> (salle de techno, CDI — le centre '
    "de documentation et d'information)&nbsp;: un autre élève qui ouvre cette page sur la même session verra tes "
    'réponses.<br>Quand tu as fini&nbsp;: imprime en PDF si tu veux garder une trace, puis clique sur '
    '«&nbsp;🗑 Effacer mes réponses&nbsp;».</p>'
    '<p class="no-print"><button class="btn ghost" id="btnEffacer" type="button" data-ep-effacer>🗑 Effacer mes réponses</button></p>'
    '<script>/* effacer la prévision gardée dans ce navigateur : deux clics, six secondes, pas de boîte modale */\n'
    '(function(){ var b = document.currentScript.previousElementSibling.querySelector("[data-ep-effacer]"), arme = 0, texte = b.textContent;\n'
    '  b.addEventListener("click", function(){ var t = Date.now();\n'
    '    if (arme && t - arme < 6000){ try { Object.keys(localStorage).forEach(function(k){ if (k.indexOf("atelier-cao:") === 0) localStorage.removeItem(k); }); } catch (e) {} location.reload(); return; }\n'
    '    arme = t; b.textContent = "🗑 Clique encore pour confirmer l\'effacement";\n'
    '    setTimeout(function(){ if (arme === t){ arme = 0; b.textContent = texte; } }, 6000); });\n'
    '})();</script>')

STYLE_TP = """
  .palier{background:var(--panel);border:1px solid var(--border);border-radius:12px;
    padding:14px 18px;margin:16px 0}
  .palier > h2{margin-top:2px}
  .niveau{float:right;font-size:.72em;padding:3px 10px;border-radius:999px;
    border:1px solid var(--input-bd);color:var(--sub);font-weight:600}
  .niveau.detaille{border-color:var(--hl);color:var(--hl)}
  .niveau.allege{border-color:var(--warn);color:var(--warn)}
  .niveau.resultat{border-color:var(--ok);color:var(--ok)}
  ol.etapes{padding-left:22px;margin:10px 0}
  ol.etapes > li{margin:12px 0}
  /* 18/12/2026 (audit hebdomadaire, mesure dys) : ce que l'élève doit voir n'est plus en italique — une phrase en
     italique se lit mal pour l'élève dyslexique (British Dyslexia Association) ; le repère 👁 et le filet le disent. */
  .voir{display:block;color:var(--head);margin-top:4px;
    border-left:3px solid var(--head);padding-left:10px}
  .voir::before{content:"👁\\00a0";}
  .btn-icone{height:1.35em;vertical-align:-.3em;margin:0 3px;border-radius:3px;
    background:#fff;padding:1px}
  .avertir{background:#3a2a0d;border:1px solid var(--warn);border-left-width:5px;
    border-radius:8px;padding:9px 13px;margin:10px 0;color:#ffd8a0;font-size:.94em}
  .avertir b{color:var(--warn)}
  .capture{margin:10px 0}
  /* « Où est-ce ? » : l'image du bouton, glissée entre le geste et son
     résultat. Plus petite et décalée, pour qu'on ne la confonde pas avec
     l'état d'écran obtenu. */
  .capture.ou-est-ce{margin:8px 0 8px 1.1rem;border-left:3px solid #ffb300;padding-left:.7rem}
  .capture.ou-est-ce img{max-width:min(100%,520px)}
  .capture img{max-width:100%;height:auto;border:1px solid var(--input-bd);
    border-radius:8px;background:#fff}
  .capture figcaption{font-size:.88em;color:var(--sub);margin-top:6px}
  .capture-absente{margin:8px 0;padding:10px 12px;border:1px dashed #6b7a99;
    border-radius:8px;background:rgba(255,255,255,.03);color:#9bbefc;font-size:.9em}
  .exemple-note{color:var(--warn);font-size:.88em;margin-top:4px}
  .attendu{background:var(--panel2);border:1px solid var(--ok);border-radius:10px;
    padding:11px 14px;margin:12px 0}
  .attendu > b{color:var(--ok)}
  .rituel{color:var(--sub);font-size:.92em;margin-top:10px}
  .recompense{border-color:var(--ok)}
  .critere{background:var(--panel2);border-left:4px solid var(--hl);
    padding:10px 14px;border-radius:0 8px 8px 0;margin:12px 0;font-size:.94em}

  /* ── Le papier (demande de Pascal : pas d'espace vide, pas de titre seul en bas de page,
     le moins de pages possible). Mesuré le 03/12/2026 avec `_outils/mesurer_impression.py` :
     une fenêtre de dialogue capturée s'imprimait sur une demi-page, et l'image suivante,
     qui ne tenait plus, laissait jusqu'à 65 % de blanc.
     · une image ne dépasse pas un tiers de page ; une capture d'écran entière garde toute la
       largeur (c'est elle qui porte les plus petits textes) ;
     · un titre ne reste jamais seul en bas de page, ni l'intitulé « Ce que tu dois obtenir » ;
     · un encadré court ne se coupe pas en deux. ── */
  @media print{
    .capture{margin:6px 0;break-inside:avoid}
    .capture img{max-height:7.6cm;width:auto}
    .attendu .capture img{max-height:6.4cm}
    .capture.ou-est-ce img{max-height:4.6cm}
    h2,h3,.palier > h2,.attendu > b,.card > h2{break-after:avoid}
    .voir,.exemple-note{break-before:avoid}
    .critere,.avertir,.rituel,.voir,.exemple-note{break-inside:avoid}
    .palier{padding:8px 14px;margin:10px 0}
    ol.etapes > li{margin:8px 0}
    .avertir{padding:6px 11px;margin:6px 0}
    .attendu{padding:8px 12px;margin:8px 0}
    .critere{margin:8px 0}
  }
"""

# « Ce que tu vas construire » (champ `objet_fini`) — posé seulement si le scénario en a un,
# pour qu'un TP qui ne s'en sert pas soit engendré à l'identique. L'image est bornée en
# hauteur : à l'écran, l'introduction tient encore sur le premier écran du mode mission.
STYLE_OBJET_FINI = """
  /* L'objet fini, montré avant le premier geste (03/12/2026). */
  .objet-fini{max-width:520px;margin:14px auto 16px}
  .objet-fini .capture{margin:8px 0 0;text-align:center}
  .objet-fini .capture img{max-height:340px;width:auto;max-width:100%;display:block;margin:0 auto}
  .objet-fini .capture figcaption{text-align:left}
  /* Sur le papier, l'image de tête ne s'imprime pas : l'objet fini s'imprime déjà au dernier
     palier. Mesuré le 03/12/2026 avec `_outils/mesurer_impression.py` : imprimée (5,5 cm, puis
     en vignette de 2,4 cm), elle décalait la mise en page — une page de plus sur un ou deux TP,
     des pages remplies à 60 % et un titre seul en bas de page sur « Le dé, en mieux ». Pascal
     veut le moins de pages possible, sans blanc ni titre isolé : le papier reste celui d'avant. */
  @media print{.objet-fini{display:none!important}}
"""

# L'objet en 3D (champ `objet_3d`) — posé seulement si le scénario en a un : un TP qui ne s'en sert pas est engendré à
# l'identique. Le volet suit l'objet fini, replié ; il ne s'imprime pas (l'objet fini s'imprime déjà au dernier palier).
STYLE_OBJET_3D = """
  /* L'objet en 3D, sous l'objet fini (05/12/2026). */
  .o3d-volet{max-width:520px;margin:-4px auto 16px;border:1px solid #274a8a;border-radius:12px;padding:6px 12px;background:#0a1b3d}
  .o3d-volet>summary{cursor:pointer;font-weight:700;color:#9bbefc;min-height:44px;display:flex;align-items:center}
  .o3d-volet .o3d-legende{margin:6px 0 6px 1.2em;padding:0}
  .o3d-volet .o3d-legende li{margin:.25em 0}
  .o3d-volet .o3d-note{font-size:.85em;color:#9bbefc;margin:.4em 0}
  @media print{.o3d-volet{display:none!important}}
"""

# Encart « Côté maths » (champ `cote_maths`) — posé seulement si un palier en a un,
# pour qu'un TP qui ne s'en sert pas soit engendré à l'identique.
STYLE_COTE_MATHS = """
  /* Côté maths : un encart de lecture, pas une question (n°81). */
  .cote-maths{background:rgba(129,251,161,.06);border:1px solid #2e6b45;border-left:5px solid #81fba1;
    border-radius:0 10px 10px 0;padding:10px 14px;margin:12px 0;font-size:.95em}
  .cote-maths > b:first-child{color:#81fba1}
  @media print{.cote-maths{background:#fff!important;border-color:#1f6b3a!important}
    .cote-maths,.cote-maths *{color:#1a1a1a!important}.cote-maths > b:first-child{color:#1f6b3a!important}}
"""


import importlib.util as _iu
import pathlib as _pl

# Règle d'or n°92 — l'agrandisseur d'images. On IMPORTE le bloc au lieu de le
# recopier : régénérer un TP effaçait la loupe injectée après coup, en silence.
# Une page engendrée doit porter elle-même tout ce que les règles exigent.
def _loupe():
    chemin = _pl.Path(__file__).resolve().parents[3] / "audit" / "loupe.py"
    if not chemin.exists():
        raise SystemExit("Règle n°92 : audit/loupe.py est introuvable (%s). "
                         "Le TP ne peut pas être engendré sans l'agrandisseur "
                         "d'images." % chemin)
    spec = _iu.spec_from_file_location("loupe", chemin)
    mod = _iu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.BLOC

def esc(t):
    """Le scénario autorise <b>, <i>, <code> : on n'échappe donc pas tout."""
    return t


def icone(src):
    if not src:
        return ""
    return ' <img class="btn-icone" src="%s" alt="">' % esc(src)


MANQUANTES = []

# Règle d'or n°303 (voir construire) — texte repris tel quel des pages publiées.
N303 = "\n  /* ── Règle d'or n°303 — un lien se lit ───────────────────────────\n     À l'écran ET sur le papier, cliqué ou non. La couleur d'écran est vérifiée\n     contre le fond réel de CETTE page, celle du papier contre le blanc.\n     `a:visited` est écrit parce qu'il ne se MESURE pas : les navigateurs\n     refusent de révéler l'état visité. Sans cette ligne, le lien redevient\n     violet après le premier clic — illisible sur fond sombre. */\n  a,a:where(:visited){color:var(--hl)}\n  @media print{\n    a,a:visited{color:#00309e!important}\n    a.btn,a.button,a.bouton{color:#00309e!important;background:#fff!important;border:1px solid #00309e!important}\n  }\n"


def etape_html(e, i):
    if "voir" not in e or not str(e["voir"]).strip():
        raise SystemExit(
            "Règle n°72 : l'étape %d (« %s ») n'a pas de champ « voir ».\n"
            "Une consigne de manipulation sans retour d'écran attendu laisse l'élève\n"
            "découvrir son erreur trois étapes plus loin. Ajoute ce qu'il doit constater."
            % (i, str(e.get("action", ""))[:60]))
    # Une étape peut porter DEUX images : « ou_est_ce » montre le bouton, dans la
    # barre d'outils, entre le geste et son résultat ; « capture » montre l'état
    # d'écran obtenu. Les confondre force à choisir entre « où je clique » et
    # « ce que j'obtiens » — deux questions différentes.
    out = ["<li>", esc(e["action"]), icone(e.get("icone"))]
    if e.get("ou_est_ce"):
        if not (D / e["ou_est_ce"]).exists():
            MANQUANTES.append(e["ou_est_ce"])
            out.append('<div class="capture-absente">📷 <b>Capture à venir</b> — '
                       'où trouver le bouton.</div>')
        else:
            out.append('<figure class="capture ou-est-ce"><img src="%s" alt="%s">'
                       % (esc(e["ou_est_ce"]), esc(e.get("ou_est_ce_alt", ""))))
            if e.get("ou_est_ce_legende"):
                out.append("<figcaption>%s</figcaption>" % esc(e["ou_est_ce_legende"]))
            out.append("</figure>")
    out.append('<span class="voir">%s</span>' % esc(e["voir"]))
    if e.get("avertissement"):
        out.append('<div class="avertir"><b>À savoir avant de commencer&nbsp;:</b> %s</div>'
                   % esc(e["avertissement"]))
    if e.get("capture"):
        # Une capture annoncée mais absente affiche, dans le navigateur, un cadre
        # blanc cassé : l'élève croit que la page est en panne. On préfère le
        # dire, et le build tient la liste de ce qui manque.
        if not (D / e["capture"]).exists():
            MANQUANTES.append(e["capture"])
            out.append('<div class="capture-absente">📷 <b>Capture à venir</b> — '
                       "l'image de cet écran n'a pas encore été prise. "
                       "Le texte ci-dessus suffit pour agir&nbsp;: %s</div>"
                       % html.escape(e.get("capture_alt", "")))
        else:
            out.append('<figure class="capture"><img src="%s" alt="%s">'
                   % (esc(e["capture"]), html.escape(e.get("capture_alt", ""))))
            if e.get("capture_legende"):
                out.append("<figcaption>%s</figcaption>" % esc(e["capture_legende"]))
            out.append("</figure>")
    ex = e.get("exemple")
    if ex:
        # Une valeur citée dans le TEXTE se recopie aussi aveuglément qu'une
        # valeur lue sur une capture : la mention ne dépend donc pas de l'image.
        # `true` donne la phrase générique ; une chaîne donne l'explication
        # écrite pour cette valeur-là, ce qui vaut toujours mieux.
        # Une LISTE donne plusieurs notes, une idée par paragraphe (règle n°307 : un
        # avertissement de plus de 110 mots était un pavé) ; seule la première porte ⚠️.
        if isinstance(ex, list):
            for i, morceau in enumerate(ex):
                out.append('<p class="exemple-note">%s%s</p>' % ("⚠️ " if i == 0 else "", esc(morceau)))
        else:
            txt = (esc(ex) if isinstance(ex, str) else
                   "Cette valeur est <b>un exemple</b>&nbsp;: ne la recopie pas "
                   "sans réfléchir, choisis la tienne.")
            out.append('<p class="exemple-note">⚠️ %s</p>' % txt)
    out.append("</li>")
    return "".join(out)


NIVEAUX = {"detaille": ("Aide détaillée", "detaille"),
           "allege": ("Aide allégée", "allege"),
           "resultat": ("À toi de jouer", "resultat")}


SANS_ENREGISTREMENT = False


def palier_html(p, n):
    niv = p.get("niveau_aide", "detaille")
    if niv not in NIVEAUX:
        raise SystemExit("Palier « %s » : niveau_aide inconnu (%r)." % (p.get("titre"), niv))
    lab, cls = NIVEAUX[niv]
    # L'ancre #palier-N permet à l'ouverture d'un autre TP de renvoyer à ce geste-là (règle d'or n°304).
    out = ['<section class="palier%s" id="palier-%d">'
           % (" recompense" if p.get("type") == "recompense" else "", n)]
    out.append('<span class="niveau %s">%s</span>' % (cls, lab))
    out.append("<h2>%s &middot; %s</h2>" % (n, esc(p["titre"])))
    if p.get("intro"):
        # Une liste donne un paragraphe par idée (règle n°307).
        for morceau in (p["intro"] if isinstance(p["intro"], list) else [p["intro"]]):
            out.append("<p>%s</p>" % esc(morceau))
    if p.get("cahier_des_charges"):
        # Un palier « à toi » : le besoin est donné en critères, pas en gestes (repère de 3e,
        # « modéliser une forme voulue » ; audit du 10/12/2026 : tout le TP donnait la procédure).
        out.append('<div class="cdc-palier"><b>Ce que ta forme doit tenir&nbsp;:</b><ol>%s</ol></div>'
                   % "".join("<li>%s</li>" % esc(c) for c in p["cahier_des_charges"]))
    if p.get("essai_predit"):
        # avant les gestes : on prévoit ce que fera le logiciel, puis les étapes le font faire (n°374)
        out.append(essai_predit_html(p["essai_predit"]))
    if p.get("etapes"):
        out.append('<ol class="etapes">')
        for i, e in enumerate(p["etapes"], 1):
            out.append(etape_html(e, i))
        out.append("</ol>")
    if p.get("image_resultat"):
        if not (D / p["image_resultat"]).exists():
            MANQUANTES.append(p["image_resultat"])
            out.append('<div class="capture-absente">📷 <b>Image du résultat à venir</b> — '
                       "voici ce que tu dois obtenir, en attendant la photo&nbsp;: %s</div>"
                       % html.escape(p.get("image_resultat_alt", "")))
        else:
            out.append('<div class="attendu"><b>Ce que tu dois obtenir&nbsp;:</b>'
                       '<figure class="capture"><img src="%s" alt="%s">'
                       % (esc(p["image_resultat"]),
                          html.escape(p.get("image_resultat_alt", ""))))
            out.append("</figure></div>")
    if p.get("critere"):
        out.append('<p class="critere">🎯 <b>Tu peux passer à la suite quand&nbsp;:</b> %s</p>'
                   % esc(p["critere"]))
    if p.get("correction"):
        # La correction d'un palier « à toi » : repliée, complète, avec son schéma quand il en faut un.
        out.append('<details class="correction"><summary>📖 Correction (à ouvrir APRÈS ton essai)</summary>')
        for morceau in p["correction"]:
            out.append("<p>%s</p>" % esc(morceau))
        fig = p.get("figure_correction")
        if fig:
            if not (D / fig["src"]).exists():
                raise SystemExit("Palier « %s » : le schéma de la correction manque (%s)." % (p.get("titre"), fig["src"]))
            out.append('<figure class="capture"><img src="%s" alt="%s"><figcaption>%s</figcaption></figure>'
                       % (esc(fig["src"]), html.escape(fig.get("alt", "")), esc(fig.get("legende", ""))))
        out.append("</details>")
    if p.get("cote_maths"):
        out.append('<aside class="cote-maths">📐 <b>Côté maths.</b> %s</aside>'
                   % esc(p["cote_maths"]))
    if p.get("enregistrer"):
        # Règle d'or n°80 — le rituel d'enregistrement. Mais un rituel qui demande
        # un geste impossible fabrique du doute : dans un logiciel qui sauvegarde
        # tout seul, on ne dit pas « enregistre », on dit « c'est déjà enregistré ».
        if SANS_ENREGISTREMENT:
            out.append('<p class="rituel">💾 <b>Point de reprise.</b> '
                       "Tu n'as rien à enregistrer&nbsp;: c'est déjà fait, tout seul, "
                       "depuis le début. Si le poste redémarrait maintenant, tu "
                       "retrouverais ton travail exactement ici.</p>")
        else:
            out.append('<p class="rituel">💾 <b>Enregistre ton travail maintenant.</b> '
                       "C'est le moment&nbsp;: si le poste redémarre, tu ne perds rien.</p>")
    out.append("</section>")
    return "".join(out)


def construire(scenario_path: pathlib.Path, sortie_ailleurs=None) -> pathlib.Path:
    s = json.loads(scenario_path.read_text(encoding="utf-8"))
    global SANS_ENREGISTREMENT
    SANS_ENREGISTREMENT = bool(s.get("logiciel_sans_enregistrement"))
    paliers = s["paliers"]

    # ── Règles de structure, contrôlées avant toute écriture ────────────────
    if paliers[0].get("type") != "rangement":
        raise SystemExit("Règle n°79 : le premier palier doit être de type « rangement ». "
                         "Un travail qu'on ne retrouve pas à la séance suivante n'a pas eu lieu.")
    if paliers[-1].get("type") != "recompense":
        raise SystemExit("Règle n°82 : le dernier palier doit être de type « recompense ». "
                         "Après un TP long, l'élève repart avec une image dont il est fier.")
    ordre = {"detaille": 0, "allege": 1, "resultat": 2}
    vus = [ordre[p.get("niveau_aide", "detaille")] for p in paliers]
    if max(vus) == 0 and len(paliers) > 3:
        raise SystemExit("Règle n°76 : tous les paliers sont en aide détaillée. "
                         "Un guidage qui ne s'allège jamais fait exécuter, il n'apprend pas.")
    for a, b in zip(vus, vus[1:]):
        if b < a - 0:
            pass  # on autorise un retour en arrière ponctuel : nouveau geste, nouvelle aide

    # Règle d'or n°88 : un TP dans lequel on entre sans pouvoir revenir à sa
    # séquence est une impasse. Le scénario doit dire d'où l'on vient.
    rap = s.get("rappel_spiralaire") or {}
    if s.get("niveau") in ("4e", "3e") and not rap:
        raise SystemExit(
            "Règle n°87 (clé de voûte) : un TP de %s s'appuie sur des gestes antérieurs et doit\n"
            "s'ouvrir sur eux. Depuis la règle d'or n°304, il nomme ce qui DEVRAIT être en place :\n"
            'Ajoute au JSON : "rappel_spiralaire": {"verifier": [{"texte": "Je sais…", "code": "5e_C7.6",\n'
            '  "lien": "tp_….html#palier-N", "libelle": "refais…"}], "change": "…", "filet": "…"}'
            % s["niveau"])
    if rap.get("deja"):
        # Pascal change de collège chaque année : « En 5e, tu as… » est faux pour presque tous ses élèves,
        # et met en défaut celui qui ne l'a pas fait (règle d'or n°304, 21/09/2026).
        raise SystemExit("Règle d'or n°304 : l'ouverture ne dit pas le passé. Le champ « deja » est refusé ;\n"
                         "écris « verifier » : les compétences qui devraient être en place, chacune avec\n"
                         "son code et un lien pour la reprendre.")
    if rap and not (rap.get("verifier") and rap.get("change")):
        raise SystemExit("Règle n°304 : l'ouverture nomme ce qui devrait être en place (verifier) "
                         "et ce qui CHANGE dans ce TP (change).")
    lignes = []
    for i, v in enumerate(rap.get("verifier", []), 1):
        manque = [k for k in ("texte", "code", "lien", "libelle") if not v.get(k)]
        if manque:
            raise SystemExit("Règle n°304, point 4 : chaque compétence nommée offre un moyen de la "
                             "rattraper — il manque %s à la ligne %d." % (", ".join(manque), i))
        lignes.append(
            '    <li>\n'
            '      <div class="ligne"><input type="checkbox" id="ouv_%d"><label for="ouv_%d">%s '
            '<span class="code-verif">%s</span></label></div>\n'
            '      <p class="rattrapage">→ pas encore sûr·e ? <a href="%s">%s</a></p>\n'
            '    </li>\n' % (i, i, v["texte"], v["code"], v["lien"], v["libelle"]))
    rappel = ("" if not rap else
              '<section class="card rappel-spiralaire" aria-labelledby="rap-t">\n'
              '  <h2 id="rap-t">&#128260; Avant de commencer&nbsp;: ce que je vérifie</h2>\n'
              '  <p class="verif-consigne">Pour toi, sans note&nbsp;: coche ce qui est déjà en place. '
              'Sous chaque ligne, un lien pour le reprendre si tu n\'en es pas sûr·e.</p>\n'
              '  <ul class="verif">\n%s  </ul>\n'
              '  <p class="change"><b>Dans ce TP&nbsp;:</b> %s</p>\n%s</section>\n'
              % ("".join(lignes), rap["change"],
                 ('  <p class="filet">%s</p>\n' % rap["filet"]) if rap.get("filet") else ""))

    # Règle d'or n°256 : ce qui est codé en dur dans un générateur devient faux
    # dans tous les fichiers qu'il produit, sauf un. « Et maintenant ? » était
    # écrit ici, au futur de la 5e — et les TP de 4e et de 3e le portaient mot
    # pour mot : « on repartira de ces gestes-là, en 4e ». Le scénario le dit
    # maintenant, et le générateur REFUSE de l'inventer.
    ens = s.get("et_ensuite") or {}
    if not (ens.get("acquis") and ens.get("bouton")):
        raise SystemExit(
            "Règle n°256 : chaque TP doit dire ce qu'on sait faire APRÈS lui, et\n"
            "vers quoi l'on repart. Le générateur ne l'invente pas.\n"
            'Ajoute au JSON : "et_ensuite": {"acquis": "…", "bouton": "…", "note": "…"}')
    et_ensuite = ('<section class="card et-ensuite">\n'
                  '  <h2>&#10145; Et maintenant&nbsp;?</h2>\n'
                  '  <p>%s</p>\n'
                  '  <p><a class="btn" href="@@RETOUR@@">%s</a></p>\n%s</section>'
                  % (ens["acquis"], ens["bouton"],
                     ('  <p class="note">%s</p>\n' % ens["note"]) if ens.get("note") else ""))

    # Le bandeau d'entrée : ce qu'il faut savoir AVANT de cliquer (connexion,
    # compte, ce qui s'évalue ailleurs). Facultatif, mais jamais inventé.
    apres = s.get("apres") or []
    if isinstance(apres, str):
        apres = [apres]
    apres = "".join(x + "\n" for x in apres)

    avant = s.get("avant_de_commencer") or []
    if isinstance(avant, str):
        avant = [avant]
    avant_bloc = ("" if not avant else
                  '<div class="card avertir">\n%s</div>\n'
                  % "".join(("  %s\n" if x.lstrip().startswith("<p") else "  <p>%s</p>\n") % x
                            for x in avant))

    retour = str(s.get("retour_sequence", "")).strip()
    if not retour:
        raise SystemExit(
            "Règle n°88 : le scénario n'indique pas « retour_sequence ».\n"
            "Ajoute au JSON, par exemple :\n"
            '    "retour_sequence": "../5e/5e_C7.1/sequence_5e_C7_mini-projet-objet.html"')
    if not (D / retour).exists():
        raise SystemExit("Règle n°88 : « retour_sequence » vise un fichier qui n'existe "
                         "pas : %s" % (D / retour))

    # L'objet fini en tête (champ facultatif `objet_fini`, 03/12/2026). Une image annoncée
    # et absente, ou sans texte alternatif ni légende, arrête la génération : en tête de
    # page, un cadre vide serait la première chose que l'élève verrait.
    of = s.get("objet_fini") or {}
    objet_bloc = ""
    if of:
        manque = [k for k in ("image", "alt", "legende") if not str(of.get(k, "")).strip()]
        if manque:
            raise SystemExit("« objet_fini » : champ(s) manquant(s) ou vide(s) : %s.\n"
                             'Attendu : "objet_fini": {"image": "Images/….png", "alt": "…", '
                             '"legende": "Capture d\'écran : …"}' % ", ".join(manque))
        if not (D / of["image"]).exists():
            raise SystemExit("« objet_fini » vise une image qui n'existe pas : %s" % (D / of["image"]))
        objet_bloc = ('<div class="attendu objet-fini"><b>%s&nbsp;:</b>'
                      '<figure class="capture"><img src="%s" alt="%s">'
                      '<figcaption>%s</figcaption></figure></div>\n'
                      % (esc(of.get("titre", "🎯 Ce que tu vas construire")), esc(of["image"]),
                         html.escape(of["alt"]), esc(of["legende"])))

    # L'objet fini en 3D (champ facultatif `objet_3d`, 05/12/2026 — audit « Ultra-premium total », C) : sous
    # l'image de l'objet fini, un volet REPLIÉ (n°378) où l'élève fait tourner l'objet et le coupe. La vue commune
    # (_ressources-communes/objet3d/) ne charge rien avant le clic ; l'affiche est l'image fixe (impression, sans
    # WebGL). Les fichiers du modèle et des affiches sont écrits par _generation/objet_3d_<nom>/assembler.py.
    o3 = s.get("objet_3d") or {}
    tete_3d = ""
    if o3:
        if not of:
            raise SystemExit("« objet_3d » demande « objet_fini » : la 3D s'ajoute à l'image, elle ne la remplace pas.")
        for k in ("id", "global", "modele", "affiche", "affiche_etroite", "alt", "resume", "consigne", "bouton", "options", "legende"):
            if not o3.get(k):
                raise SystemExit("« objet_3d » : champ manquant ou vide : %s" % k)
        for k in ("modele", "affiche", "affiche_etroite"):
            if not (D / o3[k]).exists():
                raise SystemExit("« objet_3d » vise un fichier qui n'existe pas : %s (lancer assembler.py)" % (D / o3[k]))
        # relatif au dossier de l'atelier, où vit la page (comme le lien d'accueil « ../../../index.html ») : une
        # génération ailleurs (verif_chaine.py compare dans un dossier temporaire) doit écrire la même page
        commun = os.path.relpath(D.parents[2] / "_ressources-communes" / "objet3d", D).replace(os.sep, "/")
        tete_3d = ('<link rel="stylesheet" href="%s/objet3d.css">\n<script src="%s/objet3d-amorce.js" defer></script>\n'
                   % (commun, commun))
        oid = o3["id"]
        objet_bloc += (
            '<details class="o3d-volet" id="%(id)sVolet">\n<summary>%(resume)s</summary>\n<p>%(consigne)s</p>\n'
            '<figure class="o3d" id="%(id)s" data-o3d-moteur="%(commun)s/objet3d.js" data-o3d-modele="%(modele)s" '
            'data-o3d-global="%(glob)s" data-o3d-aide="%(id)sAide" data-o3d-options=\'%(opts)s\'>\n<picture>'
            '<source media="(max-width: 600px)" srcset="%(etroite)s"><img src="%(affiche)s" width="800" height="600" '
            'loading="lazy" data-loupe="non" alt="%(alt)s"></picture>\n</figure>\n'
            '<button type="button" class="o3d-btn" aria-controls="%(id)s" hidden>%(bouton)s</button>\n'
            '<p class="o3d-aide" id="%(id)sAide">Fais glisser pour tourner&nbsp;; molette ou deux doigts pour zoomer. '
            'Au clavier&nbsp;: flèches pour tourner, + et − pour zoomer, 0 pour revenir au départ.</p>\n'
            '<ol class="o3d-legende">%(legende)s</ol>\n<p class="o3d-note">C\'est un modèle simplifié, calculé avec '
            'les mêmes variables que ton Variable Studio&nbsp;: ce n\'est pas une capture d\'Onshape.</p>\n</details>\n'
            % {"id": oid, "resume": esc(o3["resume"]), "consigne": esc(o3["consigne"]), "commun": commun,
               "modele": esc(o3["modele"]), "glob": esc(o3["global"]),
               "opts": html.escape(json.dumps(o3["options"], ensure_ascii=False), quote=True),
               "etroite": esc(o3["affiche_etroite"]), "affiche": esc(o3["affiche"]), "alt": html.escape(o3["alt"]),
               "bouton": esc(o3["bouton"]), "legende": "".join("<li>%s</li>" % esc(l) for l in o3["legende"])})

    corps = "".join(palier_html(p, i) for i, p in enumerate(paliers, 1))
    # une étiquette = un code du programme, en `badge code` : elle reçoit la bulle de la compétence (n°388, n°390) ;
    # « 3e_C7.2 · 3e_C7.6 » donne deux étiquettes. Le reste (durée, prolongement, sécurité) reste en `badge theme`.
    def _badge(b):
        codes = ["%se_C%s.%s" % c for c in intituler_codes.codes_de(b)] if re.search(r"[345]e_C\d", b) else []
        if codes:
            return " ".join('<span class="badge code">%s</span>' % c for c in codes)
        return '<span class="badge theme">%s</span>' % esc(b)
    badges = "".join(_badge(b) for b in s.get("badges", []))

    page = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="%(desc)s">
<meta name="mode-mission" content="force">
<title>%(titre_page)s</title>
<style>
%(css)s
%(css_tp)s
.rappel-spiralaire{border-left:5px solid var(--accent,#61dafb)}
.rappel-spiralaire .change{margin:.6em 0;padding:.6em .8em;border-radius:8px;
 background:rgba(255,255,255,.04);border:1px dashed #274a8a}
.rappel-spiralaire .filet{font-size:.92em;opacity:.85}
.rappel-spiralaire .verif{list-style:none;margin:.4em 0 .6em;padding:0}
.rappel-spiralaire .verif li{margin:.55em 0}
.rappel-spiralaire .verif .ligne{display:flex;align-items:flex-start;gap:.6em}
.rappel-spiralaire .verif input[type=checkbox]{flex:none;width:18px;height:18px;margin:.2em 0 0;accent-color:var(--accent,#61dafb);cursor:pointer}
.rappel-spiralaire .verif label{cursor:pointer}
.rappel-spiralaire .verif .code-verif{display:inline-block;font-size:.82em;opacity:.85;white-space:nowrap;margin-left:.3em}
.rappel-spiralaire .verif .rattrapage{margin:.2em 0 0 calc(18px + .6em);font-size:.93em}
.rappel-spiralaire .verif-consigne{margin:.2em 0 .3em;font-size:.95em}
@media print{.rappel-spiralaire .verif-consigne,.rappel-spiralaire .verif label,.rappel-spiralaire .verif .code-verif,.rappel-spiralaire .verif .rattrapage{color:#041a40!important;opacity:1!important}}
#navharm{display:flex;flex-wrap:wrap;gap:10px;max-width:900px;margin:14px auto 0;padding:0 18px}
#navharm a{padding:6px 12px;border:1.5px solid #274a8a;border-radius:999px;background:#0d2347;
 color:#9bbefc;font-size:.92em;text-decoration:none;line-height:1.2}
#navharm a:hover{border-color:#61dafb;color:#61dafb}
@media print{#navharm{display:none}}

.cdc-palier{border:1.5px solid #274a8a;border-radius:10px;padding:.55em .9em;margin:.7em 0;background:rgba(97,218,251,.06)}
.cdc-palier ol{margin:.35em 0 .1em 1.2em;padding:0}.cdc-palier li{margin:.25em 0}
@media print{.cdc-palier{background:#fff!important;border-color:#00309e!important}}
/* règle d'or n°305 — une activité qui demande Internet le dit à son début */
.activite-en-ligne{border-left:4px solid #ffd66b;background:rgba(255,214,107,.12);padding:.55em .85em;border-radius:0 8px 8px 0;margin:.6em 0 .8em;font-size:.95em;line-height:1.45}
@media print{.activite-en-ligne,.activite-en-ligne b{color:#1a1a1a!important}.activite-en-ligne{background:#fff8e1!important;border-left-color:#8a6400!important}}
</style>
</head>
<body>
<nav id="navharm" aria-label="Navigation du site">
  <a href="../../../index.html">&#8962; Accueil</a>
  <a href="%(retour)s">&#8592; Revenir à la séquence de %(niveau)s</a>
</nav>
<main>
<div class="page">
<h1>%(titre)s</h1>
<p class="sous">%(sous)s</p>
<div class="badges"><span class="badge niveau">%(niveau)s</span>
<span class="badge code">%(logiciel)s</span>%(badges)s</div>
%(objet)s<p class="legende-badges">🧭 <b>Comment lire ce TP.</b> En clair, <b>ce que tu fais</b>.
Après <span style="color:var(--head)">👁, dans un filet coloré, ce que tu dois voir se
produire à l'écran</span> — si tu ne le vois pas, ne continue pas&nbsp;: reprends l'étape.
Les encadrés orange préviennent des pièges. À la fin de chaque partie, une image te montre
<b>ce que tu dois obtenir</b>&nbsp;: compare, tu n'as besoin de personne pour te corriger.</p>
%(avant)s%(rappel)s
%(corps)s

%(et_ensuite)s
%(apres)s<footer>%(pied)s%(licence)s
</footer>
</div>
</main>
@@LOUPE@@
</body>
</html>
""" % {"desc": html.escape(s.get("description", "")), "titre_page": html.escape(s["titre_page"]),
       "css": CSS, "css_tp": STYLE_TP + (STYLE_OBJET_FINI if of else "") + (STYLE_OBJET_3D if o3 else "") + (STYLE_COTE_MATHS if any(p.get("cote_maths") for p in paliers) else ""), "titre": esc(s["titre"]), "sous": esc(s["sous_titre"]),
       "niveau": esc(s["niveau"]), "logiciel": esc(s["logiciel"]), "badges": badges,
       "corps": corps, "pied": esc(s.get("pied", "Ressource originale.")), "licence": MENTION_LICENCE,
       # ce qui suit « Et ensuite » : traces à garder, « Prêt·e à t'entraîner », Bonus
       # (règle n°4 §4). HTML brut, ligne à ligne, tel quel — le scénario en est la
       # source ; l'écrire dans la page engendrée s'efface à la régénération (n°283).
       "apres": apres,
       "retour": retour, "rappel": rappel, "avant": avant_bloc, "objet": objet_bloc,
       "et_ensuite": et_ensuite.replace("@@RETOUR@@", retour)}

    sortie = pathlib.Path(sortie_ailleurs) if sortie_ailleurs else D / s["fichier_sortie"]
    # La loupe est posée ICI, après la mise en forme : le bloc contient des
    # « % » (max-width:100%) que l'opérateur de formatage prendrait pour des
    # jetons. Une seule source, importée, jamais recopiée.
    # Règle d'or n°303 — un lien se lit, à l'écran comme sur le papier. Le bloc se
    # glisse dans le <style> de la loupe, là où la retouche du 21/09 l'avait posé à
    # la main dans les pages : l'écrire ici évite qu'une régénération l'efface.
    page = page.replace("@@LOUPE@@", _loupe().replace("</style>", N303 + "</style>", 1))
    if tete_3d:
        page = page.replace("</head>", tete_3d + "</head>", 1)
    if "@@LOUPE@@" in page or "loupe-images-v2" not in page:
        raise SystemExit("Règle n°92 : l'agrandisseur d'images n'a pas été posé "
                         "dans la page — arrêt avant écriture.")
    if sum(1 for p in paliers if p.get("essai_predit")) > 1:
        raise SystemExit("Deux essais prédits dans un TP : le bouton « Effacer mes réponses » (id btnEffacer) "
                         "serait en double — n'en garder qu'un, sous le dernier essai.")
    if any(p.get("essai_predit") for p in paliers):
        page = ESSAI_PREDIT.poser(page)   # le moteur commun des essais prédits, une fois, dans <head>
    page = intituler_codes.poser_texte(page)   # chaque étiquette de code dit sa compétence au survol (17/11/2026)
    page = INFOBULLE.poser(page)   # et l'ouvre en toutes lettres au doigt comme à la souris (n°388, source unique)
    page = infobuller(page)   # chaque sigle s'explique : QCM en clair, les autres en infobulle (n°44, 22/11/2026)
    # le mode mission : un palier par écran — le modèle de démonstration aussi, depuis le 26/11/2026 (Pascal : « tout
    # doit être en mode mission ») ; la dispense `"sans_mode_mission"` du scénario est retirée
    page = MODE_MISSION.poser(page)
    page = LISIBILITE.poser_page(page, sortie)   # la lisibilité à l'écran, en dernier (n°283)
    # règle d'or n°384 (le site se garde hors ligne) : le bloc « réseau », s'il existe déjà dans le dépôt — sans lui, une
    # régénération effacerait le bloc posé par `_outils/hors_ligne/poser.py`
    _hl = pathlib.Path(__file__).resolve().parents[4] / "_outils" / "hors_ligne" / "poser.py"
    if _hl.exists():
        _spec_hl = _iu.spec_from_file_location("hors_ligne_poser", _hl)
        _mod_hl = _iu.module_from_spec(_spec_hl); _spec_hl.loader.exec_module(_mod_hl)
        page = _mod_hl.poser(page, _mod_hl.racine_de(D / s["fichier_sortie"]))
    # le film « pièce par pièce » de l'objet 3D (chantier « animations uniformes ») : `Films/` se cherche à côté de la page
    # du dépôt, pas de `--sortie` — `verif_chaine.py` engendre dans un dossier temporaire et compare octet par octet
    # (audit du 20/12/2026 : le TP de 4e perdait son film dans le témoin)
    page = FILM_PIECES.poser_texte(page, D / s["fichier_sortie"])
    page = FILM_REPERES.poser_texte(page)   # les numéros de l'objet 3D se touchent (n°392), en dernier : avant </body>
    # la voix des consignes (n°379, #1373 du 20/12/2026), source unique `_outils/voix_consignes/` : sans elle, une
    # régénération effaçait les boutons 🔊 et le lecteur (audit du 20/12/2026 : 28 fichiers de dérive)
    _vx = pathlib.Path(__file__).resolve().parents[4] / "_outils" / "voix_consignes" / "poser.py"
    if _vx.exists():
        _spec_vx = _iu.spec_from_file_location("voix_poser", _vx)
        _mod_vx = _iu.module_from_spec(_spec_vx); _spec_vx.loader.exec_module(_mod_vx)
        # les fichiers `voix/` se cherchent à côté de la page du dépôt, pas de `--sortie` (verif_chaine.py engendre dans
        # un dossier temporaire et compare octet par octet)
        page, _ = _mod_vx.poser(page, str(D / s["fichier_sortie"]))
    sortie.write_text(page, encoding="utf-8")
    n_etapes = sum(len(p.get("etapes", [])) for p in paliers)
    print("TP écrit : %s (%d paliers, %d étapes, %d o)"
          % (sortie.name, len(paliers), n_etapes, sortie.stat().st_size))
    if MANQUANTES:
        print("\n%d capture(s) annoncée(s) mais absente(s) — la page l'indique "
              "au lieu d'afficher un cadre vide :" % len(MANQUANTES))
        for m in MANQUANTES:
            print("   · %s" % m)
        print("Tant qu'elles manquent, ce TP n'est pas publiable en l'état.")
    print("Étape suivante : python3 verif_guidage.py %s" % sortie.name)
    return sortie


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        raise SystemExit(__doc__)
    ailleurs = [a for a in sys.argv[1:] if a.startswith("--sortie=")]
    construire(pathlib.Path(args[0]).resolve(),
               pathlib.Path(ailleurs[0].split("=", 1)[1]) if ailleurs else None)
