# -*- coding: utf-8 -*-
"""Assemble la page de l'atelier de planification des tâches (C7.1).

Aucun nombre n'est écrit à la main dans le HTML produit : les durées, les dates
au plus tôt, les marges, le chemin le plus long et la durée totale des trois
projets sont lus dans `_corrige_calcule.json`, lui-même écrit par
`_verifier_planning.py` à partir du seul CSV (règles n°48 et n°54).

Le style vient de `gabarit_style.css`, copie du gabarit harmonisé du dépôt : la
page de l'atelier doit ressembler aux séquences, pas inventer sa propre langue
visuelle.
"""
import importlib.util as _iu
import json
import re
import html
import pathlib
import sys

# Règle d'or n°321 (08/11/2026) : la mention de licence vient de `_outils/licence_cc.py`, source
# unique ; le générateur la pose lui-même, sinon la page régénérée la perd et verif_chaine.py dit
# faux (constaté le 10/11/2026 : 3 écarts sur 3).
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "_outils"))
from licence_cc import MENTION as MENTION_LICENCE  # noqa: E402
from expliquer_sigles import infobuller  # noqa: E402  chaque sigle s'explique (n°44, 22/11/2026)

# Le mode mission (un écran à la fois) se pose par SA source unique, `_outils/mode_mission/poser.py` : une page engendrée
# ne se retouche pas à la main (n°283). Décision de Pascal du 25/11/2026 : le mode mission sur tous les documents élèves.
import importlib.util as _iu_mission
_spec_mission = _iu_mission.spec_from_file_location("poser_mission", next(d / "_outils" / "mode_mission" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "mode_mission" / "poser.py").is_file()))
MODE_MISSION = _iu_mission.module_from_spec(_spec_mission); _spec_mission.loader.exec_module(MODE_MISSION)
import importlib.util as _iu_lis  # la lisibilité à l'écran, source unique `_outils/lisibilite_ecran/` : posée ici,
_spec_lis = _iu_lis.spec_from_file_location("poser_lisibilite", next(d / "_outils" / "lisibilite_ecran" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "lisibilite_ecran" / "poser.py").is_file()))
LISIBILITE = _iu_lis.module_from_spec(_spec_lis); _spec_lis.loader.exec_module(LISIBILITE)  # une régénération ne l'efface pas (n°283)

G = pathlib.Path(__file__).resolve().parent
D = G.parent
C = json.loads((D / "_corrige_calcule.json").read_text(encoding="utf-8"))
CSS = (G / "gabarit_style.css").read_text(encoding="utf-8")

P5, P4, P3 = C["indicateur-rangement-hall"], C["jardin-connecte-brooklyn"], C["capteur-confort-ny"]


# Règle d'or n°92 — l'agrandisseur d'images. On IMPORTE le bloc au lieu de le
# recopier : régénérer la page effaçait la loupe injectée après coup, en silence.
# Une page engendrée doit porter elle-même tout ce que les règles exigent.
# (même geste que atelier-cao/_generation/build_tp.py — même trou, même remède.)
def _loupe():
    chemin = pathlib.Path(__file__).resolve().parents[3] / "audit" / "loupe.py"
    if not chemin.exists():
        raise SystemExit("Règle n°92 : audit/loupe.py est introuvable (%s). "
                         "La page ne peut pas être engendrée sans l'agrandisseur "
                         "d'images." % chemin)
    spec = _iu.spec_from_file_location("loupe", chemin)
    mod = _iu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.BLOC


# Règle d'or n°298 amendée (07/11/2026) — le référentiel revient sur la page, REPLIÉ.
# Même geste que la loupe : une seule source, importée. La carte vit dans la synthèse
# professeur (bloc `referentiel-eleve`, déplacé là le 28/10/2026) ; l'outil du dépôt la
# recopie dans un dépliant fermé sous les étiquettes, et traduit pour l'élève les mots
# de fabrique (n°309). Une régénération ne peut plus l'oublier.
def _replier(html):
    chemin = pathlib.Path(__file__).resolve().parents[4] / "_outils" / "replier_referentiel.py"
    if not chemin.exists():
        raise SystemExit("n°298 amendée : _outils/replier_referentiel.py est introuvable (%s)." % chemin)
    spec = _iu.spec_from_file_location("replier_referentiel", chemin)
    mod = _iu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.replier_depuis_synthese(html, D / "Synthèses" / "synthese_professeur_C7.1_planification.html")


# Règle d'or n°326 (17/11/2026) — les onglets se parcourent au clavier (← → Début Fin). Même geste que la loupe :
# le bloc est posé par l'outil du dépôt, une seule source, jamais recopié. Avant le 18/11/2026, `onglets_clavier.py
# --ecrire` l'avait posé sur les pages publiées, pas ici : une régénération l'effaçait.
def _onglets(html):
    chemin = pathlib.Path(__file__).resolve().parents[4] / "_outils" / "onglets_clavier.py"
    if not chemin.exists():
        raise SystemExit("n°326 : _outils/onglets_clavier.py est introuvable (%s)." % chemin)
    spec = _iu.spec_from_file_location("onglets_clavier", chemin)
    mod = _iu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.poser(html), mod.DEBUT


# Règle d'or n°340 (18/11/2026) — une réponse changée après la vérification retire la validation. Même geste : le bloc
# est posé par l'outil du dépôt, une seule source.
def _retrait(html):
    chemin = pathlib.Path(__file__).resolve().parents[4] / "_outils" / "retrait_validation.py"
    if not chemin.exists():
        raise SystemExit("n°340 : _outils/retrait_validation.py est introuvable (%s)." % chemin)
    spec = _iu.spec_from_file_location("retrait_validation", chemin)
    mod = _iu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.poser(html), mod.DEBUT


# Onglets de séance (19/11/2026) et en-tête replié au téléphone (19/11/2026) : posés à la main sur les pages publiées
# par `_outils/onglets_seance.py` et `_outils/entete_telephone.py`, ils ne venaient pas d'ici — une régénération les
# effaçait (audit du 22/11/2026, PR #867 : dérive des générateurs). Même geste que les deux blocs ci-dessus.
def _outil(nom):
    chemin = pathlib.Path(__file__).resolve().parents[4] / "_outils" / (nom + ".py")
    if not chemin.exists():
        raise SystemExit("_outils/%s.py est introuvable (%s)." % (nom, chemin))
    spec = _iu.spec_from_file_location(nom, chemin)
    mod = _iu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# Règle d'or n°303 — un lien se lit, à l'écran comme sur le papier. Texte repris
# tel quel des pages publiées (retouche du 21/09/2026). Le bloc se glisse dans le
# <style> de la loupe, là où la retouche l'avait posé à la main : l'écrire ici
# évite qu'une régénération l'efface.
N303 = ("\n  /* ── Règle d'or n°303 — un lien se lit ───────────────────────────\n"
        "     À l'écran ET sur le papier, cliqué ou non. La couleur d'écran est vérifiée\n"
        "     contre le fond réel de CETTE page, celle du papier contre le blanc.\n"
        "     `a:visited` est écrit parce qu'il ne se MESURE pas : les navigateurs\n"
        "     refusent de révéler l'état visité. Sans cette ligne, le lien redevient\n"
        "     violet après le premier clic — illisible sur fond sombre. */\n"
        "  a,a:where(:visited){color:var(--hl)}\n"
        "  @media print{\n"
        "    a,a:visited{color:#00309e!important}\n"
        "    a.btn,a.button,a.bouton{color:#00309e!important;background:#fff!important;border:1px solid #00309e!important}\n"
        "  }\n")

# — impression : fond blanc, couleurs conservées (décision du 02/09/2026). Bloc
# par niveau (les champs de réponse imprimables n'ont pas les mêmes id d'un
# parcours à l'autre) — texte repris tel quel des pages publiées, jamais retapé :
# une régénération l'effaçait silencieusement, comme la loupe et le n°303.
IMPRESSION = {
 "5e": """



@media print{
/* — impression : fond blanc, couleurs conservées (décision du 02/09/2026) — */
  .filet{opacity:1!important}
  #a1_5_1,#a1_5_2,#a1_5_3,#be_1,#be_2,#be_3,#exp_bandes,#exp_gp,#gp_1,#gp_2,#gp_3,#gp_4,#gp_5,#hyp1,#hyp2,#p5_1,#p5_2,#p5_3,#p5_4,#p5_bilan,#pos_1,#pos_2,#pos_3,.aide,.badge,.card,.card figure,.change,.correction,.defi,.legende-badges,.pourquoi,.tablewrap th,.voie{background:#fff!important;background-image:none!important;border-color:#999!important;box-shadow:none!important}
  .card b,.gantt b{color:#047fa0!important}
  .retenir,.retenir b{color:#048827!important}
  .card figcaption,.legende-badges,.legende-badges b,.voie h4{color:#0a1b3d!important}
  .aide summary,.q option{color:#0b1b39!important}
  .badge{color:#0d2347!important}
  .piege,.piege b{color:#111111!important}
  .card span,.page code,.page footer,.q span,.sous{color:#1a6af8!important}
  .correction summary,.jalon{color:#946b00!important}
}""",
 "4e": """



@media print{
/* — impression : fond blanc, couleurs conservées (décision du 02/09/2026) — */
  .filet{opacity:1!important}
  #a1_taches,#be_1,#be_2,#be_3,#exp_bandes,#exp_gp,#gp_1,#gp_2,#gp_3,#gp_4,#gp_5,#hyp1,#hyp2,#p4_1,#p4_2,#p4_3,#p4_fin,#p4_para,#p4a_B,#p4a_C,#p4a_D,#p4a_E,#p4a_F,#p4a_G,#p4a_H,#p4a_I,#p4d_B,#p4d_C,#p4d_D,#p4d_E,#p4d_F,#p4d_G,#p4d_H,#pos_1,#pos_2,#pos_3,.aide,.badge,.card,.card figure,.change,.correction,.defi,.legende-badges,.pourquoi,.tablewrap th,.voie{background:#fff!important;background-image:none!important;border-color:#999!important;box-shadow:none!important}
  .card b,.gantt b{color:#047fa0!important}
  .retenir,.retenir b{color:#048827!important}
  .card figcaption,.legende-badges,.legende-badges b,.voie h4{color:#0a1b3d!important}
  .aide summary,.q option{color:#0b1b39!important}
  .badge{color:#0d2347!important}
  .piege,.piege b{color:#111111!important}
  .card span,.page code,.page footer,.q span,.sous{color:#1a6af8!important}
  .correction summary,.jalon{color:#946b00!important}
}""",
 "3e": """



@media print{
/* — impression : fond blanc, couleurs conservées (décision du 02/09/2026) — */
  .filet{opacity:1!important}
  #a1_taches,#be_1,#be_2,#be_3,#exp_bandes,#exp_gp,#gp_1,#gp_2,#gp_3,#gp_4,#gp_5,#hyp1,#hyp2,#p3_1,#p3_2,#p3_3,#p3_4,#p3_5,#p3_6,#p3_chemin,#pos_1,#pos_2,#pos_3,.aide,.badge,.card,.card figure,.change,.correction,.defi,.legende-badges,.pourquoi,.tablewrap th,.voie{background:#fff!important;background-image:none!important;border-color:#999!important;box-shadow:none!important}
  .card b,.gantt b{color:#047fa0!important}
  .retenir,.retenir b{color:#048827!important}
  .card figcaption,.legende-badges,.legende-badges b,.voie h4{color:#0a1b3d!important}
  .aide summary,.q option{color:#0b1b39!important}
  .badge{color:#0d2347!important}
  .piege,.piege b{color:#111111!important}
  .card span,.page code,.page footer,.q span,.sous{color:#1a6af8!important}
  .correction summary,.jalon{color:#946b00!important}
}""",
}


def opts(values, vide="— choisir —"):
    o = ['<option value="">%s</option>' % vide]
    o += ["<option>%s</option>" % v for v in values]
    return "".join(o)


def tableau_taches(p, colonnes=("id", "libelle", "duree", "ant")):
    """La table d'un projet, telle qu'elle est dans le CSV — jamais recopiée."""
    entetes = {"id": "Tâche", "libelle": "Ce qu'il y a à faire", "duree": "Séances",
               "ant": "Ne peut commencer qu'après", "debut": "Au plus tôt"}
    # La lettre et le libellé partagent une cellule : à 390 px, quatre ou cinq colonnes
    # poussaient la dernière hors de l'écran (capture du 10/12/2026).
    fusion = "id" in colonnes and "libelle" in colonnes
    if fusion:
        colonnes = tuple(c for c in colonnes if c != "libelle")
    th = "".join("<th>%s</th>" % entetes[c] for c in colonnes)
    lignes = []
    for i in sorted(p["libelle"]):
        cel = []
        for c in colonnes:
            if c == "id" and fusion:
                jal = " <span class=\"jalon\">◆ jalon</span>" if p["nature"][i] == "jalon" else ""
                cel.append("<td><b>%s</b>&nbsp;· %s%s</td>" % (i, p["libelle"][i], jal))
            elif c == "id":
                cel.append("<td><b>%s</b></td>" % i)
            elif c == "libelle":
                jal = " <span class=\"jalon\">◆ jalon</span>" if p["nature"][i] == "jalon" else ""
                cel.append("<td>%s%s</td>" % (p["libelle"][i], jal))
            elif c == "duree":
                cel.append("<td style=\"text-align:center\">%d</td>" % p["duree_tache"][i])
            elif c == "ant":
                a = ", ".join(p["anteriorite"][i]) or "—"
                cel.append("<td style=\"text-align:center\">%s</td>" % a)
            elif c == "debut":
                t0, d = p["debut_au_plus_tot"][i], p["duree_tache"][i]
                if d == 0:
                    txt = "fin de la séance&nbsp;%d" % t0
                elif d == 1:
                    txt = "séance&nbsp;%d" % (t0 + 1)
                else:
                    txt = "séances&nbsp;%d à&nbsp;%d" % (t0 + 1, t0 + d)
                cel.append("<td style=\"text-align:center\">%s</td>" % txt)
        lignes.append("<tr>%s</tr>" % "".join(cel))
    return ('<div class="tablewrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (th, "".join(lignes)))


def marges_txt(p):
    m = {i: v for i, v in p["marges"].items() if v > 0}
    if not m:
        return "aucune tâche n'a de marge"
    return ", ".join("%s (+%d)" % (i, v) for i, v in sorted(m.items()))


STYLE_SUP = """
  /* Le rappel spiralaire (règle d'or n°87) : il ouvre la page, on ne le replie
     pas, et il ne ressemble à aucun autre bloc — c'est un seuil, pas une carte. */
  .rappel-spiralaire{border-left:5px solid var(--accent);background:var(--panel2)}
  .rappel-spiralaire .deja{margin:.4em 0}
  .rappel-spiralaire .change{margin:.6em 0;padding:.6em .8em;border-radius:8px;
    background:var(--panel);border:1px dashed var(--border)}
  .rappel-spiralaire .filet{margin:.5em 0 0;font-size:.92em;opacity:.85}
  /* Règle d'or n°304 : ce qui devrait être en place, à cocher, chacun avec son rattrapage. */
  .rappel-spiralaire .verif{list-style:none;margin:.4em 0 .6em;padding:0}
  .rappel-spiralaire .verif li{margin:.55em 0}
  .rappel-spiralaire .verif .ligne{display:flex;align-items:flex-start;gap:.6em}
  .rappel-spiralaire .verif input[type=checkbox]{flex:none;width:18px;height:18px;margin:.2em 0 0;accent-color:var(--accent);cursor:pointer}
  .rappel-spiralaire .verif label{cursor:pointer}
  .rappel-spiralaire .verif .code-verif{display:inline-block;font-size:.82em;opacity:.85;white-space:nowrap;margin-left:.3em}
  .rappel-spiralaire .verif .rattrapage{margin:.2em 0 0 calc(18px + .6em);font-size:.93em}
  .rappel-spiralaire .verif-consigne{margin:.2em 0 .3em;font-size:.95em}
  @media print{.rappel-spiralaire .verif-consigne,.rappel-spiralaire .verif label,.rappel-spiralaire .verif .code-verif,.rappel-spiralaire .verif .rattrapage{color:#041a40!important;opacity:1!important}}
  /* Le bonus et ses corrigés (règle d'or n°86) : chaque défi porte sa réponse,
     repliée. On cherche d'abord, on ouvre ensuite — mais on ouvre. */
  .bonus .defi{margin:1em 0;padding:.8em 1em;border-radius:10px;
    background:var(--panel2);border:1px solid var(--border)}
  .bonus .defi h3{margin:.1em 0 .5em}
  .corrige-bonus{margin-top:.7em;border-top:1px dashed var(--border);padding-top:.5em}
  .corrige-bonus summary{cursor:pointer;font-weight:600;color:var(--accent)}
  .corrige-bonus[open] summary{margin-bottom:.5em}
  .corrige-bonus .pourquoi{margin-top:.6em;padding:.5em .7em;border-radius:8px;
    background:var(--panel);font-size:.95em}
  /* Le planning de la correction : un dessin à lire, pas une décoration. */
  figure.gantt{margin:1em 0;background:#fff;border:1px solid var(--border);
    border-radius:10px;padding:8px}
  figure.gantt img{width:100%;height:auto;display:block}
  figure.gantt figcaption{color:#334155;font-size:.92em;padding:.5em .2em 0}
  figure.gantt figcaption b{color:#0f3d6e}
  .tablewrap{overflow-x:auto;margin:10px 0}
  .jalon{color:var(--warn);font-size:.85em;white-space:nowrap}
  figure{margin:14px 0;background:var(--panel2);border:1px solid var(--border);
    border-radius:10px;padding:10px}
  figure img{width:100%;height:auto;border-radius:6px;border:1px solid var(--input-bd);
    background:#fff}
  figcaption{font-size:.9em;color:var(--sub);margin-top:8px}
  figcaption b{color:var(--hl)}
  .etape{border-left:3px solid var(--hl);padding-left:11px;margin:14px 0}
  .voies{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;margin:10px 0}
  .voie{background:var(--panel2);border:1px solid var(--border);border-radius:10px;padding:10px 12px}
  .voie h4{margin-top:0}
"""

# ══════════════════════════════════════════════════════════════════════════
# 1. Tête
# ══════════════════════════════════════════════════════════════════════════
TETE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Atelier de technologie cycle 4 — le diagramme de planification des tâches : tâches, durées et contraintes entre tâches. Trois parcours, 5e suivre, 4e organiser, 3e élaborer, et un pas à pas dans GanttProject en français. Code C7.1, programme 2024.">
<title>Thème 3 · 5e-4e-3e — Le diagramme de planification des tâches (C7.1)</title>
<style>
%(css)s
%(sup)s
</style>
</head>
<body>
<style id="navharm-css">
#navharm{position:sticky;top:0;z-index:1200;display:flex;gap:8px;align-items:center;padding:7px 12px;
 background:rgba(5,15,36,.93);border-bottom:1px solid #274a8a}
#navharm a{display:inline-flex;align-items:center;gap:5px;min-height:32px;padding:5px 14px;
 border:1.5px solid #274a8a;border-radius:999px;background:#0d2347;color:#9bbefc;font-size:.92em;
 text-decoration:none;line-height:1.2}
#navharm a:hover{border-color:#61dafb;color:#61dafb}
/* téléphone : la navigation du site tient sur une ligne qui défile de côté, comme en mode mission (26/11/2026) */
@media (max-width:600px){#navharm{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:thin}#navharm>*{flex:0 0 auto;white-space:nowrap}}
</style>
<nav id="navharm" aria-label="Navigation du site"><a href="../../../index.html">&#8962; Accueil</a><a href="%(retour)s">&#8592; Revenir à la séquence de %(niv)s</a><a href="qcm_C7.1_planification_taches.html">&#129504; Le QCM</a></nav>
<!-- Zone principale ouverte dès le titre (26/11/2026) : le titre, le bandeau des tâches et la clôture étaient du
     texte hors repère (axe-core `region`, 34 nœuds par page). L'ancien <main class="page"> devient un <div> ; la zone
     se ferme après le pied, resté dans le dernier bloc .page (sa largeur ne change pas). -->
<main>
<div class="page">
<h1>&#128197; Le diagramme de planification des tâches</h1>
<p class="sous">Ce qui doit attendre, ce qui peut avancer en même temps — et la seule chaîne de tâches
qui décide de la date de fin.</p>
<div class="badges">
  <span class="badge niveau" title="Cet atelier sert aux trois niveaux du cycle 4, avec un parcours différent pour chacun.">5e &middot; 4e &middot; 3e</span>
  <span class="badge code" title="Suivre (5e), organiser (4e) ou élaborer (3e) un processus de conception et de réalisation dans une durée, avec des tâches identifiées.">%(niv)s_C7.1</span>
  <span class="badge theme" title="Thème 3 — Création, conception et réalisation d'innovations. Fil de l'année : New York.">Thème 3 &middot; New York</span>
  <span class="badge theme" title="Domaines du socle commun travaillés : D2 Les méthodes et outils pour apprendre · D3 La formation de la personne et du citoyen · D4 Les systèmes naturels et les systèmes techniques.">D2 &middot; D3 &middot; D4</span>
  <span class="badge theme" title="Durée prévue : une séance de 55 minutes, à placer au lancement du projet.">1 séance de 55 min</span>
  <span class="badge theme" title="Une manipulation réelle en papier est au parcours obligatoire, pas en bonus.">&#9986; Bandes de papier obligatoires</span>
</div>
<div class="toolbar">
  <button class="btn" id="btnPrint" title="Imprimer la page, ou l'enregistrer en PDF. Tes réponses écrites sont imprimées avec.">&#128424; Imprimer</button>
  <button class="btn ghost" id="btnReset" title="Effacer définitivement tes réponses enregistrées dans ce navigateur. Une confirmation te sera demandée.">🗑 Tout effacer</button>
  <button class="btn ghost" id="btnEssentiel" aria-pressed="false" aria-describedby="aide-essentiel" title="Masquer les corrections et les compléments, pour ne garder que les consignes et les exercices.">&#127919; Mode essentiel&nbsp;: OFF</button>
</div>
<p class="saved-note">Tes réponses sont enregistrées <b>dans ce navigateur uniquement</b>&nbsp;:
elles ne partent nulle part, et tu les retrouveras sur <b>ce même ordinateur</b>.</p>
<p class="saved-note" data-note="poste-partage">🖥️ <b>Ordinateur partagé</b> (salle de techno, CDI — le centre de documentation et d'information)&nbsp;: un autre élève qui ouvre cette page sur la même session verra tes réponses.<br>Quand tu as fini&nbsp;: imprime en PDF si tu veux garder une trace, puis clique sur «&nbsp;🗑 Tout effacer&nbsp;».</p>
<p class="saved-note" id="aide-essentiel">&#127919; <b>Le mode essentiel</b> masque les corrections et les compléments&nbsp;: il ne reste que les consignes et les exercices. Rien n'est
perdu — un second clic ramène tout.</p>
"""   # gabarit : formaté par page()

# ══════════════════════════════════════════════════════════════════════════
# 2. Haut de page — situation, hypothèse, référentiel, barre, onglets
# ══════════════════════════════════════════════════════════════════════════
HAUT = """
<section class="card">
  <h2>&#127968; La situation&nbsp;: trois projets, et une même question</h2>
  <p><b>Trois projets, une même question.</b> Dans les trois niveaux, un projet est lancé. En 5e, un <b>indicateur de rangement</b> pour le
  hall du collège. En 4e, le <b>jardin connecté</b> qui s'arrose seul — celui du quartier de
  Brooklyn, à New York, dont s'inspire le thème. En 3e, un <b>capteur de confort</b> qui signale
  une salle devenue invivable.</p>
  <p><b>Ce qui arrive à chaque fois.</b> Chaque fois, la même chose arrive. Le groupe se répartit le travail, tout le monde s'active,
  et trois séances plus tard on découvre qu'on attend&nbsp;: le support n'est pas prêt, alors on ne
  peut rien assembler ; le programme est écrit depuis longtemps, mais il n'y a rien à téléverser.
  Des gens ont travaillé, et le projet n'a pas avancé d'un jour.</p>
  <p>Ce n'est pas un défaut d'organisation des élèves. C'est que <b>certaines tâches doivent
  attendre les autres, et d'autres non</b> — et que tant que ce n'est pas écrit quelque part,
  personne ne peut le savoir.</p>
  <h3>&#10067; La question de l'atelier</h3>
  <p><b>Comment savoir, avant de commencer, ce qui doit attendre, ce qui peut avancer en même
  temps, et quel jour le projet sera fini&nbsp;?</b></p>
</section>

<section class="card">
  <h2>&#128173; Ton hypothèse de départ</h2>
  <p>Réponds avant de lire la suite. Personne ne te note, et tu reliras ta réponse à la fin.</p>
  <p>Un projet dure 9 séances. Imagine une équipe de projet qui décide de travailler deux fois plus vite sur une
  tâche&nbsp;: elle passe de 2 séances à 1.<br>
  <b>Le projet finira-t-il plus tôt&nbsp;?</b><br>
  Réponds par
  oui, non, ou « ça dépend » — et dis <b>de quoi</b> ça dépend.</p>
  <textarea id="hyp1" style="min-height:90px" aria-label="Ton hypothèse : accélérer une tâche fait-il finir le projet plus tôt, et de quoi cela dépend"></textarea>
</section>

<!-- règle d'or n°298 (28/10/2026) : le référentiel est parti dans la synthèse professeur ; ce paragraphe reste à
     l'élève, parce que l'étape « Le logiciel » ouvre un onglet « Diagramme de Gantt » et que lui seul fait le lien. -->
<section class="card approfondissement" id="deux-noms">
  <h2>&#128292; Deux noms pour le même dessin</h2>
  <p class="piege">Le programme dit « <b>diagramme de planification des tâches</b> ». Dans les
  entreprises, le même dessin s'appelle un <b>diagramme de Gantt</b>, du nom de l'ingénieur
  américain Henry Gantt. Les deux noms désignent la même chose&nbsp;: on apprend le <b>concept</b>
  sous le nom du programme, et on retient le <b>nom du métier</b> parce qu'il est écrit sur tous
  les logiciels.</p>
</section>

<div class="progress-wrap">
  <div class="progress" id="progBar" role="progressbar" aria-valuemin="0" aria-valuemax="3" aria-valuenow="0" aria-label="Progression"><div id="progFill"></div></div>
  <p id="progTxt">0 / 3 étapes validées</p>
</div>

<div class="seance-tabs" role="tablist" id="seances" aria-label="Étapes de l'atelier">
  <button class="seance-tab active" role="tab" aria-selected="true" data-panel="pm" id="tab-pm">Étape 1<br>Les mots<span class="done" id="done-pm"></span></button>
  <button class="seance-tab" role="tab" aria-selected="false" data-panel="p5" id="tab-p5">5e<br>Suivre<span class="done" id="done-p5"></span></button>
  <button class="seance-tab" role="tab" aria-selected="false" data-panel="p4" id="tab-p4">4e<br>Organiser<span class="done" id="done-p4"></span></button>
  <button class="seance-tab" role="tab" aria-selected="false" data-panel="p3" id="tab-p3">3e<br>Élaborer<span class="done" id="done-p3"></span></button>
  <button class="seance-tab" role="tab" aria-selected="false" data-panel="gp" id="tab-gp">Le logiciel<br>Pas à pas<span class="done" id="done-gp"></span></button>
</div>
<div id="tachesBandeau" aria-live="polite" aria-label="Ce qu'il y a à faire dans l'étape en cours"></div>
<div class="page" id="contenu">
"""

# ══════════════════════════════════════════════════════════════════════════
# 3. Étape 1 — les mots (commune aux trois niveaux)
# ══════════════════════════════════════════════════════════════════════════
PM = """
<div class="seance-panel active" id="pm" role="tabpanel" aria-labelledby="tab-pm">

<section class="card">
  <h2>&#127915; Billet d'entrée — trois questions (5 min, <b>sans note</b>)</h2>
  <p>Réponds avec ce que tu sais déjà. Le but est de savoir d'où l'on part, pas de te juger.</p>
  <div class="q"><label for="be_1">1. Qu'est-ce qui fait qu'une chose à faire est une <b>tâche</b>&nbsp;?</label>
    <select id="be_1">%(be1)s</select></div>
  <div class="q"><label for="be_2">2. « Le prototype fonctionne »&nbsp;: tâche, ou autre chose&nbsp;?</label>
    <select id="be_2">%(be2)s</select></div>
  <div class="q"><label for="be_3">3. Deux tâches entre lesquelles il n'y a <b>aucune contrainte</b>&nbsp;:</label>
    <select id="be_3">%(be3)s</select></div>
  <button class="btn small" data-check="0">Vérifier mon billet</button>
  <p class="feedback" id="fb0" role="status"></p>
  <details class="aide"><summary>&#127890; Je révise en 3 minutes</summary>
    <p><b>Une tâche est une chose dont on peut dire, à un instant donné, si elle est terminée ou
    non.</b> « Travailler sur le capteur » n'est pas une tâche&nbsp;: on ne saura jamais quand
    c'est fini. « Câbler le capteur sur la carte » en est une.</p>
    <p><b>Un jalon ne dure pas.</b> C'est un point de contrôle&nbsp;: « le prototype fonctionne »,
    « le cahier des charges est validé ». On l'écrit avec une durée de zéro. Il ne fait pas
    avancer le projet&nbsp;; il dit qu'on est arrivé quelque part.</p>
    <p><b>Une contrainte d'antériorité dit « B ne peut pas commencer avant que A soit
    finie ».</b> C'est la seule contrainte que demande le programme, et c'est la plus utile&nbsp;:
    elle sépare ce qui doit attendre de ce qui pourrait avancer en même temps.</p>
    <p><b>Deux tâches sans contrainte entre elles peuvent avancer en même temps.</b> C'est là, et
    seulement là, qu'un groupe gagne du temps en se répartissant le travail.</p>
  </details>
  <details class="correction"><summary>&#128269; La correction, et pourquoi elle est comme ça</summary>
    <p><b>1. Une tâche&nbsp;: on peut dire, à un instant donné, si elle est terminée ou non.</b><br>
    « Câbler le capteur sur la carte »&nbsp;: on peut constater que c'est fait.<br>
    Être importante, être écrite dans le cahier des charges ou être faite par une seule personne
    ne suffit pas&nbsp;: « travailler sur le capteur » peut être tout cela, et ne jamais finir.</p>
    <p><b>2. « Le prototype fonctionne »&nbsp;: un jalon, un point de contrôle qui ne dure pas.</b><br>
    Personne ne « fait » cette ligne&nbsp;: on constate qu'on y est arrivé. Sa durée est zéro.<br>
    Ce n'est ni une contrainte d'antériorité (elle relie deux tâches), ni une durée (un nombre de séances).</p>
    <p><b>3. Deux tâches sans contrainte peuvent avancer en même temps&nbsp;: c'est là qu'on gagne du temps.</b><br>
    Rien n'oblige à attendre la fin de l'une pour commencer l'autre&nbsp;: deux élèves s'y mettent en parallèle.<br>
    Elles ne sont pas forcément sur le chemin le plus long, et on ne les fusionne pas&nbsp;: ce sont deux travaux différents.</p>
    <p>Une réponse fausse&nbsp;? Aucune note n'est prise&nbsp;: ces trois mots reviennent dans toute la suite.</p>
  </details>
</section>

<!--ACT1-->
</div>
""" % {
    "be1": opts(["c'est quelque chose d'important pour le projet",
                 "on peut dire, à un instant donné, si elle est terminée ou non",
                 "elle est écrite dans le cahier des charges",
                 "elle est faite par une seule personne"]),
    "be2": opts(["une tâche, puisque quelqu'un doit la faire",
                 "un jalon : un point de contrôle, qui ne dure pas",
                 "une contrainte d'antériorité",
                 "une durée"]),
    "be3": opts(["doivent quand même être faites l'une après l'autre",
                 "peuvent avancer en même temps : c'est là qu'on gagne du temps",
                 "sont forcément sur le chemin le plus long",
                 "doivent être fusionnées en une seule tâche"]),
}


def seances(n):
    """« 1 séance », « 3 séances » : jamais « séance(s) » sous les yeux de l'élève (audit du 10/12/2026)."""
    return "%d séance%s" % (n, "" if n == 1 else "s")


# ══════════════════════════════════════════════════════════════════════════
# 3 bis. Activité 1 — les bandes de papier, AU VERBE DU NIVEAU (audit du 10/12/2026)
# ══════════════════════════════════════════════════════════════════════════
# L'activité était la même aux trois niveaux : l'élève de 5e découpait son propre
# projet et estimait les durées, c'est-à-dire le geste de 3e. Désormais :
#   5e SUIVRE    — met à plat le planning fourni (A–G) et y LIT trois dates ;
#   4e ORGANISER — reçoit tâches et durées, trouve lui-même ce que chacune attend ;
#   3e ÉLABORER  — ne reçoit que le besoin, écrit sa liste AVANT de voir celle d'une équipe.
EXPB = opts(["— pas encore fait —",
             "j'ai découpé mes bandes et je les ai collées sur la ligne de temps"],
            vide="— où en es-tu ? —")
NUM9 = [str(n) for n in range(1, 10)]

A1_TETE = """
<section class="card">
  <h2>&#9986; Activité 1 — %(titre)s <span style="color:var(--sub);font-size:.8em">(~25 min)</span></h2>
  <p class="retenir">On ne commence pas par un logiciel. Un diagramme de planification, c'est
  d'abord <b>des longueurs qu'on peut comparer à l'œil</b>. Une bande deux fois plus longue, c'est
  une tâche deux fois plus longue&nbsp;: rien à expliquer, ça se voit.</p>
  <h3>Le matériel</h3>
  <p>Une feuille A4, une règle, des ciseaux, et du ruban adhésif ou de la colle. Rien d'autre.
  Aucun branchement, aucune alimentation&nbsp;: cette activité ne présente aucun risque
  électrique.</p>
  %(projet)s
  <h3>Ce que tu fais, dans l'ordre</h3>
  <ol>%(etapes)s</ol>
  <div class="q"><label for="exp_bandes">Quand tes bandes sont collées, coche&nbsp;:</label>
    <select id="exp_bandes" data-exp="bandes">%(expb)s</select></div>
  <p class="saved-note">Ce choix ne se devine pas depuis la page&nbsp;: c'est toi qui sais si tu
  as découpé. Le vérificateur, lui, refusera de valider tant que ce n'est pas fait.</p>
"""

A1_PIED = """
  <p class="retenir"><b>À retenir.</b> Une tâche&nbsp;: on peut dire si elle est finie. Une
  durée&nbsp;: un nombre de séances. Une contrainte d'antériorité&nbsp;: B attend A.
  Un jalon&nbsp;: un point de contrôle sans durée. Deux tâches sans lien&nbsp;: elles avancent
  ensemble.</p>
  <p class="saved-note"><b>Critère de réussite&nbsp;:</b> %(critere)s</p>
</section>
"""

# Une forme d'exemple prise HORS des trois projets : un exemple tiré du jardin ou du
# capteur donnerait une ligne de la réponse.
A1_ECRIT = """
  <h3>Ce que tu écris ensuite</h3>
  <p>%(consigne)s</p>
  <p class="saved-note">Un exemple de forme, pris hors du projet, pour que ce soit lisible&nbsp;:<br>
  <code>Peindre le support — 1 séance — après : poncer le support</code></p>
  <textarea id="a1_taches" style="min-height:130px" aria-label="%(aria)s"></textarea>
  <p class="note-relue" style="font-size:.9em;color:var(--sub)">✍ Ta réponse écrite sera relue par ton professeur&nbsp;: «&nbsp;Vérifier&nbsp;» regarde si l'essentiel y est, pas si tout est juste.</p>
  <button class="btn small" data-check="1">Vérifier mes tâches</button>
  <p class="feedback" id="fb1" role="status"></p>
"""


def _etapes(liste):
    return "".join("\n    <li>%s</li>" % e for e in liste) + "\n  "


def act1(niv):
    if niv == "5e":
        p = P5
        jal = sorted(p["libelle"])[-1]
        dd = p["debut_au_plus_tot"]["D"] + 1
        fe = p["debut_au_plus_tot"]["E"] + p["duree_tache"]["E"]
        attend_e = p["anteriorite"]["E"]
        tard_e = max(attend_e, key=lambda i: p["fin_au_plus_tot"][i])
        somme = sum(p["duree_tache"].values())
        assert p["libelle"]["D"].startswith("Choisir le matériau") and p["libelle"]["E"].startswith("Fabriquer"), \
            "les questions de l'activité 1 (5e) nomment D et E : le CSV a changé"
        tete = A1_TETE % {
            "titre": "Le planning à plat, en bandes de papier",
            "projet": ("<h3>Le planning que tu mets à plat</h3>\n  <p>C'est celui de l'indicateur de "
                       "rangement du hall. Il est <b>déjà fait</b>&nbsp;: tu ne l'inventes pas, tu le "
                       "<b>mets à plat</b> pour voir le projet d'un coup d'œil. C'est le premier geste "
                       "de celui qui suit un projet.</p>\n  " + tableau_taches(p)),
            "etapes": _etapes([
                "Découpe <b>une bande de papier par tâche</b>&nbsp;: <b>2 cm par séance</b>. Une "
                "tâche de 2 séances fait 4 cm. Écris sa lettre dessus.",
                "Trace sur une feuille une ligne de temps graduée en séances, une graduation tous "
                "les 2 cm.",
                "Colle les bandes, une par ligne, <b>en commençant chacune le plus tôt possible</b>"
                "&nbsp;: juste après la fin de la <b>dernière</b> tâche qu'elle doit attendre "
                "(colonne « Ne peut commencer qu'après »).",
                "Ajoute un <b>losange</b> à la fin, sans longueur&nbsp;: c'est le jalon <b>%s</b>." % jal]),
            "expb": EXPB}
        lecture = """
  <h3>Ce que tu lis sur ta frise</h3>
  <p>Ta frise est collée&nbsp;: elle répond seule à ces trois questions. Lis-la, ne calcule pas.</p>
  <div class="q"><label for="a1_5_1">En quelle séance la tâche <b>D</b> (choisir le matériau)
  commence-t-elle&nbsp;?</label><select id="a1_5_1">%(n)s</select></div>
  <div class="q"><label for="a1_5_2">En quelle séance la tâche <b>E</b> (fabriquer le support)
  se termine-t-elle&nbsp;?</label><select id="a1_5_2">%(n)s</select></div>
  <div class="q"><label for="a1_5_3">À la fin de quelle séance le jalon <b>%(jal)s</b>
  tombe-t-il&nbsp;?</label><select id="a1_5_3">%(n)s</select></div>
  <button class="btn small" data-check="1">Vérifier ma frise</button>
  <p class="feedback" id="fb1" role="status"></p>
  <details class="correction"><summary>&#128269; La correction, et pourquoi elle est comme ça</summary>
    <p><b>D commence en séance %(dd)d.</b> Elle n'attend que B, qui se termine avec la séance
    %(fb)d. Sa bande se colle juste après.</p>
    <p><b>E se termine en séance %(fe)d.</b> E attend <b>%(att_e)s</b>&nbsp;: sa bande commence
    après la plus tardive des deux, <b>%(tard_e)s</b>, qui finit en séance %(f_tard)d. Elle dure
    %(d_e)s&nbsp;: elle occupe donc les séances %(de)d et %(fe)d.</p>
    <p><b>Le jalon %(jal)s tombe à la fin de la séance %(tot)d.</b> C'est la durée du projet.</p>
    <p class="piege"><b>Piège classique.</b> Coller les bandes les unes au bout des autres, dans
    l'ordre de la liste. D se retrouve alors après C, et le projet semble durer %(somme)s au lieu
    de %(tot)d. Une bande ne suit pas celle du dessus&nbsp;: elle suit <b>ce qu'elle attend</b>.</p>
  </details>
""" % {"n": opts(NUM9), "jal": jal, "dd": dd, "fb": p["fin_au_plus_tot"]["B"], "fe": fe,
       "att_e": " et ".join(attend_e), "tard_e": tard_e, "f_tard": p["fin_au_plus_tot"][tard_e],
       "d_e": seances(p["duree_tache"]["E"]), "de": p["debut_au_plus_tot"]["E"] + 1,
       "tot": p["duree_totale"], "somme": seances(somme)}
        assert somme != p["duree_totale"], "le piège du 5e suppose somme ≠ durée"
        return tete + lecture + A1_PIED % {"critere": "ta frise est collée, et les trois dates "
                                           "que tu y lis sont celles du planning."}

    if niv == "4e":
        p = P4
        jal = sorted(p["libelle"])[-1]
        tete = A1_TETE % {
            "titre": "Les tâches du jardin, en bandes de papier",
            "projet": ("<h3>Les tâches que tu organises</h3>\n  <p>Ce sont celles du jardin connecté de "
                       "Brooklyn. On te donne les tâches et leurs durées&nbsp;; <b>ce que chacune doit "
                       "attendre, c'est toi qui le trouves</b>.</p>\n  "
                       + tableau_taches(p, ("id", "libelle", "duree"))),
            "etapes": _etapes([
                "Découpe <b>une bande de papier par tâche</b>&nbsp;: <b>2 cm par séance</b>. Une "
                "tâche de 3 séances fait 6 cm. Écris sa lettre dessus.",
                "Pour chaque bande, demande-toi&nbsp;: <b>qu'est-ce qui doit être fini pour qu'on "
                "puisse la faire&nbsp;?</b> Pas ce qui vient avant dans la liste&nbsp;: ce qui doit "
                "exister.",
                "Trace sur une feuille une ligne de temps graduée en séances, une graduation tous "
                "les 2 cm.",
                "Colle les bandes, une par ligne, <b>en commençant chacune le plus tôt possible</b>"
                "&nbsp;: juste après la fin de la dernière tâche qu'elle doit attendre. Deux bandes "
                "qui n'attendent pas la même chose peuvent se retrouver l'une au-dessus de l'autre.",
                "Ajoute un <b>losange</b> à la fin, sans longueur&nbsp;: c'est le jalon <b>%s</b>." % jal]),
            "expb": EXPB}
        ecrit = A1_ECRIT % {
            "consigne": "Recopie ci-dessous <b>trois tâches</b> du jardin, une par ligne, avec leur "
                        "durée et <b>ce qu'elles doivent attendre</b>. Puis, en <b>quatrième ligne</b>, "
                        "écris le <b>jalon</b>.",
            "aria": "Trois tâches du jardin avec leur durée et ce qu'elles doivent attendre, puis le jalon"}
        corr = """
  <details class="correction"><summary>&#128269; La correction, et pourquoi elle est comme ça</summary>
    <p><b>Ce qui était attendu.</b> Trois lignes du tableau, chacune avec sa durée et <b>ce
    qu'elle attend</b>. Et une quatrième ligne pour le jalon <b>%(jal)s</b>&nbsp;: pas de durée,
    un état atteint.</p>
    <p><b>Ce qu'une tâche attend se trouve en se demandant ce qui doit exister avant.</b> On
    n'assemble pas un support qui n'est pas fabriqué. On ne câble pas un capteur qu'on n'a pas
    choisi. Les contraintes justes sont dans la correction de l'onglet 4e&nbsp;: tu les y
    retrouveras, une par une.</p>
    <p class="piege"><b>Piège classique.</b> Écrire pour chaque tâche « après&nbsp;: celle du
    dessus ». La liste est rangée par lettres, pas par contraintes&nbsp;: deux tâches voisines
    dans la liste peuvent très bien avancer en même temps.</p>
    <p class="piege"><b>Deuxième piège.</b> Écrire « après&nbsp;: tout le reste » pour être
    tranquille. Une tâche qui attend tout n'apprend rien&nbsp;: c'est en cherchant <b>ce qu'elle
    attend vraiment</b> qu'on découvre ce qui pourrait avancer en parallèle.</p>
  </details>
""" % {"jal": jal}
        return tete + ecrit + corr + A1_PIED % {"critere": "tes bandes sont collées, et chacune de "
                                                "tes trois contraintes dit ce qui doit exister avant."}

    # 3e — élaborer : seul le besoin est donné
    tete = A1_TETE % {
        "titre": "Ton planning, en bandes de papier",
        "projet": ("<h3>Le besoin, et rien d'autre</h3>\n  <p class=\"retenir\">Dans la salle 214, "
                   "à New York, on étouffe certains après-midi. Il faut <b>un capteur de confort</b>, "
                   "dans un boîtier imprimé en 3D, qui mesure la salle et <b>signale quand elle devient "
                   "inconfortable</b>.</p>\n  <p>Personne ne t'a écrit la liste des tâches&nbsp;: "
                   "<b>c'est toi qui l'écris</b>. Tu as déjà élaboré ce planning à l'activité 6b de ta "
                   "séquence&nbsp;? Reprends-le, et passe aux bandes. Une équipe a fait le même "
                   "travail&nbsp;; tu compareras avec elle dans l'onglet 3e, <b>après</b>.</p>"),
        "etapes": _etapes([
            "Écris la liste de tout ce qu'il y a à faire, du besoin jusqu'au capteur qui "
            "fonctionne dans la salle.",
            "Garde uniquement ce dont tu peux dire <b>« c'est fini »</b>. Le reste, tu le "
            "reformules ou tu le jettes.",
            "Donne à chaque tâche une <b>durée en séances</b>. Tu ne la connais pas&nbsp;: tu "
            "l'<b>estimes</b>. C'est normal, et c'est le métier.",
            "Pour chaque tâche, écris ce qu'elle doit attendre&nbsp;: ce qui doit être fini pour "
            "qu'on puisse la faire.",
            "Découpe <b>une bande de papier par tâche</b>&nbsp;: <b>2 cm par séance</b>. Une tâche "
            "de 3 séances fait 6 cm.",
            "Trace sur une feuille une ligne de temps graduée en séances, une graduation tous les 2 cm.",
            "Colle les bandes, une par ligne, <b>en commençant chacune le plus tôt possible</b>"
            "&nbsp;: juste après la fin de la dernière tâche qu'elle doit attendre.",
            "Ajoute un <b>losange</b> à la fin, sans longueur&nbsp;: c'est ton jalon."]),
        "expb": EXPB}
    ecrit = A1_ECRIT % {
        "consigne": "Recopie ci-dessous <b>trois tâches</b> de ta liste, une par ligne, avec leur "
                    "durée estimée et ce qu'elles doivent attendre. Puis, en <b>quatrième ligne</b>, "
                    "écris ton <b>jalon</b>. Garde ta feuille&nbsp;: tu en as besoin dans l'onglet 3e.",
        "aria": "Trois tâches de ta liste avec leur durée et ce qu'elles doivent attendre, puis ton jalon"}
    corr = """
  <details class="correction"><summary>&#128269; La correction, et pourquoi elle est comme ça</summary>
    <p><b>Ce qui était attendu.</b> Trois lignes qui sont vraiment des tâches — un verbe d'action,
    et un état de fin qu'on pourrait constater — chacune avec un nombre de séances. Et une
    quatrième ligne qui est un <b>jalon</b>&nbsp;: pas de durée, un état atteint.</p>
    <p><b>L'erreur la plus fréquente&nbsp;: la fausse tâche.</b> « Travailler sur le boîtier »,
    « avancer le programme », « faire des recherches ». Aucune ne peut être déclarée terminée. Ce
    sont des intentions, pas des tâches. Le test&nbsp;: <i>si je reviens dans une semaine, est-ce
    que je peux dire oui ou non&nbsp;?</i></p>
    <p><b>La deuxième erreur&nbsp;: la durée qu'on refuse d'écrire</b> parce qu'« on ne peut pas
    savoir ». Justement&nbsp;: on ne peut pas savoir, donc on estime, on écrit le chiffre, et à la
    fin du projet on compare avec ce qui s'est passé. Une estimation qu'on n'a jamais confrontée
    au réel ne s'améliore jamais.</p>
    <p class="piege"><b>Piège classique.</b> Écrire « après : tout le reste » pour être tranquille.
    Une tâche qui attend tout n'apprend rien&nbsp;: c'est en cherchant <b>ce qu'elle attend
    vraiment</b> qu'on découvre ce qui aurait pu avancer en parallèle.</p>
  </details>
"""
    return tete + ecrit + corr + A1_PIED % {"critere": "tes bandes sont collées, et tes trois "
                                            "tâches pourraient être déclarées terminées par quelqu'un "
                                            "qui passerait dans la salle."}

# ══════════════════════════════════════════════════════════════════════════
# 4. Parcours 5e — SUIVRE un planning déjà fait
# ══════════════════════════════════════════════════════════════════════════
P5_HTML = """
<div class="seance-panel" id="p5" role="tabpanel" aria-labelledby="tab-p5">
<section class="card">
  <h2>&#127974; 5e &middot; Suivre — l'indicateur de rangement du hall</h2>
  <p>Le planning est <b>déjà fait</b>. Ton travail de 5e n'est pas de le construire&nbsp;: c'est de
  le <b>suivre</b> — savoir où en est le projet, repérer un retard, et dire ce que ce retard
  décale.</p>
  %(table)s
  <p>En le lisant, le professeur a calculé que le projet dure <b>%(duree)d séances</b> et que la
  seule tâche qui peut prendre du retard sans rien décaler est&nbsp;: <b>%(marges)s</b>. Toutes les
  autres sont sur la <b>chaîne qui décide de la fin</b>&nbsp;:
  <b>%(chemin)s</b>.</p>

  <h3>Trois situations, comme elles arrivent vraiment</h3>
  <div class="q"><label for="p5_1">1. La séance %(s_c)d est finie&nbsp;: la tâche <b>C</b> (dessiner le
  support) n'est pas terminée, il faudra une séance de plus. Que devient la mise en service&nbsp;?</label>
    <select id="p5_1">%(q1)s</select></div>
  <div class="q"><label for="p5_2">2. Même chose avec la tâche <b>D</b> (choisir le matériau)&nbsp;:
  une séance de retard. Que devient la mise en service&nbsp;?</label>
    <select id="p5_2">%(q2)s</select></div>
  <div class="q"><label for="p5_3">3. L’équipe du projet est en avance sur <b>D</b> et la finit en une
  demi-séance. Le projet finit-il plus tôt&nbsp;?</label>
    <select id="p5_3">%(q3)s</select></div>
  <div class="q"><label for="p5_4">4. Pourquoi <b>E</b> ne peut-elle pas commencer avant la
  séance %(s_e)d&nbsp;?</label>
    <select id="p5_4">%(q4)s</select></div>

  <h3>Ce que tu écris</h3>
  <p>Le professeur principal te demande un <b>point d'avancement en trois lignes</b>&nbsp;: où en
  est le projet, ce qui est en retard, et ce que ce retard décale. Écris-le comme tu le lui
  dirais.</p>
  <textarea id="p5_bilan" style="min-height:110px" aria-label="Point d'avancement en trois lignes : où en est le projet, ce qui est en retard, ce que ce retard décale"></textarea>
  <button class="btn small" data-check="2">Vérifier mon suivi</button>
  <p class="feedback" id="fb2" role="status"></p>

  <details class="correction"><summary>&#128269; La correction, et pourquoi elle est comme ça</summary>
    <p><b>1.</b> <b>C</b> est sur la chaîne qui décide de la fin. Une séance de retard sur C, c'est
    une séance de retard sur <b>tout le projet</b>. Rien ne peut la rattraper, parce que tout ce
    qui suit l'attend.</p>
    <p><b>2.</b> <b>D</b> a <b>%(marge_d)d séance de marge</b>&nbsp;: elle pourrait finir une séance
    plus tard sans que rien bouge, parce que E attend aussi C, qui arrive plus tard. La mise en
    service ne bouge pas.</p>
    <p><b>3.</b> Non. Gagner du temps sur une tâche qui a de la marge ne fait <b>rien</b> gagner au
    projet&nbsp;: E attendra toujours C. C'est le résultat le plus surprenant de la planification,
    et c'est celui qui change la façon de travailler en groupe.</p>
    <p><b>4.</b> E doit attendre <b>C et D</b> — les deux. Une tâche qui attend plusieurs autres
    commence après la <b>plus tardive</b>, pas après la première.</p>
    <p class="piege"><b>Piège classique.</b> Croire que « chacun se dépêche sur sa partie » fait
    finir le projet plus tôt. Se dépêcher sur une tâche à marge ne sert à rien&nbsp;; se dépêcher
    sur une tâche de la chaîne sert à tout. Un planning sert d'abord à savoir <b>où</b> il faut se
    dépêcher.</p>
  <!--GANTT-->
  </details>
  <p class="retenir"><b>À retenir.</b> Suivre un planning, c'est savoir dire, à chaque séance&nbsp;:
  qu'est-ce qui est fini, qu'est-ce qui est en retard, et <b>qu'est-ce que ce retard décale</b>.
  Un retard sur une tâche à marge ne décale rien. Un retard sur la chaîne décale tout.</p>
  <p class="saved-note"><b>Critère de réussite&nbsp;:</b> ton point d'avancement dit ce qui est en
  retard <b>et</b> ce que ce retard décale — pas seulement « on a du retard ».</p>
</section>
<p class="page-suivante"><button class="btn vers-seance" data-vers="gp" type="button">Le logiciel — Pas à pas ›</button></p>
</div>
""" % {
    "table": tableau_taches(P5, ("id", "libelle", "duree", "ant", "debut")),
    "duree": P5["duree_totale"],
    "marges": marges_txt(P5),
    "chemin": " &rarr; ".join(P5["chemin"]),
    "marge_d": P5["marges"]["D"],
    "s_c": P5["debut_au_plus_tot"]["C"] + P5["duree_tache"]["C"],
    "s_e": P5["debut_au_plus_tot"]["E"] + 1,
    "q1": opts(["elle recule d'une séance : C est sur la chaîne qui décide de la fin",
                "elle ne bouge pas : une séance, ce n'est rien",
                "elle recule de deux séances",
                "elle avance d'une séance"]),
    "q2": opts(["elle recule d'une séance, comme pour C",
                "elle ne bouge pas : D a de la marge, E attend de toute façon C",
                "le projet est annulé",
                "elle recule de deux séances"]),
    "q3": opts(["oui, une demi-séance de gagnée sur le projet",
                "non : gagner du temps sur une tâche qui a de la marge ne fait rien gagner",
                "oui, mais seulement si tout le monde va plus vite",
                "on ne peut pas le savoir sans le logiciel"]),
    "q4": opts(["parce qu'elle attend C ET D, donc la plus tardive des deux",
                "parce que c'est la cinquième de la liste",
                "parce qu'elle dure deux séances",
                "parce que le professeur l'a décidé"]),
}

# ══════════════════════════════════════════════════════════════════════════
# 5. Parcours 4e — ORGANISER : les tâches et les durées sont données
# ══════════════════════════════════════════════════════════════════════════
NUM = [str(n) for n in range(1, 13)]


def ant_txt(liste):
    """« A », « C et E », « C, D et E » : la forme d'une antériorité, dans le menu comme dans le corrigé."""
    if not liste:
        return "rien"
    return liste[0] if len(liste) == 1 else ", ".join(liste[:-1]) + " et " + liste[-1]


# 4e — la colonne des antériorités est À REMPLIR (audit du 10/12/2026 : elle était déjà
# remplie, alors que la page dit qu'organiser, c'est l'établir). Les propositions de
# chaque menu sont écrites ici, dans l'ordre d'affichage, la bonne à une place qui
# varie ; la bonne est RELUE dans le corrigé calculé, jamais tapée (n°71). Les
# intrus : la tâche du dessus (l'ordre de la liste pris pour un ordre), une
# contrainte oubliée, une contrainte en trop.
PROPOSITIONS4 = {
    "B": ["C", "rien", "A", "D"],
    "C": ["A", "B", "D", "E"],
    "D": ["C", "A et B", "B", "A"],
    "E": ["B", "D", "C et D", "C"],
    "F": ["E", "D et E", "C et E", "C, D et E"],
    "G": ["F", "D et F", "E et F", "C et F"],
    "H": ["F et G", "D et G", "F", "G"],
    "I": ["G et H", "H", "G", "F"],
}
# La raison physique de chaque contrainte, pour la correction. La clé « attend » est
# comparée au corrigé calculé : si le CSV change, la génération s'arrête.
RAISONS4 = {
    "B": (["A"], "on choisit quoi mesurer une fois qu'on connaît les besoins en eau des plantes"),
    "C": (["B"], "on ne câble qu'un capteur qu'on a choisi"),
    "D": (["A"], "le programme ne demande que les besoins relevés&nbsp;: il s'écrit sans le capteur "
                 "sous la main"),
    "E": (["B"], "on fabrique le support du capteur choisi, pas d'un capteur quelconque"),
    "F": (["C", "E"], "on n'assemble que ce qui existe&nbsp;: le capteur câblé <b>et</b> son support"),
    "G": (["D", "F"], "on téléverse un programme écrit dans un montage assemblé&nbsp;: il faut les deux"),
    "H": (["G"], "on ne teste que ce qui est téléversé et réglé"),
    "I": (["H"], "le jardin ne s'arrose seul qu'une fois la semaine d'essai passée"),
}
for _i, (_att, _r) in RAISONS4.items():
    if sorted(P4["anteriorite"][_i]) != sorted(_att):
        raise SystemExit("RAISONS4[%s] ne dit plus ce que dit le corrigé calculé — arrêt." % _i)
    _bonne = ant_txt(sorted(P4["anteriorite"][_i]))
    _prop = PROPOSITIONS4[_i]
    if _prop.count(_bonne) != 1 or len(set(_prop)) != len(_prop):
        raise SystemExit("PROPOSITIONS4[%s] : la bonne réponse doit y être une fois, sans doublon." % _i)
if sorted(PROPOSITIONS4) != sorted(i for i in P4["libelle"] if P4["anteriorite"][i]):
    raise SystemExit("PROPOSITIONS4 ne couvre pas exactement les tâches qui attendent quelque chose.")


def tableau_anteriorites(p, prefixe):
    """La table du jardin, colonne des antériorités en menus — la ligne de départ sert d'exemple."""
    # Trois colonnes, pas quatre : à 390 px, la colonne des menus sortait de l'écran
    # (capture du 10/12/2026). La lettre et le libellé partagent la première cellule.
    th = "<th>Tâche</th><th>Séances</th><th>Ne peut commencer qu'après</th>"
    lignes = []
    for i in sorted(p["libelle"]):
        jal = " <span class=\"jalon\">◆ jalon</span>" if p["nature"][i] == "jalon" else ""
        if not p["anteriorite"][i]:
            cel = "<td>rien&nbsp;: c'est le début <i>(exemple)</i></td>"
        else:
            cel = ('<td><select id="%s_%s" style="width:100%%;min-width:6.5em" '
                   'aria-label="Tâche %s : ne peut commencer qu\'après">%s</select></td>'
                   % (prefixe, i, i, opts(PROPOSITIONS4[i], vide="— ? —")))
        lignes.append("<tr><td><b>%s</b>&nbsp;· %s%s</td><td style=\"text-align:center\">%d</td>%s</tr>"
                      % (i, p["libelle"][i], jal, p["duree_tache"][i], cel))
    return ('<div class="tablewrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (th, "".join(lignes)))

P4_HTML = """
<div class="seance-panel" id="p4" role="tabpanel" aria-labelledby="tab-p4">
<section class="card">
  <h2>&#127793; 4e &middot; Organiser — le jardin connecté de Brooklyn</h2>
  <p>Cette fois, on te donne les tâches et leurs durées. On ne te donne <b>ni les dates, ni
  l'ordre</b>. Organiser, c'est établir ce que chaque tâche doit attendre, puis en déduire quand
  elle peut commencer.</p>

  <h3>a) Les contraintes d'antériorité, une par une</h3>
  <p>La colonne « Ne peut commencer qu'après » est <b>vide</b>&nbsp;: c'est toi qui la remplis,
  avec tes bandes de l'activité 1 sous les yeux. C'est le cœur du travail. La première ligne est
  remplie pour l'exemple.</p>
  <p>Pour chaque tâche, demande-toi ce qui doit être <b>fini</b> pour qu'on puisse la faire — pas
  ce qui vient avant dans la liste.</p>
  %(table)s
  <div class="q"><label for="p4_1">Combien de tâches ne dépendent de <b>rien</b>&nbsp;?</label>
    <select id="p4_1">%(q1)s</select></div>
  <div class="q"><label for="p4_2">Après la tâche <b>B</b>, deux tâches peuvent démarrer en même
  temps. Lesquelles&nbsp;?</label>
    <select id="p4_2">%(q2)s</select></div>
  <div class="q"><label for="p4_3">Regarde ce que la tâche <b>D</b> (écrire le programme)
  attend. Que peut-on en conclure&nbsp;?</label>
    <select id="p4_3">%(q3)s</select></div>

  <h3>b) Les dates au plus tôt</h3>
  <p>Une tâche commence <b>le plus tôt possible</b>&nbsp;: juste après la fin de la <b>plus
  tardive</b> des tâches qu'elle attend. Complète, en numéros de séance (la séance&nbsp;1 est la
  première du projet).</p>
  %(champs)s
  <div class="q"><label for="p4_fin">Le jalon <b>%(jalon)s</b> tombe donc à la fin de la séance&nbsp;:</label>
    <select id="p4_fin">%(qfin)s</select></div>

  <h3>c) Ce que tu écris</h3>
  <p>Deux tâches de ce projet peuvent avancer <b>en même temps</b>. Nomme-les, dis <b>pourquoi</b>
  elles le peuvent, et dis ce qu’une équipe de projet ferait concrètement de cette information — qui fait
  quoi, pendant que qui fait quoi.</p>
  <textarea id="p4_para" style="min-height:110px" aria-label="Deux tâches qui peuvent avancer en même temps, pourquoi, et ce qu’une équipe de projet en ferait"></textarea>
  <button class="btn small" data-check="3">Vérifier mon organisation</button>
  <p class="feedback" id="fb3" role="status"></p>

  <details class="correction"><summary>&#128269; La correction, et pourquoi elle est comme ça</summary>
    <p><b>Les contraintes, une par une.</b></p>
    <ul>%(corr_ant)s</ul>
    <p><b>Les dates au plus tôt.</b> %(corr_dates)s</p>
    <p><b>Comment on les trouve, sans logiciel&nbsp;:</b> on part du début, et pour chaque tâche on
    regarde <b>toutes</b> celles qu'elle attend&nbsp;; on prend celle qui finit <b>le plus tard</b>,
    et on commence juste après. C'est tout. Le logiciel ne fait rien d'autre, il le fait juste plus
    vite.</p>
    <p><b>Le parallélisme.</b> Après B, <b>C</b> (câbler) et <b>E</b> (fabriquer le support) ne
    s'attendent pas&nbsp;: elles peuvent être menées ensemble. <b>D</b> (écrire le programme)
    n'attend que A&nbsp;: elle peut démarrer très tôt, pendant que les autres câblent. C'est
    exactement l'information qui manque à un groupe qui « se répartit le travail » au hasard.</p>
    <p><b>Les marges.</b> Le calcul donne&nbsp;: %(marges)s. Une marge de +%(marge_d)d sur D veut dire
    que le programme pourrait être écrit %(marge_d_txt)s plus tard sans décaler la fin — donc que
    se précipiter dessus ne rapporte rien.</p>
    <p class="piege"><b>Piège classique.</b> Commencer une tâche « puisqu'on a le temps », sans
    regarder ce qu'elle attend. Assembler (F) avant que le support (E) soit fabriqué, ce n'est pas
    de l'avance&nbsp;: c'est du travail à refaire.</p>
    <p class="piege"><b>Deuxième piège.</b> Confondre « peut commencer » et « doit commencer ».
    Une date au plus tôt n'est pas un ordre&nbsp;: c'est une <b>limite basse</b>. On ne peut pas
    commencer avant&nbsp;; on peut commencer après, dans la limite de la marge.</p>
  <!--GANTT-->
  </details>
  <p class="retenir"><b>À retenir.</b> Organiser, c'est écrire ce que chaque tâche attend, puis
  faire descendre les dates de proche en proche&nbsp;: chaque tâche commence après la <b>plus
  tardive</b> de celles qu'elle attend. Les tâches qui ne s'attendent pas se mènent ensemble.</p>
  <p class="saved-note"><b>Critère de réussite&nbsp;:</b> tes dates sont justes, et tu peux dire à
  qui, dans une équipe de projet, travaille sur quoi <b>en même temps</b>.</p>
</section>
<p class="page-suivante"><button class="btn vers-seance" data-vers="gp" type="button">Le logiciel — Pas à pas ›</button></p>
</div>
"""


def champs_dates(p, prefixe, sans=("A",)):
    out = []
    for i in sorted(p["libelle"]):
        if i in sans:
            continue
        out.append(
            '<div class="q"><label for="%s_%s"><b>%s</b> &middot; %s</label>'
            '<select id="%s_%s">%s</select></div>'
            % (prefixe, i, i, p["libelle"][i], prefixe, i, opts(NUM)))
    return "".join(out)


# Un jalon ne dure pas : il tombe À LA FIN de la séance qui le précède, pas « en
# séance n + 1 » (la correction disait « I en séance 10 » pour un projet de 9).
_dates4 = ", ".join(("<b>%s</b> à la fin de la séance %d" % (i, P4["fin_au_plus_tot"][i])
                     if P4["nature"][i] == "jalon" else
                     "<b>%s</b> en séance %d" % (i, P4["debut_au_plus_tot"][i] + 1))
                    for i in sorted(P4["libelle"]))
P4_HTML = P4_HTML % {
    "table": tableau_anteriorites(P4, "p4a"),
    "corr_ant": "".join("<li><b>%s</b> attend <b>%s</b>&nbsp;: %s.</li>"
                        % (i, ant_txt(RAISONS4[i][0]), RAISONS4[i][1]) for i in sorted(RAISONS4)),
    "marge_d": P4["marges"]["D"],
    "marge_d_txt": seances(P4["marges"]["D"]),
    "champs": champs_dates(P4, "p4d", sans=("A", sorted(P4["libelle"])[-1])),
    "jalon": sorted(P4["libelle"])[-1],
    "qfin": opts(NUM),
    "corr_dates": _dates4 + ". Le projet dure donc <b>%d séances</b>." % P4["duree_totale"],
    "marges": marges_txt(P4),
    "q1": opts(["une seule : A", "deux : A et D", "trois", "aucune"]),
    "q2": opts(["C et D", "C et E", "D et E", "F et G"]),
    "q3": opts(["qu'elle doit être faite en dernier",
                "qu'elle peut être écrite très tôt, pendant que d'autres câblent ou fabriquent",
                "qu'elle est la plus importante du projet",
                "qu'elle ne sert à rien"]),
}

# ══════════════════════════════════════════════════════════════════════════
# 6. Parcours 3e — ÉLABORER : rien n'est donné, et on cherche le chemin
# ══════════════════════════════════════════════════════════════════════════
_hors3 = sorted(i for i, m in P3["marges"].items() if m > 0)
# Le menu de la durée : quatre nombres DIFFÉRENTS, rangés (le 15 sortait deux fois, audit
# du 10/12/2026 : somme des durées = durée + 3 dans ce projet).
_d3, _s3 = P3["duree_totale"], sum(P3["duree_tache"].values())
_Q1_3E = []
for _v in (_d3 - 2, _d3, _s3, _d3 + 1, _d3 + 3, _d3 - 1):
    if str(_v) not in _Q1_3E and _v > 0:
        _Q1_3E.append(str(_v))
_Q1_3E = sorted(_Q1_3E[:4], key=int)
assert str(_d3) in _Q1_3E and str(_s3) in _Q1_3E and len(_Q1_3E) == 4
# La question de la somme ne dit plus que la somme est fausse (elle le disait, à côté du
# menu de la durée) : « oui » est une proposition comme les autres.
_Q2_3E = ["oui : la durée d'un projet est la somme des durées de toutes ses tâches",
          "non : des tâches avancent en même temps, leurs durées ne s'additionnent pas",
          "non : il manque des tâches dans le tableau, donc la vraie somme est plus grande",
          "non : le jalon compte pour une séance, il faut l'ajouter à la somme"]

P3_HTML = """
<div class="seance-panel" id="p3" role="tabpanel" aria-labelledby="tab-p3">
<section class="card">
  <h2>&#127962; 3e &middot; Élaborer — le capteur de confort</h2>
  <p>En 3e, on ne te donne plus le planning&nbsp;: tu l'<b>élabores</b>. Tu identifies les tâches,
  tu estimes les durées, tu poses les contraintes — et tu cherches la seule chose qui décide de la
  date de fin&nbsp;: <b>le chemin le plus long</b>.</p>
  <p>Ta liste de l'activité 1 est écrite&nbsp;? Compare-la maintenant avec celle d'une équipe qui
  a eu le même besoin. Ce n'est pas « la » bonne liste&nbsp;: c'est un vrai découpage, avec ses
  chevauchements. Repère les tâches que tu avais oubliées, et celles que tu as découpées
  autrement.</p>
  <details class="aide liste-equipe"><summary>&#128203; Ma liste est écrite&nbsp;: j'ouvre celle de l'équipe</summary>
  %(table)s
  </details>

  <h3>a) La durée totale, et pourquoi</h3>
  <div class="q"><label for="p3_1">Combien de séances dure ce projet&nbsp;?</label>
    <select id="p3_1">%(q1)s</select></div>
  <div class="q"><label for="p3_2">Additionne toutes les durées du tableau&nbsp;: tu trouves
  <b>%(somme)d</b>. Le projet dure-t-il %(somme)d séances&nbsp;?</label>
    <select id="p3_2">%(q2)s</select></div>

  <h3>b) Le chemin le plus long</h3>
  <p>Cherche la <b>suite de tâches enchaînées</b> la plus longue, du début au jalon final. C'est
  elle qui fixe la date de fin.</p>
  <div class="q"><label for="p3_3">Quelle est cette suite&nbsp;?</label>
    <select id="p3_3">%(q3)s</select></div>
  <div class="q"><label for="p3_4">Les tâches <b>%(hors)s</b> n'y sont pas. On raccourcit
  <b>%(hors1)s</b> d'une séance. Combien de séances le projet gagne-t-il&nbsp;?</label>
    <select id="p3_4">%(q4)s</select></div>
  <div class="q"><label for="p3_5">On raccourcit maintenant <b>%(critique1)s</b> d'une séance.
  Combien le projet gagne-t-il&nbsp;?</label>
    <select id="p3_5">%(q5)s</select></div>
  <div class="q"><label for="p3_6">Comment ce chemin s'appelle-t-il, dans les entreprises et sur
  les logiciels&nbsp;?</label>
    <select id="p3_6">%(q6)s</select></div>

  <h3>c) Ce que tu écris — sur TON projet</h3>
  <p>Reprends ton propre projet de 3e. Écris <b>le chemin le plus long</b> de ton projet, sous la
  forme d'une suite de tâches, puis <b>la tâche sur laquelle il ne sert à rien de se
  précipiter</b>, avec la raison.</p>
  <textarea id="p3_chemin" style="min-height:120px" aria-label="Le chemin le plus long de ton projet, et une tâche sur laquelle il ne sert à rien de se précipiter, avec la raison"></textarea>
  <button class="btn small" data-check="4">Vérifier mon élaboration</button>
  <p class="feedback" id="fb4" role="status"></p>

  <details class="correction"><summary>&#128269; La correction, et pourquoi elle est comme ça</summary>
    <p><b>La durée totale est de %(duree)d séances</b>, alors que la somme des durées vaut
    %(somme)d. L'écart n'est pas une erreur&nbsp;: il vient du <b>parallélisme</b>. Plusieurs
    tâches avancent en même temps, donc leurs durées ne s'additionnent pas.</p>
    <p><b>Le chemin le plus long est %(chemin)s.</b> On le trouve en remontant depuis le jalon
    final&nbsp;: à chaque étape, on garde celle des tâches attendues qui finit <b>le plus tard</b>.
    En arrivant au début, on a la chaîne complète.</p>
    <p><b>Les tâches hors chemin&nbsp;: %(marges)s.</b> Le nombre entre parenthèses est leur
    <b>marge</b>&nbsp;: le retard qu'elles peuvent prendre sans rien décaler. Raccourcir l'une
    d'elles fait gagner <b>zéro séance</b> au projet — c'est le résultat le plus contre-intuitif de
    tout l'atelier, et le plus utile.</p>
    <p><b>Raccourcir une tâche du chemin</b>, en revanche, fait gagner une séance — jusqu'au moment
    où un <b>autre</b> chemin devient le plus long à son tour. C'est pour ça qu'on recalcule après
    chaque changement&nbsp;: le chemin le plus long n'est pas une propriété définitive du projet,
    c'est le résultat d'un calcul sur les durées du moment.</p>
    <p><b>Le nom du métier.</b> Cette chaîne s'appelle le <b>chemin critique</b>. « Critique » n'a
    rien à voir avec la difficulté ou l'importance&nbsp;: une tâche critique peut être facile. Elle
    est critique parce qu'<b>elle n'a aucune marge</b>.</p>
    <p class="piege"><b>Piège classique.</b> Prendre pour chemin critique la suite des tâches
    <b>les plus longues</b>. Ce n'est pas ça&nbsp;: c'est la suite <b>enchaînée</b> la plus longue.
    Une tâche de 3 séances qui n'attend personne et que personne n'attend n'est pas critique.</p>
    <p class="piege"><b>Deuxième piège.</b> Croire qu'ajouter des personnes sur une tâche la
    raccourcit. Certaines tâches se divisent (câbler quatre capteurs), d'autres non (attendre
    qu'une impression 3D se termine). Le planning ne dit pas ce qui se divise&nbsp;: il dit
    seulement <b>où ça vaudrait la peine d'essayer</b>.</p>
  <!--GANTT-->
  </details>
  <p class="retenir"><b>À retenir.</b> La durée d'un projet n'est pas la somme des durées de ses
  tâches&nbsp;: c'est la longueur de sa <b>plus longue chaîne enchaînée</b>. Gagner du temps
  ailleurs ne gagne rien. Ce chemin porte, dans le métier, le nom de <b>chemin critique</b>.</p>
  <p class="saved-note"><b>Critère de réussite&nbsp;:</b> tu peux montrer, sur ton propre projet,
  une tâche où se précipiter ne sert à rien — et dire pourquoi.</p>
</section>
<p class="page-suivante"><button class="btn vers-seance" data-vers="gp" type="button">Le logiciel — Pas à pas ›</button></p>
</div>
""" % {
    "table": tableau_taches(P3),
    "duree": P3["duree_totale"],
    "somme": sum(P3["duree_tache"].values()),
    "chemin": " &rarr; ".join(P3["chemin"]),
    "marges": marges_txt(P3),
    "hors": " et ".join(_hors3),
    "hors1": _hors3[0],
    "critique1": P3["chemin"][3],
    "q1": opts(_Q1_3E),
    "q2": opts(_Q2_3E),
    "q3": opts([" → ".join(P3["chemin"]),
                " → ".join([i for i in sorted(P3["libelle"])]),
                " → ".join(["A", "B", "G", "H", "I", "J", "K"]),
                " → ".join(["A", "B", "C", "F", "I", "J", "K"])]),
    "q4": opts(["aucune : elle n'est pas sur le chemin le plus long",
                "une séance", "deux séances", "cela dépend du nombre d'élèves"]),
    "q5": opts(["aucune", "une séance, tant qu'aucun autre chemin ne devient le plus long",
                "trois séances", "cela ne se calcule pas"]),
    "q6": opts(["le chemin de fer", "le chemin critique",
                "le chemin de traverse", "le chemin des écoliers"]),
}

# ══════════════════════════════════════════════════════════════════════════
# 7. Le logiciel — pas à pas, avec de vraies captures en français
# ══════════════════════════════════════════════════════════════════════════
GP_HTML = """
<div class="seance-panel" id="gp" role="tabpanel" aria-labelledby="tab-gp">

<section class="card">
  <h2>&#128421; Le logiciel — GanttProject, pas à pas</h2>
  <p class="retenir"><b>Le logiciel n'est pas la compétence.</b> Ce qui est évalué, c'est de savoir
  ce qu'est une tâche, une durée, une contrainte, et le chemin le plus long. On peut prouver tout
  cela avec des bandes de papier. Le logiciel sert à <b>recalculer vite</b> quand quelque chose
  change — et c'est déjà énorme.</p>
  <div class="voies">
    <div class="voie"><h4>&#127344; Voie A — avec le logiciel</h4>
      <p>Tu ouvres GanttProject, tu saisis, tu lis, tu affiches le chemin critique. Tu rends une
      capture de ton diagramme.</p></div>
    <div class="voie"><h4>&#127345; Voie B — sans ordinateur</h4>
      <p>Tu fais tout avec les <b>bandes de papier</b> de l'étape&nbsp;1 et une ligne de temps
      graduée. Tu rends ta feuille. <b>Les mêmes questions te seront posées</b>, et elles valent
      autant.</p></div>
  </div>
  <p class="saved-note">Ces cinq images sont de <b>vraies captures</b> du logiciel, prises en
  français, sur le fichier du jardin connecté que tu peux ouvrir toi-même
  (<code>jardin_connecte_brooklyn.gan</code>, à côté de cette page). Les détails de version sont
  dans <code>SOURCES_MEDIAS.md</code>.</p>
</section>

<section class="card">
  <h2>&#9312; Saisir les tâches et les durées</h2>
  <p>Au démarrage, GanttProject affiche deux moitiés. À <b>gauche</b>, un tableau&nbsp;: une ligne
  par tâche. À <b>droite</b>, le dessin&nbsp;: une barre par tâche, posée sur un calendrier. Les
  deux montrent la même chose. Quand tu changes une valeur à gauche, la barre bouge à droite —
  c'est le seul vrai service que rend le logiciel.</p>
  <figure>
    <img src="Images/ganttproject_1_saisir_les_taches_et_les_durees.png"
         alt="Fenêtre de GanttProject en français. En haut, la barre de menus : Projet, Éditer, Affichage, Tâches, Ressources, Aide. En dessous, deux onglets : Diagramme de Gantt, actif, et Diagramme des Ressources. Le tableau des tâches occupe la gauche, avec quatre colonnes : Nom, Date de début, Date de fin, Durée. Neuf lignes sont remplies, de A à I, pour le projet du jardin connecté : A Relever les besoins en eau des plantes de la cour, une séance ; B Choisir les grandeurs à mesurer, une séance ; C Câbler le capteur d'humidité du sol, deux séances ; D Écrire le programme d'arrosage, deux séances ; E Fabriquer le support étanche du capteur, trois séances ; F Assembler capteur, support et carte, une séance ; G Téléverser et régler le seuil d'arrosage, une séance ; H Tester une semaine et relever les mesures, deux séances ; I Le jardin s'arrose seul, durée zéro. À droite, le début du diagramme montre les barres correspondantes.">
    <figcaption><b>Ce que tu dois voir&nbsp;:</b> quatre colonnes — <b>Nom</b>, <b>Date de
    début</b>, <b>Date de fin</b>, <b>Durée</b> — et une ligne par tâche. La dernière ligne a une
    durée de <b>0</b>&nbsp;: c'est le jalon.<br>
    <b>Comment ajouter une tâche&nbsp;:</b> menu <b>Tâches</b>, puis la première entrée du menu.
    Une ligne vide apparaît&nbsp;; tape le nom, valide avec Entrée.<br>
    <b>Si tu ne vois pas la colonne Durée&nbsp;:</b> élargis le tableau en faisant glisser la
    séparation verticale entre le tableau et le dessin, vers la droite.</figcaption>
  </figure>
  <p><b>Attention à la première ligne du projet.</b> GanttProject place les tâches sur de vraies
  dates de calendrier, pas sur des « séances ». Il saute les samedis et les dimanches tout seul.
  Ici, une séance = un jour ouvré&nbsp;: la séance&nbsp;1 est le lundi de la première semaine. Ça
  ne change rien au raisonnement, et ça évite de recompter les week-ends à la main.</p>
</section>

<section class="card">
  <h2>&#9313; Changer une durée — la boîte des propriétés</h2>
  <p>La durée se tape directement dans la colonne <b>Durée</b>. Mais il vaut mieux connaître la
  boîte complète&nbsp;: c'est là que tout se règle. <b>Double-clique</b> sur une tâche.</p>
  <figure>
    <img src="Images/ganttproject_2_proprietes_duree_de_la_tache.png"
         alt="Boîte de dialogue intitulée Propriétés pour F, Assembler capteur, support et carte. Elle comporte quatre onglets : Général, actif ; Prédécesseurs ; Ressources ; Colonnes personnalisées. Dans l'onglet Général on lit : Nom, avec le texte de la tâche ; une case à cocher Jalon, décochée ; Options de planification, réglé sur dans cette boîte de dialogue ; Date de début, 14 septembre 2026 ; Date de fin, grisée, 14 septembre 2026 ; Durée, 1 ; Date de début au plus tôt, grisée ; Priorité, Normale ; Avancement, 0 ; Afficher dans la planification ; Graphisme ; Couleurs ; Lien internet. À droite, une grande zone Notes, vide. En bas à droite, les boutons OK et Annuler.">
    <figcaption><b>Ce que tu dois voir&nbsp;:</b> le champ <b>Durée</b>, et la case
    <b>Jalon</b>.<br>
    <b>Pour créer un jalon&nbsp;:</b> coche <b>Jalon</b>. La durée passe à zéro et la barre devient
    un <b>losange</b>. C'est ainsi qu'on écrit « le jardin s'arrose seul »&nbsp;: ce n'est pas un
    travail, c'est un résultat atteint.<br>
    <b>Pourquoi « Date de fin » est grisée&nbsp;:</b> parce qu'elle est <b>calculée</b>. Tu donnes
    le début et la durée&nbsp;; la fin en découle. Un logiciel de planification refuse qu'on lui
    impose deux fois la même information — s'il te laissait taper les trois, tu pourrais écrire
    quelque chose de faux.</figcaption>
  </figure>
</section>

<section class="card">
  <h2>&#9314; Déclarer ce qu'une tâche doit attendre</h2>
  <p>C'est <b>le geste important</b> de tout l'atelier. Sans lui, le logiciel n'est qu'un tableau
  de dates&nbsp;; avec lui, il devient un outil qui recalcule.</p>
  <p>Dans la même boîte, va sur l'onglet <b>Prédécesseurs</b>.</p>
  <figure>
    <img src="Images/ganttproject_3_declarer_les_predecesseurs.png"
         alt="La même boîte Propriétés pour F, onglet Prédécesseurs. Deux boutons en haut : Ajouter, actif, et Supprimer, grisé. Un tableau à cinq colonnes : ID, Nom de la tâche, Relation, Retard, Contrainte. Deux lignes y figurent : identifiant 2, C Câbler le capteur d'humidité, relation Fin-Début, retard 0, contrainte Forte ; identifiant 4, E Fabriquer le support étanche, relation Fin-Début, retard 0, contrainte Forte. En bas à droite, les boutons OK et Annuler.">
    <figcaption><b>Ce que tu dois voir&nbsp;:</b> une ligne par tâche attendue, avec la relation
    <b>Fin-Début</b>.<br>
    <b>Ce que « Fin-Début » veut dire&nbsp;:</b> la <b>fin</b> de la tâche attendue commande le
    <b>début</b> de celle-ci. C'est exactement la contrainte d'antériorité du programme, et c'est
    la seule dont tu auras besoin.<br>
    <b>Pour en ajouter une&nbsp;:</b> clique <b>Ajouter</b>, puis choisis la tâche dans la liste.
    Le <b>Retard</b> reste à 0.<br>
    <b>Ici, F attend deux tâches&nbsp;: C et E.</b> Le logiciel la fera commencer après la
    <b>plus tardive</b> des deux, tout seul — c'est le calcul qu'on ferait à la main
    sur le diagramme.</figcaption>
  </figure>
  <p class="piege"><b>L'autre façon de faire, plus rapide et plus risquée&nbsp;:</b> sur le dessin,
  attraper le <b>bord</b> d'une barre et le tirer jusqu'à une autre barre. Le lien se crée. C'est
  pratique, mais on relie facilement les mauvaises tâches sans s'en apercevoir. Après un
  glisser-déposer, <b>rouvre toujours l'onglet Prédécesseurs pour vérifier</b>.</p>
</section>

<section class="card">
  <h2>&#9315; Lire le diagramme&nbsp;: les barres et les dates</h2>
  <p>Une fois les contraintes posées, le logiciel place tout. Les barres se décalent, et des
  <b>flèches</b> apparaissent&nbsp;: chaque flèche est une contrainte que tu as déclarée.</p>
  <figure>
    <img src="Images/ganttproject_4_les_barres_et_les_dates.png"
         alt="Fenêtre complète de GanttProject. À gauche le tableau des neuf tâches avec leurs dates et durées ; à droite le diagramme. L'échelle du haut affiche Semaine 36, Semaine 37, Semaine 38, Semaine 39, Semaine 40, et les numéros de jours en dessous. Neuf barres bleues sont posées en escalier, une par tâche, reliées par des flèches noires qui partent de la fin d'une barre pour rejoindre le début de la suivante. La dernière tâche est un petit losange bleu, sans longueur. Deux barres, celles de C et de D, ne sont reliées à rien vers l'aval immédiat et se chevauchent dans le temps avec d'autres barres. En haut du diagramme, les commandes Zoom avant, Zoom arrière, Début du projet, Reculer, Avancer, et à droite Afficher le chemin critique.">
    <figcaption><b>Ce que tu dois voir&nbsp;:</b> des barres en escalier, des <b>flèches</b>, et un
    <b>losange</b> à la fin.<br>
    <b>Ce que raconte le dessin&nbsp;:</b> deux barres qui se <b>chevauchent verticalement</b> sont
    deux tâches qui avancent <b>en même temps</b>. C'est le parallélisme, et c'est visible d'un
    coup d'œil — impossible à voir dans une simple liste.<br>
    <b>Si tes barres sont minuscules&nbsp;:</b> clique <b>Zoom avant</b>. Si tu es perdu dans le
    calendrier&nbsp;: <b>Début du projet</b> te ramène au premier jour.</figcaption>
  </figure>
</section>

<section class="card">
  <h2>&#9316; Faire apparaître le chemin le plus long</h2>
  <p>En haut à droite du diagramme, une commande&nbsp;: <b>Afficher le chemin critique</b>.
  Clique dessus.</p>
  <figure>
    <img src="Images/ganttproject_5_afficher_le_chemin_critique.png"
         alt="La même fenêtre après activation. La commande en haut à droite est devenue Masquer le chemin critique. Sept des neuf barres sont désormais hachurées : celles des tâches A, B, E, F, G, H et le losange final. Deux barres restent bleues et unies : celle de C, Câbler le capteur d'humidité du sol, et celle de D, Écrire le programme d'arrosage. Les flèches de dépendance sont inchangées.">
    <figcaption><b>Ce que tu dois voir&nbsp;:</b> certaines barres changent d'aspect —
    <b>hachurées</b> dans cette version. Ce sont celles qui n'ont <b>aucune marge</b>.<br>
    <b>Celles qui restent unies</b> — ici <b>C</b> et <b>D</b> — peuvent prendre du retard sans
    décaler la fin du projet.<br>
    <b>Le bouton change de nom&nbsp;:</b> il affiche maintenant <b>Masquer le chemin critique</b>.
    C'est ainsi qu'on sait qu'il est actif.</figcaption>
  </figure>
  <p class="piege"><b>Ne dis jamais « les barres rouges ».</b> Selon la version et le système,
  la mise en évidence peut être une hachure, une couleur, un contour. Dis « <b>les tâches mises en
  évidence</b> » — ce sera vrai partout, et tu ne seras pas perdu devant un autre écran.</p>

  <h3>Vérifie que tu sais te repérer</h3>
  <div class="q"><label for="gp_1">Où trouve-t-on la commande qui fait apparaître le chemin le plus
  long&nbsp;?</label><select id="gp_1">%(g1)s</select></div>
  <div class="q"><label for="gp_2">Dans la boîte des propriétés, quel onglet sert à déclarer ce
  qu'une tâche doit attendre&nbsp;?</label><select id="gp_2">%(g2)s</select></div>
  <div class="q"><label for="gp_3">Comment transforme-t-on une tâche en jalon&nbsp;?</label>
    <select id="gp_3">%(g3)s</select></div>
  <div class="q"><label for="gp_4">Pourquoi le champ « Date de fin » est-il grisé&nbsp;?</label>
    <select id="gp_4">%(g4)s</select></div>
  <div class="q"><label for="gp_5">Que signifie la relation <b>Fin-Début</b>&nbsp;?</label>
    <select id="gp_5">%(g5)s</select></div>
  <div class="q"><label for="exp_gp">As-tu ouvert le fichier et cliqué toi-même sur la commande du
  chemin critique&nbsp;? <span style="color:var(--sub)">(la voie B compte aussi&nbsp;: le faire au
  crayon sur tes bandes)</span></label><select id="exp_gp" data-exp="gp">%(gexp)s</select></div>
  <button class="btn small" data-check="5">Vérifier mon pas à pas</button>
  <p class="feedback" id="fb5" role="status"></p>

  <details class="correction"><summary>&#128269; La correction, et pourquoi elle est comme ça</summary>
    <p><b>La commande du chemin critique</b> est <b>en haut à droite du diagramme</b>, pas dans un
    menu. Beaucoup d'élèves la cherchent dans « Affichage » et abandonnent&nbsp;: elle est sur la
    barre du diagramme lui-même, à l'opposé des commandes de zoom.</p>
    <p><b>L'onglet Prédécesseurs</b> est le seul endroit où l'on <b>voit et vérifie</b> les
    contraintes d'une tâche. Le glisser-déposer les crée&nbsp;; cet onglet les prouve.</p>
    <p><b>La case Jalon</b> met la durée à zéro et remplace la barre par un losange. Mettre « 0 »
    dans la colonne Durée produit le même résultat&nbsp;: les deux chemins mènent au même endroit,
    et c'est normal — un logiciel offre souvent plusieurs façons de dire la même chose.</p>
    <p><b>La date de fin est calculée</b> à partir du début et de la durée. La griser est une
    protection&nbsp;: elle empêche d'écrire un planning qui se contredit lui-même.</p>
    <p><b>Fin-Début</b>&nbsp;: la fin de l'une commande le début de l'autre. C'est le mot du métier
    pour la contrainte d'antériorité du programme.</p>
    <p class="piege"><b>Le piège du logiciel.</b> Un diagramme joli ne prouve rien. Si les
    contraintes n'ont pas été déclarées, toutes les barres commencent le premier jour, le dessin
    est net, et il est faux. <b>Les flèches sont la preuve que le planning existe</b>&nbsp;: pas de
    flèche, pas de planning.</p>
  </details>
  <p class="retenir"><b>À retenir.</b> Le logiciel ne planifie pas à ta place&nbsp;: il applique
  les contraintes que <b>tu</b> lui as données, et il recalcule quand tu changes une durée. Le
  travail — identifier les tâches, estimer les durées, dire ce qui attend quoi — reste
  entièrement le tien.</p>
  <p class="saved-note"><b>Critère de réussite&nbsp;:</b> ton diagramme a des <b>flèches</b>, un
  <b>losange</b> à la fin, et tu peux montrer du doigt une tâche qui n'est pas sur le chemin le
  plus long.</p>
</section>
</div>
""" % {
    "g1": opts(["dans le menu Affichage",
                "en haut à droite du diagramme, à côté des états de référence",
                "dans le menu Projet",
                "en bas de la fenêtre, près de la barre d'état"]),
    "g2": opts(["Général", "Prédécesseurs", "Ressources", "Colonnes personnalisées"]),
    "g3": opts(["en cochant la case Jalon, ce qui met sa durée à zéro",
                "en la mettant en gras",
                "en la plaçant en dernière ligne du tableau",
                "en supprimant ses prédécesseurs"]),
    "g4": opts(["parce que le logiciel est en version d'essai",
                "parce qu'elle est calculée à partir du début et de la durée",
                "parce qu'on ne peut pas finir une tâche",
                "parce qu'il faut d'abord enregistrer le fichier"]),
    "g5": opts(["la fin de la tâche attendue commande le début de celle-ci",
                "les deux tâches finissent le même jour",
                "les deux tâches commencent le même jour",
                "la tâche se termine dès qu'elle commence"]),
    "gexp": opts(["— pas encore —",
                  "oui, je l'ai fait moi-même et j'ai vu les tâches changer d'aspect"],
                 vide="— où en es-tu ? —"),
}

# ══════════════════════════════════════════════════════════════════════════
# 8. Bilan, auto-positionnement, blocs de la règle n°4, pied de page
# ══════════════════════════════════════════════════════════════════════════
BAS_T = """
</div>
<div class="page">

<!-- Règles d'or n°4, n°301, n°306 : la clôture se lit Bonus → Bilan → renvoi au QCM. Jusqu'au 22/11/2026 le Bonus
     venait après le QCM ; l'audit du 22/11 l'a vu quand les scripts de fin de page ont repoussé le bouton à 53 %%. -->
%(bonus)s

<section class="card">
  <h2>&#127937; Bilan — et ton hypothèse de départ</h2>
  <p>Tu avais répondu, au début, à cette question&nbsp;: <i>un projet dure 9 séances, on divise par
  deux la durée d'une tâche — le projet finit-il plus tôt&nbsp;?</i></p>
  <p>La réponse est <b>« ça dépend »</b>, et on sait maintenant <b>de quoi</b>&nbsp;: de la
  présence, ou non, de cette tâche sur le <b>chemin le plus long</b>. Sur le chemin&nbsp;: on gagne.
  Hors du chemin&nbsp;: on ne gagne rien du tout, on transpire pour rien.</p>
  <p>Relis ta réponse du début. Tu peux la corriger ici — on garde les deux, c'est ça qui montre le
  chemin parcouru.</p>
  <textarea id="hyp2" style="min-height:90px" aria-label="Ta réponse corrigée après l'atelier"></textarea>
  <h3>Où en es-tu&nbsp;?</h3>
  <div class="q"><label for="pos_1"><b>C7.1</b> — %(verbe)s un processus de conception et de
  réalisation dans une durée, avec des tâches identifiées&nbsp;:</label><select id="pos_1">%(pos)s</select></div>
  <div class="q"><label for="pos_2">Je sais distinguer une <b>tâche</b> d'un jalon, et dire ce
  qu'est une <b>contrainte d'antériorité</b>&nbsp;:</label><select id="pos_2">%(pos)s</select></div>
  <div class="q"><label for="pos_3">Je sais expliquer pourquoi accélérer une tâche ne fait pas
  toujours gagner du temps&nbsp;:</label><select id="pos_3">%(pos)s</select></div>
</section>

<section class="card">
  <h2>&#129504; Prêt&middot;e à t'entraîner&nbsp;?</h2>
  <p>Le QCM (questionnaire à choix multiples) de cet atelier comporte <b>30 questions</b>, dont <b>5 illustrées</b> par les captures
  du logiciel. Il balaie le vocabulaire, les trois façons de travailler un planning selon le
  niveau, le chemin le plus long, et le pas à pas du logiciel&nbsp;: tu y trouveras donc quelques
  questions qui vont un peu plus loin que ta page.</p>
  <p><a class="btn qcm" href="qcm_C7.1_planification_taches.html">&#129504; Ouvrir le QCM (30 questions)</a></p>
</section>

</div>
<section class="card syntheses">
  <h2>&#128220; Les traces &agrave; garder</h2>
  <p>Ce que cet atelier t'apprend tient en deux pages, &agrave; relire avant l'&eacute;valuation.
  Imprime la synth&egrave;se en PDF et d&eacute;pose-la sur l'ENT&nbsp;:</p>
  <p><a class="btn" href="Synthèses/synthese_eleve_C7.1_planification.html">&#128204; Synth&egrave;se &eacute;l&egrave;ve &mdash; planifier les t&acirc;ches</a>
  &nbsp; <a class="btn" href="Synthèses/synthese_professeur_C7.1_planification.html">&#127891; Synth&egrave;se professeur</a></p>
</section>
<footer>Ressource originale &middot; Thème 3 &middot; C7.1 &middot; images, licences et
limites dans <code>SOURCES_MEDIAS.md</code> &middot; page utilisable hors ligne, aucune donnée
envoyée.%(licence)s</footer>
</main>
"""   # gabarit : formaté par page(), pas au chargement

# Les quatre niveaux du livret scolaire (LSU), comme dans les autres lots (audit du 10/12/2026).
POS = opts(["maîtrise insuffisante — je ne sais pas encore le faire",
            "maîtrise fragile — j'y arrive avec de l'aide",
            "maîtrise satisfaisante — j'y arrive seul&middot;e",
            "très bonne maîtrise — je peux l'expliquer à quelqu'un"],
           vide="— me positionner —")

# ══════════════════════════════════════════════════════════════════════════
# 9. Les réponses attendues — construites ici, jamais retapées dans le script
# ══════════════════════════════════════════════════════════════════════════
JALON4 = sorted(P4["libelle"])[-1]
ATTENDU = {
    "be_1": "on peut dire, à un instant donné, si elle est terminée ou non",
    "be_2": "un jalon : un point de contrôle, qui ne dure pas",
    "be_3": "peuvent avancer en même temps : c'est là qu'on gagne du temps",
    "p5_1": "elle recule d'une séance : C est sur la chaîne qui décide de la fin",
    "p5_2": "elle ne bouge pas : D a de la marge, E attend de toute façon C",
    "p5_3": "non : gagner du temps sur une tâche qui a de la marge ne fait rien gagner",
    "p5_4": "parce qu'elle attend C ET D, donc la plus tardive des deux",
    "p4_1": "une seule : A",
    "p4_2": "C et E",
    "p4_3": "qu'elle peut être écrite très tôt, pendant que d'autres câblent ou fabriquent",
    "p4_fin": str(P4["duree_totale"]),
    "p3_1": str(P3["duree_totale"]),
    "p3_2": _Q2_3E[1],
    "p3_3": " → ".join(P3["chemin"]),
    "p3_4": "aucune : elle n'est pas sur le chemin le plus long",
    "p3_5": "une séance, tant qu'aucun autre chemin ne devient le plus long",
    "p3_6": "le chemin critique",
    "gp_1": "en haut à droite du diagramme, à côté des états de référence",
    "gp_2": "Prédécesseurs",
    "gp_3": "en cochant la case Jalon, ce qui met sa durée à zéro",
    "gp_4": "parce qu'elle est calculée à partir du début et de la durée",
    "gp_5": "la fin de la tâche attendue commande le début de celle-ci",
}
for _i in sorted(P4["libelle"]):
    if _i != "A" and _i != JALON4:
        ATTENDU["p4d_" + _i] = str(P4["debut_au_plus_tot"][_i] + 1)
for _i in sorted(PROPOSITIONS4):
    ATTENDU["p4a_" + _i] = ant_txt(sorted(P4["anteriorite"][_i]))
# 5e, activité 1 : trois dates LUES sur la frise du planning fourni
ATTENDU["a1_5_1"] = str(P5["debut_au_plus_tot"]["D"] + 1)
ATTENDU["a1_5_2"] = str(P5["debut_au_plus_tot"]["E"] + P5["duree_tache"]["E"])
ATTENDU["a1_5_3"] = str(P5["duree_totale"])

GROUPES = {
    "0": ["be_1", "be_2", "be_3"],
    "2": ["p5_1", "p5_2", "p5_3", "p5_4"],
    "3": (sorted(k for k in ATTENDU if k.startswith("p4a_")) + ["p4_1", "p4_2", "p4_3"]
          + sorted(k for k in ATTENDU if k.startswith("p4d_")) + ["p4_fin"]),
    "4": ["p3_1", "p3_2", "p3_3", "p3_4", "p3_5", "p3_6"],
    "5": ["gp_1", "gp_2", "gp_3", "gp_4", "gp_5"],
}

SCRIPT_T = """
<script>
"use strict";
const KEY="atelier_c7_1_planification_taches";
const ATT=%(att)s;
const GRP=%(grp)s;
const $=id=>document.getElementById(id);
const val=id=>{const e=$(id);return e?e.value:"";};
window.__valid = window.__valid || {};
window.__exp = window.__exp || {};

/* ══════ Sauvegarde locale — rien ne part d'ici ══════ */
function collect(){
  const o={inputs:{}, valid:window.__valid, exp:window.__exp};
  document.querySelectorAll("select,textarea").forEach(e=>{ if(e.id) o.inputs[e.id]=e.value; });
  return o;
}
function save(){ try{ localStorage.setItem(KEY, JSON.stringify(collect())); }catch(err){} }
function restore(){
  let o=null; try{ o=JSON.parse(localStorage.getItem(KEY)||"null"); }catch(err){}
  if(!o) return;
  Object.entries(o.inputs||{}).forEach(([id,v])=>{ const e=$(id); if(e) e.value=v; });
  window.__valid=o.valid||{}; window.__exp=o.exp||{};
}
document.addEventListener("change", ev=>{
  if(/SELECT|TEXTAREA/.test(ev.target.tagName)){
    const x=ev.target.dataset.exp;
    if(x) window.__exp[x] = /^(oui|j'ai)/i.test(ev.target.value);
    save();
  }
});
document.addEventListener("input", ev=>{ if(ev.target.tagName==="TEXTAREA") save(); });

$("btnPrint").addEventListener("click", ()=>window.print());
/* Effacement en deux clics, dans la page : jamais de boîte modale (audit externe A05, 10/11/2026). */
let _resetArme = 0;
$("btnReset").addEventListener("click", ()=>{
  const b = $("btnReset"), t = Date.now();
  if(_resetArme && t - _resetArme < 6000){ localStorage.removeItem(KEY); location.reload(); return; }
  _resetArme = t; const texte = b.textContent; b.textContent = "🗑 Clique encore pour confirmer l'effacement";
  setTimeout(()=>{ if(_resetArme === t){ _resetArme = 0; b.textContent = texte; } }, 6000);
});
$("btnEssentiel").addEventListener("click", ()=>{
  const on=document.body.classList.toggle("essentiel");
  $("btnEssentiel").setAttribute("aria-pressed", on?"true":"false");
  $("btnEssentiel").textContent = on ? "🎯 Mode essentiel : ON" : "🎯 Mode essentiel : OFF";
});

/* ══════ Onglets ══════ */
document.querySelectorAll(".seance-tab").forEach(tab=>{
  tab.addEventListener("click", ()=>{
    document.querySelectorAll(".seance-tab").forEach(t=>{t.classList.remove("active");t.setAttribute("aria-selected","false");});
    document.querySelectorAll(".seance-panel").forEach(p=>p.classList.remove("active"));
    tab.classList.add("active"); tab.setAttribute("aria-selected","true");
    $(tab.dataset.panel).classList.add("active");
    majBandeau();
    window.scrollTo({top:$("seances").offsetTop-8,
      behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"});
  });
});

/* ══ Règle d'or n°101 — chaque séance mène explicitement à la suivante ══ */
document.querySelectorAll(".vers-seance").forEach(b => b.addEventListener("click", () => {
  const onglet = document.querySelector('.seance-tab[data-panel="' + b.dataset.vers + '"]');
  if(onglet){ onglet.click(); }
}));

/* ══════ Lecture des productions écrites (règles n°49 et n°50) ══════ */
const bas = t => t.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").replace(/[’']/g,"'");
const lignes = t => t.split(/\\n+/).map(x=>x.trim()).filter(x=>x.length>2);
/* « 1 date », « 2 dates » : jamais « date(s) » sous les yeux de l'élève */
const pl = (n, un, plusieurs) => n + " " + (n>1 ? plusieurs : un);
const compteQcm = (ids)=>{
  let ok=0, vides=0;
  ids.forEach(id=>{ const v=val(id); if(!v) vides++; else if(v===ATT[id]) ok++; });
  return {ok:ok, vides:vides, total:ids.length};
};

/* ══════ Vérificateurs ══════ */
const CHECKS = {
  /* Billet d'entrée — sans note */
  0: function(){
    const r=compteQcm(GRP["0"]);
    let extra;
    if(r.vides) extra=" Réponds d'abord aux "+r.vides+" question(s) restante(s) — aucune note n'est prise.";
    else if(r.ok===3) extra=" 🎯 Les trois mots sont en place : passe aux bandes de papier.";
    else extra=" Aucune note n'est prise : ouvre la capsule « Je révise en 3 minutes », puis refais le billet.";
    return {score:r.ok, total:r.total, extra:extra, valide:!r.vides};
  },

  /* Activité 1 — les bandes, puis (5e) trois dates lues sur la frise, ou (4e, 3e) trois tâches et un jalon */
  1: function(){
    if(GRP["1"]){
      /* 5e : le planning est fourni ; on vérifie ce que la frise fait LIRE, sans tolérance (n°71) */
      const r=compteQcm(GRP["1"]), fait=!!window.__exp.bandes;
      let extra;
      if(!fait) extra=" ✂️ Les bandes d'abord : découpe-les, colle-les, puis reviens. C'est ta frise qui répond, pas la page.";
      else if(r.vides) extra=" Il reste "+pl(r.vides,"date","dates")+" à lire sur ta frise.";
      else if(r.ok<r.total) extra=" "+pl(r.total-r.ok,"date ne tombe","dates ne tombent")+" pas juste. Vérifie que chaque bande commence juste après la fin de la PLUS TARDIVE des tâches qu'elle attend — pas après celle du dessus.";
      else extra=" 👏 Ta frise dit les bonnes dates : tu sais lire un planning.";
      return {score:r.ok+(fait?1:0), total:r.total+1, extra:extra, valide: fait && r.ok===r.total};
    }
    const t=val("a1_taches"), b=bas(t), L=lignes(t);
    /* une durée écrite sur au moins trois lignes (« 2 séances » ou « séance 2 ») */
    const avecDuree = L.filter(x=>/(\\d+\\s*(seance|seances|s\\b|h\\b|heure)|seances?\\s*\\d)/.test(bas(x))).length;
    /* un verbe d'action sur au moins trois lignes */
    const VERBES=/(cabl|fabriqu|dessin|mesur|choisi|ecri|program|assembl|imprim|monte|coupe|percer|perce|souder|soude|test|releve|relev|install|regl|telecharg|televers|coll|visser|visse|decoup|model|redig|observ|calcul|verifi|peindre|peint|trac)/;
    const avecVerbe = L.filter(x=>VERBES.test(bas(x))).length;
    /* le jalon : une ligne qui annonce un état atteint, sans durée */
    const jalon = /jalon|est en service|fonctionne|est valide|est termine|s'arrose seul|est pret|est prete|signale/.test(b);
    const bandes = !!window.__exp.bandes;
    let extra="", ok=0;
    if(avecDuree>=3) ok++;
    if(avecVerbe>=3) ok++;
    if(jalon) ok++;
    if(bandes) ok++;
    if(!bandes){
      extra=" ✂️ Les bandes d'abord : découpe-les, colle-les, puis reviens. Cette page ne peut pas le faire à ta place, et c'est le seul moment où tu VOIS les durées.";
    } else if(L.length<4){
      extra=" Il manque des lignes : trois tâches, puis une quatrième ligne pour le jalon.";
    } else if(avecVerbe<3){
      extra=" Au moins une de tes lignes n'est pas une tâche. Le test : est-ce que quelqu'un pourrait dire « c'est fini » en passant dans la salle ?";
    } else if(avecDuree<3){
      extra=" Il manque des durées. Tu ne les connais pas — tu les ESTIMES, et tu écris le nombre : « 2 séances ».";
    } else if(!jalon){
      extra=" Il manque le jalon : une quatrième ligne qui dit un état atteint (« le prototype fonctionne »), sans durée.";
    } else {
      extra=" 👏 Tâches, durées et jalon : tu as tout ce que le programme nomme.";
    }
    return {score:ok, total:4, extra:extra, valide: bandes && avecVerbe>=3 && avecDuree>=3 && jalon && t.trim().length>=90};
  },

  /* 5e — suivre */
  2: function(){
    const r=compteQcm(GRP["2"]);
    const t=val("p5_bilan"), b=bas(t);
    const ouEn = /(fini|termine|fait|en cours|avance|seance)/.test(b);
    const retard = /(retard|pas fini|pas termine|en retard|bloque)/.test(b);
    const decale = /(decale|recule|repousse|plus tard|repouss|mise en service|jalon|fin du projet|rien ne bouge|ne decale)/.test(b);
    const ecritOk = lignes(t).length>=3 && ouEn && retard && decale && t.trim().length>=120;
    let extra="";
    if(r.vides) extra=" Il reste "+r.vides+" question(s) à choisir.";
    else if(!ecritOk){
      extra=" Ton point d'avancement doit dire TROIS choses : où en est le projet, ce qui est en retard, et ce que ce retard décale.";
      if(ouEn && retard && !decale) extra=" Tu dis le retard, mais pas sa CONSÉQUENCE. Est-ce que la mise en service recule, oui ou non — et pourquoi ?";
    } else if(r.ok===r.total) extra=" ✅ Tu ne fais pas que constater : tu dis ce que le retard décale. C'est ça, suivre un projet.";
    return {score:r.ok, total:r.total, extra:extra, valide: r.ok>=r.total-1 && ecritOk};
  },

  /* 4e — organiser */
  3: function(){
    const r=compteQcm(GRP["3"]);
    /* Les dates sont des RÉSULTATS DE CALCUL : aucune tolérance sur elles.
       Une date fausse n'est pas une inattention, c'est un calcul faux — et
       l'accepter apprendrait à l'élève que « à peu près » suffit. */
    const dates = GRP["3"].filter(id=>/^p4d_|^p4_fin$/.test(id));
    const rd = compteQcm(dates);
    const datesOk = rd.ok===rd.total;
    /* Les contraintes sont le cœur du verbe « organiser » : aucune tolérance non plus. */
    const ra = compteQcm(GRP["3"].filter(id=>/^p4a_/.test(id)));
    const antsOk = ra.ok===ra.total;
    const t=val("p4_para"), b=bas(t);
    const nomme = (b.match(/\\b[a-i]\\b/g)||[]).length>=2 || /(cabl|fabriqu|programm|support)/.test(b);
    const pourquoi = /(n'attend|attendent pas|aucune contrainte|pas de contrainte|independant|ne depend|rien a voir|en meme temps)/.test(b);
    const groupe = /(pendant que|qui fait|se partage|repartir|repartit|un groupe|l'autre|deux eleves|binome|equipe)/.test(b);
    const ecritOk = nomme && pourquoi && groupe && t.trim().length>=110;
    let extra="";
    if(r.vides) extra=" Il reste "+pl(r.vides,"réponse","réponses")+" à donner — pense aux contraintes et aux dates au plus tôt.";
    else if(!antsOk) extra=" "+pl(ra.total-ra.ok,"contrainte n'est pas juste.","contraintes ne sont pas justes.")+" Pour chaque tâche, demande-toi ce qui doit être FINI pour qu'on puisse la faire — pas ce qui vient avant dans la liste.";
    else if(!datesOk) extra=" "+pl(rd.total-rd.ok,"date ne tombe","dates ne tombent")+" pas juste. Reprends de proche en proche : chaque tâche commence après la PLUS TARDIVE de celles qu'elle attend — pas après la première.";
    else if(!ecritOk){
      extra=" Ton texte doit NOMMER les deux tâches, dire POURQUOI elles peuvent avancer ensemble, et dire qui ferait quoi pendant ce temps.";
      if(nomme && pourquoi && !groupe) extra=" Il manque la décision : concrètement, dans l’équipe du projet, qui travaille sur l'une pendant que qui travaille sur l'autre ?";
    } else extra=" ✅ Tu ne lis pas seulement le planning : tu en tires une décision d'équipe.";
    return {score:r.ok, total:r.total, extra:extra, valide: antsOk && datesOk && r.ok>=r.total-1 && ecritOk};
  },

  /* 3e — élaborer */
  4: function(){
    const r=compteQcm(GRP["4"]);
    const t=val("p3_chemin"), b=bas(t);
    const suite = /(->|→|puis|ensuite|,)/.test(t) && lignes(t).length>=2;
    const tache = /(tache|etape)/.test(b) || (b.match(/\\b[a-k]\\b/g)||[]).length>=3;
    const raison = /(marge|pas sur le chemin|hors du chemin|ne change rien|ne fait rien gagner|attend de toute facon|rien gagner|aucune seance)/.test(b);
    const ecritOk = suite && tache && raison && t.trim().length>=110;
    let extra="";
    if(r.vides) extra=" Il reste "+r.vides+" question(s) à choisir.";
    else if(!ecritOk){
      extra=" Il faut DEUX choses : la suite enchaînée de ton projet, et une tâche où se précipiter ne sert à rien, AVEC la raison.";
      if(suite && tache && !raison) extra=" La raison manque. Pourquoi se précipiter sur cette tâche-là ne fait-il rien gagner ? Le mot à employer est « marge ».";
    } else if(r.ok===r.total) extra=" 🏁 Tu sais dire où il faut se dépêcher, et où c'est inutile. C'est tout l'intérêt du chemin critique.";
    return {score:r.ok, total:r.total, extra:extra, valide: r.ok>=r.total-1 && ecritOk};
  },

  /* Le logiciel */
  5: function(){
    const r=compteQcm(GRP["5"]);
    const fait = !!window.__exp.gp;
    let extra="";
    if(r.vides) extra=" Il reste "+r.vides+" question(s) à choisir.";
    else if(!fait) extra=" 🖱 Ouvre le fichier et clique toi-même sur la commande du chemin critique — ou fais-le au crayon sur tes bandes (voie B). Regarder une capture n'est pas manipuler.";
    else if(r.ok===r.total) extra=" ✅ Tu sais où sont les commandes, et tu sais ce qu'elles font. Le logiciel ne te fera plus peur.";
    return {score:r.ok, total:r.total, extra:extra, valide: fait && r.ok>=r.total-1};
  }
};

/* ══════ Boutons de vérification ══════ */
document.querySelectorAll("[data-check]").forEach(btn=>{
  btn.addEventListener("click", ()=>{
    const n=btn.dataset.check;
    const res=CHECKS[n]();
    const zone=$("fb"+n);
    zone.textContent = "Score : "+res.score+" / "+res.total+"."+(res.extra||"");
    /* « show » : la feuille de style cache `.feedback` tant qu'il n'a rien à dire. Sans ce mot, le score et le conseil
       étaient écrits mais jamais affichés — sur les six vérifications de la page (vu le 25/11/2026 par le banc du
       mode mission : « le message de la vérification de la page ne s'affiche pas »). */
    zone.className = "feedback show " + (res.valide ? "ok" : (res.score>0 ? "mixte" : "err"));
    window.__valid[n] = !!res.valide;
    save(); majProgres();
  });
});

/* ══════ Barre de progression et pastilles d'onglet ══════ */
const PANNEAU = %(panneau)s;
function majProgres(){
  const faits = Object.keys(PANNEAU).filter(k=>window.__valid[k]);
  /* une étape compte quand TOUS ses vérificateurs sont validés */
  const parPanneau = {};
  Object.entries(PANNEAU).forEach(([k,p])=>{
    if(!(p in parPanneau)) parPanneau[p]=true;
    if(!window.__valid[k]) parPanneau[p]=false;
  });
  const n = Object.values(parPanneau).filter(Boolean).length;
  const tot = Object.keys(parPanneau).length;
  $("progFill").style.width = (100*n/tot)+"%%";
  $("progBar").setAttribute("aria-valuenow", n);
  $("progTxt").textContent = n+" / "+tot+" étapes validées";
  Object.entries(parPanneau).forEach(([p,ok])=>{
    const d=$("done-"+p); if(d) d.textContent = ok ? " ✓" : "";
  });
  return faits;
}

/* ══════ Bandeau « ce qu'il y a à faire ici » (règle n°30) ══════ */
const TACHES = %(taches)s;
function majBandeau(){
  const actif=document.querySelector(".seance-panel.active");
  if(!actif) return;
  const l=(TACHES[actif.id]||[]).map(([k,txt])=>
    '<li class="'+(window.__valid[k]?"faite":"")+'">'+(window.__valid[k]?"✓":"◦")+" "+txt+"</li>").join("");
  $("tachesBandeau").innerHTML='<span class="tb-titre">Dans cette étape</span><ul>'+l+"</ul>";
}

restore();
document.querySelectorAll("[data-exp]").forEach(e=>{
  if(e.value) window.__exp[e.dataset.exp] = /^(oui|j'ai)/i.test(e.value);
});
majProgres(); majBandeau();
</script>
@@LOUPE@@
</body>
</html>
"""

# ══════════════════════════════════════════════════════════════════════════
# 10. Assemblage
# ══════════════════════════════════════════════════════════════════════════
# Une page PAR NIVEAU, engendrée depuis cette même source : elles ne peuvent pas
# diverger. Chacune s'ouvre par son rappel spiralaire (règle d'or n°87) et ne
# montre QUE son parcours — choisir soi-même son niveau était une charge mentale
# gratuite, et faisait voir à l'élève le travail des autres.
# Depuis la règle d'or n°304 (21/09/2026), ce bloc ne dit jamais ce que l'élève a fait :
# il nomme ce qui devrait être en place, avec son code, et un lien pour le reprendre.

RAPPEL = {
    "5e": """
<section class="card rappel-spiralaire" aria-labelledby="rap-t">
  <h2 id="rap-t">&#128260; Avant de commencer&nbsp;: ce que je vérifie</h2>
  <p class="verif-consigne">Pour toi, sans note&nbsp;: coche ce qui est déjà en place. Sous chaque ligne, un lien pour le reprendre si tu n'en es pas sûr·e.</p>
  <ul class="verif">
    <li>
      <div class="ligne"><input type="checkbox" id="ouv_1"><label for="ouv_1">Je sais dire, d'une étape d'une fiche de fabrication, si elle est terminée ou non. <span class="code-verif">cycle 3</span></label></div>
      <p class="rattrapage">→ pas encore sûr·e ? <a href="Synthèses/synthese_eleve_C7.1_planification.html#les-mots">relis « Quels sont les trois mots du programme ? » dans la synthèse de l'atelier</a></p>
    </li>
    <li>
      <div class="ligne"><input type="checkbox" id="ouv_2"><label for="ouv_2">Je sais dire, de deux étapes, laquelle doit être finie avant que l'autre commence. <span class="code-verif">cycle 3</span></label></div>
      <p class="rattrapage">→ pas encore sûr·e ? <a href="Synthèses/synthese_eleve_C7.1_planification.html#les-mots">relis « Quels sont les trois mots du programme ? » dans la synthèse de l'atelier</a></p>
    </li>
  </ul>
  <p class="change"><b>Dans cet atelier&nbsp;:</b> on regarde la liste d'étapes elle-même. Pas pour fabriquer&nbsp;: pour comprendre <b>pourquoi</b> certaines doivent attendre, et pourquoi d'autres peuvent avancer en même temps.</p>
  <p class="filet">Un planning, ça ne te dit rien&nbsp;? Parfait&nbsp;: c'est exactement ce qu'on va apprendre à lire.</p>
</section>
""",
    "4e": """
<section class="card rappel-spiralaire" aria-labelledby="rap-t">
  <h2 id="rap-t">&#128260; Avant de commencer&nbsp;: ce que je vérifie</h2>
  <p class="verif-consigne">Pour toi, sans note&nbsp;: coche ce qui est déjà en place. Sous chaque ligne, un lien pour le reprendre si tu n'en es pas sûr·e.</p>
  <ul class="verif">
    <li>
      <div class="ligne"><input type="checkbox" id="ouv_1"><label for="ouv_1">Je sais ce que sont une tâche, une durée et une contrainte entre tâches. <span class="code-verif">5e_C7.1</span></label></div>
      <p class="rattrapage">→ pas encore sûr·e ? <a href="Synthèses/synthese_eleve_C7.1_planification.html#les-mots">relis « Quels sont les trois mots du programme ? » dans la synthèse de l'atelier</a></p>
    </li>
    <li>
      <div class="ligne"><input type="checkbox" id="ouv_2"><label for="ouv_2">Je sais repérer la tâche du jour sur un planning, et dire ce qu'un retard décale. <span class="code-verif">5e_C7.1</span></label></div>
      <p class="rattrapage">→ pas encore sûr·e ? <a href="Synthèses/synthese_eleve_C7.1_planification.html#marge">relis « Qu'est-ce qu'une marge, et que décale un retard ? » dans la synthèse de l'atelier</a></p>
    </li>
  </ul>
  <p class="change"><b>Dans cet atelier&nbsp;:</b> personne ne te donne le planning. Tu reçois la <b>liste des tâches</b>, en vrac, et c'est <b>toi</b> qui décides laquelle vient avant laquelle. Le logiciel te dit ensuite si ton ordre tient debout.</p>
  <p class="filet">À garder pour tout l'atelier&nbsp;: un planning, ce sont des tâches, chacune avec une durée, et des flèches qui disent qui attend qui.</p>
</section>
""",
    "3e": """
<section class="card rappel-spiralaire" aria-labelledby="rap-t">
  <h2 id="rap-t">&#128260; Avant de commencer&nbsp;: ce que je vérifie</h2>
  <p class="verif-consigne">Pour toi, sans note&nbsp;: coche ce qui est déjà en place. Sous chaque ligne, un lien pour le reprendre si tu n'en es pas sûr·e.</p>
  <ul class="verif">
    <li>
      <div class="ligne"><input type="checkbox" id="ouv_1"><label for="ouv_1">Je sais ranger des tâches données dans l'ordre et tracer les flèches qui disent qui attend qui. <span class="code-verif">4e_C7.1</span></label></div>
      <p class="rattrapage">→ pas encore sûr·e ? <a href="Synthèses/synthese_eleve_C7.1_planification.html#methode">relis « Comment construire le planning, geste après geste ? » dans la synthèse de l'atelier</a></p>
    </li>
    <li>
      <div class="ligne"><input type="checkbox" id="ouv_2"><label for="ouv_2">Je sais trouver les tâches qui peuvent avancer en même temps. <span class="code-verif">4e_C7.1</span></label></div>
      <p class="rattrapage">→ pas encore sûr·e ? <a href="Synthèses/synthese_eleve_C7.1_planification.html#en-meme-temps">relis « Pourquoi un projet dure-t-il moins que la somme de ses tâches ? » dans la synthèse de l'atelier</a></p>
    </li>
  </ul>
  <p class="change"><b>Dans cet atelier&nbsp;:</b> la liste n'existe pas. C'est toi qui <b>découpes</b> le projet en tâches, qui <b>estimes</b> chaque durée, et qui réponds à la seule question qui compte pour un client&nbsp;: <b>ce sera prêt quand&nbsp;?</b></p>
  <p class="filet">À garder en tête&nbsp;: une tâche a une durée&nbsp;; une flèche dit qu'une tâche doit finir avant qu'une autre commence&nbsp;; la plus longue chaîne de flèches décide de la date de fin.</p>
</section>
""",
}

PROJET_DE = {"5e": "indicateur-rangement-hall", "4e": "jardin-connecte-brooklyn",
             "3e": "capteur-confort-ny"}


def figure_gantt(niv, p):
    """Le planning complet, dans la correction — parce qu'une correction de
    planning qui n'est que du texte laisse l'élève sans point de comparaison :
    il a sous les yeux des barres, on lui répond en paragraphes.

    Le dessin est engendré par `gantt_premium.py` depuis le même CSV que le
    corrigé : il ne peut pas contredire les nombres cités juste au-dessus.
    """
    chemin = " → ".join(p["chemin"])
    libres = sorted((k for k, m in p["marges"].items() if m > 0),
                    key=lambda k: -p["marges"][k])
    exemple = libres[0]
    return """
  <figure class="gantt">
    <img src="Images/gantt_%(f)s.svg" alt="Diagramme de planification du projet.
      Une ligne par tâche, une colonne par séance. Les tâches %(chemin_txt)s sont
      dessinées en barres pleines colorées : ce sont celles du chemin le plus long,
      elles n'ont aucune marge. Les autres sont en barres sombres, chacune posée dans
      un rectangle en pointillés qui va de sa date au plus tôt à sa date au plus tard,
      avec une barre fantôme montrant où elle pourrait être placée au plus tard, et sa
      marge écrite à droite. Des flèches relient chaque tâche à celles qui l'attendent.
      Le projet tient en %(total)s séances.">
    <figcaption><b>Voilà ton planning, une fois juste.</b> Compare-le au tien —
    ce ne sont pas les mêmes couleurs par hasard.</figcaption>
  </figure>
  <div class="retenir"><p><b>Trois choses à savoir lire là-dessus.</b></p>
  <p><b>1.</b> Les barres pleines colorées forment le chemin le plus long
  (%(chemin_txt)s)&nbsp;: elles n'ont <b>aucun jeu</b>, une séance de retard sur l'une
  d'elles est une séance de retard sur tout le projet.</p>
  <p><b>2.</b> Les autres ont du jeu, et le <b>rectangle en pointillés</b> le montre&nbsp;:
  la tâche <b>%(ex)s</b> aurait pu être placée <b>n'importe où dans son rectangle</b>
  sans rien retarder — la barre pâle indique sa position la plus tardive possible.</p>
  <p><b>3.</b> Ce chemin <b>peut changer</b>. Allonge une tâche à marge jusqu'à remplir
  son rectangle&nbsp;: elle devient critique, et une autre cesse de l'être. Le chemin
  le plus long n'est pas gravé dans le projet, il dépend des durées.</p></div>
""" % {"f": PROJET_DE[niv], "chemin_txt": chemin, "total": p["duree_totale"],
       "ex": exemple}


def bonus(niv, p):
    """Trois défis, chacun avec SON corrigé replié (règle d'or n°86).

    Aucun nombre n'est tapé ici : la durée du projet, le chemin le plus long et
    les marges sont relus dans le corrigé calculé (règle n°71). Le bonus vise
    l'élève qui travaille seul et qui ne lèvera pas la main — lui refuser la
    réponse revient à punir la curiosité.
    """
    total = p["duree_totale"]
    chemin = " → ".join(p["chemin"])
    libres = sorted(k for k, m in p["marges"].items() if m > 0)
    if not libres:
        raise SystemExit("Aucune tâche à marge dans %s : le défi 2 n'aurait pas de sens." % niv)
    t = libres[0]
    marge_t, lib_t = p["marges"][t], p["libelle"][t]
    marge_max = max(p["marges"].values())
    lieu = {"5e": "le hall", "4e": "la cour", "3e": "la salle 214"}[niv]
    # La tâche qui se fait SUR PLACE est la dernière avant le jalon (installer, tester une
    # semaine dans la cour, mesurer trois jours dans la salle) — pas le jalon lui-même.
    sur_place = p["chemin"][-2]
    if p["nature"][sur_place] == "jalon" or p["nature"][p["chemin"][-1]] != "jalon":
        raise SystemExit("Défi 1 (%s) : le chemin ne finit plus par « tâche sur place → jalon »." % niv)

    return """
<section class="card bonus">
  <h2>&#127873; Bonus (facultatif — hors parcours obligatoire)</h2>
  <p class="saved-note">Ces défis ne sont pas notés et ne comptent pas dans ta progression.
  Chacun a sa correction, repliée&nbsp;: cherche d'abord, ouvre ensuite.</p>

  <div class="defi">
    <h3>Défi 1 — la tâche à laquelle personne n'a pensé</h3>
    <p>Ajoute au projet une tâche oubliée&nbsp;: <b>« demander l'autorisation d'installer dans
    %(lieu)s »</b>, une séance. Où la places-tu&nbsp;? Qu'attend-elle&nbsp;? Et le projet
    finit-il plus tard&nbsp;?</p>
    <details class="corrige-bonus"><summary>Voir la correction</summary>
      <p>Elle <b>n'attend rien</b>&nbsp;: on peut la faire dès la première séance. En revanche
      <b>%(sur_place)s (%(lib_sur_place)s) ne peut pas commencer sans elle</b>&nbsp;: c'est la
      tâche qui se fait dans %(lieu)s. C'est une contrainte d'antériorité vers la fin, pas vers
      le début.</p>
      <p>Le projet <b>ne finit pas plus tard</b>. Elle dure 1 séance et dispose de tout
      l'intervalle jusqu'au début de %(sur_place)s&nbsp;: elle a énormément de marge, donc elle
      n'entre pas sur le chemin le plus long, qui reste <b>%(chemin)s</b> et
      <b>%(total)s séances</b>.</p>
      <p class="pourquoi">Ce qu'il fallait repérer&nbsp;: une tâche ajoutée n'allonge le projet
      que si elle se place <b>sur</b> le chemin le plus long. Ajouter du travail et allonger le
      projet sont deux choses différentes — c'est contre-intuitif, et c'est tout l'intérêt du
      défi. L'erreur naturelle est de répondre « une tâche de plus, donc une séance de plus ».</p>
    </details>
  </div>

  <div class="defi">
    <h3>Défi 2 — le professeur est absent une semaine</h3>
    <p>Une séance saute au milieu du projet. <b>Toutes</b> les tâches reculent-elles
    d'autant&nbsp;? Explique avec le vocabulaire de l'atelier.</p>
    <details class="corrige-bonus"><summary>Voir la correction</summary>
      <p><b>Non.</b> Il faut regarder <b>où</b> tombe la semaine perdue.</p>
      <p>Si elle touche une tâche du chemin le plus long (%(chemin)s), tout recule d'une séance
      et le projet passe de %(total)s à %(total_plus)s séances&nbsp;: ces tâches n'ont
      <b>aucune marge</b>.</p>
      <p>Si elle ne touche qu'une tâche à marge — par exemple <b>%(t)s, %(lib_t)s</b>, qui a
      <b>%(marge_t)s de marge</b> — la tâche décale, mais <b>la date de fin ne
      bouge pas</b>. La marge est faite pour ça&nbsp;: c'est du jeu, et le jeu s'use.</p>
      <p class="pourquoi">Ce qu'il fallait repérer&nbsp;: la plus grande marge du projet est de
      <b>%(marge_max)s</b>. Un retard plus long que ça finit toujours par se voir sur
      la date de fin, même hors du chemin le plus long.</p>
    </details>
  </div>

  <div class="defi">
    <h3>Défi 3 — une contrainte dans un vrai chantier</h3>
    <p>Cherche le plan de construction d'un pont ou d'une tour, à New York ou ailleurs, et
    trouve une tâche qui a <b>manifestement dû attendre</b> une autre. Écris la contrainte
    comme on l'a écrite ici.</p>
    <details class="corrige-bonus"><summary>Voir la correction</summary>
      <p>Il n'y a pas une seule bonne réponse, mais il y a une <b>bonne forme</b>. Exemple sur
      un pont&nbsp;: <i>« Couler le tablier »</i> attend <i>« Couler les piles »</i>. Écrit
      comme dans l'atelier&nbsp;: <b>Couler le tablier — antériorité&nbsp;: Couler les piles —
      relation fin-début</b>.</p>
      <p>Sur une tour&nbsp;: <i>« Poser les façades vitrées »</i> attend <i>« Monter la
      structure de l'étage »</i>. Et une tâche qui n'attend pas&nbsp;: <i>« Fabriquer les
      vitrages en usine »</i> peut avancer <b>en même temps</b> que la structure monte.</p>
      <p class="pourquoi">Ta réponse est juste si elle dit trois choses&nbsp;: quelle tâche
      attend, laquelle elle attend, et <b>pourquoi physiquement</b> elle ne peut pas commencer
      avant. Si tu ne trouves pas le « pourquoi physiquement », c'est peut-être qu'il n'y a pas
      de vraie contrainte — juste une habitude d'organisation.</p>
    </details>
  </div>
</section>
""" % {"lieu": lieu, "chemin": chemin, "total": total, "total_plus": total + 1,
       "sur_place": sur_place, "lib_sur_place": p["libelle"][sur_place][0].lower() + p["libelle"][sur_place][1:],
       "t": t, "lib_t": lib_t, "marge_t": seances(marge_t), "marge_max": seances(marge_max)}


RETOUR = {
    "5e": "../5e/5e_C7.1/sequence_5e_C7_mini-projet-objet.html",
    "4e": "../4e/4e_C7.1/sequence_4e_C7_jardin-conception.html",
    "3e": "../3e/3e_C7.1/sequence_3e_C7_capteur-confort-ny.html",
}

NIVEAUX = {
    "5e": {"panel": "p5", "corps": P5_HTML, "verbe": "Suivre", "projet": P5,
           "groupes": ["0", "1", "2", "5"], "onglet": "5e<br>Suivre",
           "titre_ong": "Le parcours de 5e : suivre un planning qu'on te donne."},
    "4e": {"panel": "p4", "corps": P4_HTML, "verbe": "Organiser", "projet": P4,
           "groupes": ["0", "1", "3", "5"], "onglet": "4e<br>Organiser",
           "titre_ong": "Le parcours de 4e : organiser des tâches qu'on te liste."},
    "3e": {"panel": "p3", "corps": P3_HTML, "verbe": "Élaborer", "projet": P3,
           "groupes": ["0", "1", "4", "5"], "onglet": "3e<br>Élaborer",
           "titre_ong": "Le parcours de 3e : élaborer le processus de bout en bout."},
}

TACHES_TOUTES = {
    "pm": [["0", "répondre au billet d'entrée"],
           ["1", "découper les bandes, puis écrire trois tâches et un jalon"]],
    "p5": [["2", "répondre aux quatre situations, puis écrire le point d'avancement"]],
    "p4": [["3", "poser les contraintes et les dates au plus tôt, puis écrire les deux tâches parallèles"]],
    "p3": [["4", "trouver la durée, le chemin le plus long, puis l'écrire sur ton projet"]],
    "gp": [["5", "suivre les cinq écrans, manipuler, puis répondre aux cinq repères"]],
}

# Ancres exactes dans les gabarits communs — si l'une disparaît, on s'arrête net
# plutôt que d'écrire une page silencieusement fausse (règle n°71, même esprit).
ANCRE_BADGE = ('<span class="badge niveau" title="Cet atelier sert aux trois niveaux du cycle 4, '
               'avec un parcours différent pour chacun.">5e &middot; 4e &middot; 3e</span>')
ANCRE_ONGLETS_DEB = '<div class="seance-tabs" role="tablist" id="seances"'
ANCRE_ONGLETS_FIN = '</div>\n<div id="tachesBandeau"'


def barre_onglets(niv):
    n = NIVEAUX[niv]
    return (
        '<div class="seance-tabs" role="tablist" id="seances" aria-label="Étapes de l\'atelier">\n'
        '  <button class="seance-tab active" role="tab" aria-selected="true" data-panel="pm" '
        'id="tab-pm">Étape 1<br>Les mots<span class="done" id="done-pm"></span></button>\n'
        '  <button class="seance-tab" role="tab" aria-selected="false" data-panel="%(p)s" '
        'id="tab-%(p)s" title="%(t)s">%(o)s<span class="done" id="done-%(p)s"></span></button>\n'
        '  <button class="seance-tab" role="tab" aria-selected="false" data-panel="gp" '
        'id="tab-gp">Le logiciel<br>Pas à pas<span class="done" id="done-gp"></span></button>\n'
        % {"p": n["panel"], "o": n["onglet"], "t": n["titre_ong"]})


ETAPE_SUIVANTE = {"5e": "5e — Suivre", "4e": "4e — Organiser", "3e": "3e — Élaborer"}
TACHE_A1 = {"5e": "coller les bandes du planning, puis y lire trois dates",
            "4e": "découper les bandes, trouver ce que chaque tâche attend, puis écrire trois tâches et le jalon",
            "3e": "écrire ta liste de tâches, découper les bandes, puis recopier trois tâches et ton jalon"}
GROUPE_A1 = {"5e": ["a1_5_1", "a1_5_2", "a1_5_3"]}


def page(niv):
    n = NIVEAUX[niv]

    tete = (TETE % {"css": CSS, "sup": STYLE_SUP + IMPRESSION[niv], "niv": niv,
                    "retour": RETOUR[niv]}).replace(ANCRE_BADGE,
                        '<span class="badge niveau" title="Cette page est le parcours de %s. '
                        'Les autres niveaux ont la leur.">%s</span>' % (niv, niv))
    if ANCRE_BADGE in tete:
        raise SystemExit("Le badge de niveau n'a pas été remplacé dans TETE — arrêt.")

    d = HAUT.index(ANCRE_ONGLETS_DEB)
    f = HAUT.index(ANCRE_ONGLETS_FIN, d)
    haut = HAUT[:d] + barre_onglets(niv) + HAUT[f:]
    # BD de situation (lot 20) : ancrage Brooklyn propre au niveau, source pérenne.
    bd_situation = {
        '5e': '  <figure id="b20-planification-bd" style="max-width:760px;margin:14px auto">\n    <img src="Images/planification_hall_brooklyn_bd_5e.jpg" width="1536" height="1024" alt="Dans le hall fictif d’une école de Brooklyn, trois élèves et leur enseignante examinent un indicateur de rangement et un support non assemblé. Le matériel reste séparé sur la table." loading="lazy" decoding="async">\n    <figcaption>Le groupe a préparé l’indicateur de rangement du hall, mais son support n’est pas encore prêt à être posé. <em>Scène fictive, BD générée avec IA ; décor inspiré de Brooklyn. Elle ne représente ni une photographie, ni un prototype de référence.</em> <a href="Images/planification_hall_brooklyn_bd_5e.jpg" target="_blank" rel="noopener">Agrandir l’illustration</a>.</figcaption>\n  </figure>\n',
        '4e': '  <figure id="b20-planification-bd" style="max-width:760px;margin:14px auto">\n    <img src="Images/planification_jardin_brooklyn_bd_4e.jpg" width="1536" height="1024" alt="Trois élèves et leur enseignante examinent une petite sonde, un coffret et un support encore séparés, à une table sèche dans le jardin fictif d’une école de Brooklyn." loading="lazy" decoding="async">\n    <figcaption>Le groupe examine le matériel du jardin ; le support et le coffret ne sont pas encore assemblés. <em>Scène fictive, BD générée avec IA ; décor inspiré de Brooklyn. Elle ne représente ni une photographie, ni un prototype de référence.</em> <a href="Images/planification_jardin_brooklyn_bd_4e.jpg" target="_blank" rel="noopener">Agrandir l’illustration</a>.</figcaption>\n  </figure>\n',
        '3e': '  <figure id="b20-planification-bd" style="max-width:760px;margin:14px auto">\n    <img src="Images/planification_confort_brooklyn_bd_3e.jpg" width="1536" height="1024" alt="Trois élèves et leur enseignante examinent un capteur de confort à afficheur éteint et un support séparé, dans une salle de technologie fictive de Brooklyn." loading="lazy" decoding="async">\n    <figcaption>Le groupe échange autour du capteur de confort, encore séparé de son support. <em>Scène fictive, BD générée avec IA ; décor inspiré de Brooklyn. Elle ne représente ni une photographie, ni un prototype de référence.</em> <a href="Images/planification_confort_brooklyn_bd_3e.jpg" target="_blank" rel="noopener">Agrandir l’illustration</a>.</figcaption>\n  </figure>\n',
    }
    ancre_bd = "  <h3>&#10067; La question de l'atelier</h3>"
    if haut.count(ancre_bd) != 1:
        raise SystemExit("Ancre unique de la situation BD absente dans le parcours %s." % niv)
    haut = haut.replace(ancre_bd, bd_situation[niv] + ancre_bd, 1)
    haut = RAPPEL[niv] + haut          # le rappel ouvre la page (règle n°87)

    taches = {k: v for k, v in TACHES_TOUTES.items() if k in ("pm", "gp", n["panel"])}
    taches["pm"] = [taches["pm"][0], ["1", TACHE_A1[niv]]]
    groupes = {k: GROUPES[k] for k in n["groupes"] if k in GROUPES}
    if niv in GROUPE_A1:
        groupes["1"] = GROUPE_A1[niv]
    panneau = {k: v for k, v in
               {"0": "pm", "1": "pm", "2": "p5", "3": "p4", "4": "p3", "5": "gp"}.items()
               if v in ("pm", "gp", n["panel"])}
    script = SCRIPT_T % {"att": json.dumps(ATTENDU, ensure_ascii=False),
                         "grp": json.dumps(groupes, ensure_ascii=False),
                         "taches": json.dumps(taches, ensure_ascii=False),
                         "panneau": json.dumps(panneau, ensure_ascii=False)}

    bas = BAS_T % {"verbe": n["verbe"], "pos": POS, "bonus": bonus(niv, n["projet"]), "licence": MENTION_LICENCE}
    corps = n["corps"].replace("<!--GANTT-->", figure_gantt(niv, n["projet"]))
    if "<!--GANTT-->" in corps:
        raise SystemExit("Marqueur GANTT non remplacé dans le parcours %s." % niv)

    # Règle n°101 : l'étape « Les mots », commune aux trois niveaux, mène au parcours du niveau.
    pm_niv = PM.replace("<!--ACT1-->", act1(niv))
    if "<!--ACT1-->" in pm_niv or 'id="exp_bandes"' not in pm_niv:
        raise SystemExit("L'activité 1 du parcours %s n'a pas été posée — arrêt." % niv)
    fin_pm = pm_niv.rindex("</div>")
    pm = (pm_niv[:fin_pm] + '<p class="page-suivante"><button class="btn vers-seance" data-vers="%s" '
          'type="button">%s ›</button></p>\n' % (n["panel"], ETAPE_SUIVANTE[niv]) + pm_niv[fin_pm:])
    resultat = tete + haut + pm + corps + GP_HTML + bas + script
    # Le mode Mission doit retrouver la réponse des menus intermédiaires.
    # Les valeurs restent issues de la même table qui évalue la page.
    def mission_menu(m):
        ident = m[1]
        local = (ident in {"be_1", "be_2", "a1_5_1", "a1_5_2", "p4_fin"}
                 or re.fullmatch(r"(?:gp_[1-5]|p5_[1-4]|p4_[1-3]|p4a_[B-I]|p4d_[B-H])", ident))
        if not local or ident not in ATTENDU:
            return m[0]
        return m[0] + ' data-bonne="' + html.escape(ATTENDU[ident], quote=True) + '"'
    resultat = re.sub(r'<select id="([^"]+)"', mission_menu, resultat)
    # La loupe est posée ICI, après toute mise en forme « % » : le bloc contient
    # des « % » (max-width:100%) que l'opérateur de formatage prendrait pour des
    # jetons. Une seule source, importée, jamais recopiée (règle n°92).
    resultat = resultat.replace("@@LOUPE@@", _loupe().replace("</style>", N303 + "</style>", 1))
    if "@@LOUPE@@" in resultat or "loupe-images-v2" not in resultat:
        raise SystemExit("Règle n°92 : l'agrandisseur d'images n'a pas été posé "
                         "dans le parcours %s — arrêt avant écriture." % niv)
    resultat = _replier(resultat)
    if 'class="referentiel-replie"' not in resultat:
        raise SystemExit("n°298 amendée : le dépliant du référentiel n'a pas été posé "
                         "dans le parcours %s — arrêt avant écriture." % niv)
    resultat, debut_onglets = _onglets(resultat)
    resultat, debut_retrait = _retrait(resultat)
    if 'data-check' in resultat and debut_retrait not in resultat:
        raise SystemExit("n°340 : une réponse changée ne retirerait pas la validation dans le parcours %s "
                         "— arrêt avant écriture." % niv)
    if 'role="tab"' in resultat and debut_onglets not in resultat:
        raise SystemExit("n°326 : les onglets du parcours %s ne se parcourent pas au clavier "
                         "— arrêt avant écriture." % niv)
    for _nom in ("onglets_seance", "entete_telephone"):
        _mod = _outil(_nom)
        resultat = _mod.poser(resultat)
        if 'class="seance-tab' in resultat and _mod.DEBUT not in resultat:
            raise SystemExit("%s n'a pas été posé dans le parcours %s — arrêt avant écriture." % (_nom, niv))
    return resultat


# règle d'or n°384 (le site se garde hors ligne) : le bloc « réseau », posé ici comme dans `atelier-cao/_generation/build_tp.py` —
# sans lui, une régénération effaçait le bloc posé par `_outils/hors_ligne/poser.py` (constaté le 11/12/2026, verif_chaine)
_hl = next(d / "_outils" / "hors_ligne" / "poser.py" for d in pathlib.Path(__file__).resolve().parents if (d / "_outils" / "hors_ligne" / "poser.py").is_file())
_spec_hl = _iu.spec_from_file_location("hors_ligne_poser", _hl)
HORS_LIGNE = _iu.module_from_spec(_spec_hl); _spec_hl.loader.exec_module(HORS_LIGNE)
# la bulle des compétences (n°388, n°390, 11/12/2026) : le code porte son niveau (« 3e_C7.1 », plus « C7.1 » seul) et
# s'ouvre en toutes lettres au doigt comme à la souris ; posée ici, une régénération la garde (n°283)
import intituler_codes
_spec_ib = _iu.spec_from_file_location("poser_infobulle", _hl.parent.parent / "infobulle_competences" / "poser.py")
INFOBULLE = _iu.module_from_spec(_spec_ib); _spec_ib.loader.exec_module(INFOBULLE)
# la voix des consignes (n°379, #1373 du 20/12/2026), source unique `_outils/voix_consignes/` : posée en dernier — sans
# elle, une régénération effaçait les boutons 🔊 et le lecteur (audit du 20/12/2026 : 28 fichiers de dérive)
_spec_vx = _iu.spec_from_file_location("voix_poser", _hl.parent.parent / "voix_consignes" / "poser.py")
VOIX = _iu.module_from_spec(_spec_vx); _spec_vx.loader.exec_module(VOIX)

for _niv in ("5e", "4e", "3e"):
    _s = D / ("atelier_%s_C7.1_planification_taches.html" % _niv)
    _p = INFOBULLE.poser(intituler_codes.poser_texte(infobuller(page(_niv))))   # infobulles des sigles (n°283), bulles des codes (n°388)
    _p = LISIBILITE.poser_page(MODE_MISSION.poser(_p), _s)                       # puis le mode mission
    _p = HORS_LIGNE.poser(_p, HORS_LIGNE.racine_de(_s))
    _s.write_text(VOIX.poser(_p, str(_s))[0], encoding="utf-8")   # n°379, chaque consigne s'écoute (20/12/2026)
    print("écrit : %s (%d o)" % (_s.name, _s.stat().st_size))
