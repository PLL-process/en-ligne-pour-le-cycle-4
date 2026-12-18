# -*- coding: utf-8 -*-
"""pages.py — les pages tirées du catalogue : la carte des compétences et le tableau de bord qualité.

NÉ LE 11/12/2026 — audit Copilot « backlog technique », EPIC-02 « Cartographie des compétences » (visualisation des
compétences, navigation directe vers les ressources, vue couverture du programme) et EPIC-03 « Dashboard qualité »
(ressources par compétence, ressources orphelines, ressources à mettre à jour). Pascal : « tout devra être fait ».

`make_index.py` l'appelle après le catalogue (`construire.py`). Deux pages ENGENDRÉES, à la racine du site :
  competences.html              la carte : les 114 repères en tuiles, thème → compétence → niveau ; une tuile ouvre la
                                fiche du repère (ce qu'il demande, ses ressources) ; la couverture du programme en tête ;
  tableau-de-bord-qualite.html  pour l'enseignant : ressources par compétence et par niveau, repères les moins outillés,
                                pages orphelines (n°272), ressources à mettre à jour (héritées n°12, preuves manquantes de
                                la matrice, séquences sans lexique, pages sans licence n°321 ou sans bloc hors ligne n°384).

Les chiffres sont COMPTÉS dans le dépôt à chaque génération de l'index, jamais saisis : la page dit d'où vient chacun.
Déterministe (aucune date, ordre stable), comme le catalogue. Banc : python3 _outils/catalogue/banc_pages.py
"""
import csv
import html
import importlib.util
import json
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))
DEPOT = os.path.dirname(os.path.dirname(ICI))
CARTE = "competences.html"
TABLEAU = "tableau-de-bord-qualite.html"
PARCOURS = "parcours-revision.html"

NIVEAUX = ["5e", "4e", "3e"]
NIVEAU_COULEUR = {"5e": "#8fd18f", "4e": "#7db3f0", "3e": "#f0a878"}
THEME_EMOJI = {1: "🔍", 2: "⚙️", 3: "🛠️"}
THEME_COULEUR = {1: "#61dafb", 2: "#ffb454", 3: "#81fba1"}
# Les statuts de la matrice, leur pastille et leur couleur : celles de l'index (make_index.py, STATUT_PUCE), pour
# qu'une couleur dise la même chose partout (n°381).
STATUTS = [
    ("COMPLET ET VALIDABLE", "✅", "#81fba1", "complet", "complets"),
    ("COUVERT PAR UNE SÉQUENCE MUTUALISÉE", "🔗", "#61dafb", "mutualisé", "mutualisés"),
    ("PARTIEL", "🟡", "#ffd66b", "partiel", "partiels"),
    ("EXISTANT À AMÉLIORER", "🔧", "#ffb454", "à actualiser", "à actualiser"),
    ("À VÉRIFIER PAR L’ENSEIGNANT", "🔍", "#c68ef2", "à vérifier", "à vérifier"),
    ("À CORRIGER", "⚠️", "#ff7b88", "à corriger", "à corriger"),
    ("À CRÉER", "⬜", "#7f9bd0", "à créer", "à créer"),
]
STATUT = {s[0]: s for s in STATUTS}
TYPES_ENSEIGNANT = {"Synthèse professeur", "Fiche pédagogique", "Repère enseignant"}
ORDRE_TYPES = ["Séquence", "Séquence mutualisée", "QCM", "Synthèse élève", "Entraînement", "Travaux pratiques",
               "Activité", "Évaluation", "EPI", "Jeu de données", "Classeur tableur", "Fichier Packet Tracer",
               "Fichier draw.io", "Ressource", "Synthèse professeur", "Fiche pédagogique", "Repère enseignant"]
EMOJI_TYPE = {"Séquence": "📘", "Séquence mutualisée": "🔗", "QCM": "🧠", "Synthèse élève": "📌", "Entraînement": "🏋",
              "Travaux pratiques": "🔧", "Activité": "🔧", "Évaluation": "📝", "EPI": "🤝", "Jeu de données": "📊",
              "Classeur tableur": "📊", "Fichier Packet Tracer": "🖧", "Fichier draw.io": "✏️", "Ressource": "📄",
              "Synthèse professeur": "🎓", "Fiche pédagogique": "🧭", "Repère enseignant": "🧭"}

e = html.escape


def _rang_type(t):
    return ORDRE_TYPES.index(t) if t in ORDRE_TYPES else len(ORDRE_TYPES)


# ───────────────────────────────────────────────────────────────── le squelette commun
CSS_COMMUN = """
:root{--bg:#050f24;--panel:#0d2347;--panel2:#0a1b3d;--border:#274a8a;--title:#81aaff;--sub:#9bbefc;--head:#c68ef2;--text:#e4eaf5;--hl:#61dafb;--ok:#81fba1;--warn:#ffd66b;--err:#ff7b88;--btn:#1d4e89;--btn-h:#2966b1}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--text);font-family:'Poppins','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif;margin:0;padding:0 18px 60px;line-height:1.5}
a,a:where(:visited){color:#9ecbff}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--hl);outline-offset:2px;border-radius:4px}
.skip{position:absolute;left:-9999px}
.skip:focus{position:static;display:inline-block;margin:8px;padding:8px 14px;background:var(--panel);border:1px solid var(--hl);border-radius:8px;color:var(--hl)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.entete{max-width:1080px;margin:0 auto}
.outils-nav{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:16px 0 0;padding:0;list-style:none;font-size:.9em}
.outils-nav a{display:inline-flex;align-items:center;min-height:44px;padding:4px 14px;border:1px solid var(--border);border-radius:999px;background:var(--panel);text-decoration:none;color:var(--text)}
.outils-nav a[aria-current=page]{border-color:var(--hl);color:var(--hl);font-weight:700}
h1{text-align:center;color:var(--title);font-size:1.8em;margin:22px 0 4px;line-height:1.25}
.sous{text-align:center;color:var(--sub);max-width:760px;margin:0 auto 20px}
main{max-width:1080px;margin:0 auto}
.bloc{background:var(--panel);border:1px solid var(--border);border-radius:16px;padding:16px 22px;margin:0 0 24px}
.bloc>h2{margin:0 0 10px;color:var(--title);font-size:1.15em}
.note{color:var(--sub);font-size:.85em}
footer{max-width:1080px;margin:34px auto 0;text-align:center;color:#7f9bd0;font-size:.8em}
@media(max-width:680px){body{padding-left:10px;padding-right:10px}.bloc{padding:14px 12px}h1{font-size:1.45em}
.outils-nav{gap:6px}.outils-nav a{padding:4px 10px;font-size:.88em}}
@media print{body{background:#fff;color:#111}.bloc{background:#fff;border-color:#999}.outils-nav,.skip{display:none}h1,.bloc>h2{color:#274a8a}a{color:#00309e}}
/* 18/12/2026 (audit hebdomadaire) : un champ sous 16 px fait zoomer iOS au toucher (controle_tactile.py) */
@media (pointer:coarse){input,textarea,select{font-size:16px!important}}
"""

OUTILS = [("index.html", "🔎 Index et recherche"), (CARTE, "🗺️ Carte des compétences"),
          (PARCOURS, "🎯 Mon parcours de révision"), (TABLEAU, "📊 Tableau de bord (enseignant)")]
# Les pages que ce module engendre aujourd'hui (une page pas encore livrée n'est pas proposée). Une liste fixe, et non
# « le fichier existe-t-il ? » : sinon la première génération différerait de la suivante.
ENGENDREES = {"index.html", CARTE, TABLEAU, PARCOURS}


def nav_outils(page, racine):
    lis = []
    for href, libelle in OUTILS:
        if href not in ENGENDREES:
            continue
        courant = ' aria-current="page"' if href == page else ""
        lis.append(f'<li><a href="{href}"{courant}>{libelle}</a></li>')
    return f'<nav aria-label="Les outils du site"><ul class="outils-nav">{"".join(lis)}</ul></nav>'


def squelette(page, titre, description, h1, sous, corps, css, script, racine, mention_licence, tete=""):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(description)}">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0d2347">
<link rel="manifest" href="manifeste.webmanifest">
<link rel="icon" href="_ressources-communes/hors-ligne/icone-192.png">
<!-- FICHIER ENGENDRÉ par _outils/make_index.py (_outils/catalogue/pages.py) — ne pas l'écrire à la main. -->
<style>{CSS_COMMUN}{css}</style>{tete}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="entete">
{nav_outils(page, racine)}
<h1>{h1}</h1>
<p class="sous">{sous}</p>
</header>
<main id="contenu">
{corps}
</main>
<footer>
<p><a href="index.html">← Retour à l'index</a></p>
{mention_licence}
</footer>
{script}
</body>
</html>
"""


def _ecrire(chemin, texte):
    ancien = open(chemin, encoding="utf-8").read() if os.path.isfile(chemin) else None
    if ancien != texte:
        with open(chemin, "w", encoding="utf-8", newline="\n") as f:
            f.write(texte)


# ───────────────────────────────────────────────────────────────── données communes
def par_code(ressources):
    out = {}
    for i, r in enumerate(ressources):
        for c in r["codes"]:
            out.setdefault(c, []).append(r)
    for c in out:
        out[c].sort(key=lambda r: (_rang_type(r["type"]), r["titre"].lower()))
    return out


def lien_ressource(r, code):
    ancre = r.get("ancres", {}).get(code, "")
    return r["chemin"] + ("#" + ancre if ancre else "")


# ───────────────────────────────────────────────────────────────── EPIC-02 — la carte des compétences
CSS_CARTE = """
.couv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.couv-niv{background:var(--panel2);border:1px solid var(--border);border-radius:12px;padding:10px 14px}
.couv-niv h3{margin:0 0 6px;font-size:1em}
.barre{display:flex;height:14px;border-radius:999px;overflow:hidden;background:#13284f;gap:2px}
.barre span{display:block;height:100%}
.couv-leg{list-style:none;margin:8px 0 0;padding:0;font-size:.85em}
.couv-leg li{margin:2px 0}
.filtre-niv{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 6px}
.filtre-niv button{min-height:44px;min-width:56px;padding:4px 14px;border-radius:999px;border:1px solid var(--border);background:var(--btn);color:var(--text);font:inherit;cursor:pointer}
.filtre-niv button[aria-pressed=true]{background:var(--hl);color:#06203a;font-weight:700;border-color:var(--hl)}
.legende{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:.85em;color:var(--sub);margin:4px 0 0}
.theme-carte{border-radius:16px;margin:0 0 24px;background:var(--panel);border:1px solid var(--border);overflow:hidden}
.theme-carte>h2{margin:0;padding:14px 22px;font-size:1.08em;border-bottom:1px solid var(--border)}
.comp-ligne{display:grid;grid-template-columns:minmax(220px,1.1fr) repeat(3,minmax(0,1fr));gap:12px;padding:12px 22px;border-bottom:1px solid rgba(39,74,138,.5);align-items:start}
.comp-ligne:last-child{border-bottom:none}
.comp-titre{font-size:.9em}
.comp-titre b{color:var(--head);margin-right:6px}
.niv-cellule{min-width:0}
.comp-entetes{padding-top:8px;padding-bottom:8px;font-size:.85em;font-weight:700}
.comp-entetes p{margin:0}
.fiche h4:focus{outline:none}
.niv-cellule h3{display:none;margin:0 0 4px;font-size:.82em}
.tuiles{display:flex;flex-wrap:wrap;gap:6px}
.tuile{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;min-width:58px;min-height:48px;padding:3px 6px;border-radius:10px;border:2px solid var(--c,#7f9bd0);background:var(--panel2);color:var(--text);text-decoration:none;font-size:.82em;line-height:1.2}
.tuile b{font-size:1.05em}
.tuile:hover{background:#163463}
.tuile[aria-expanded=true]{background:var(--c);color:#06203a}
.fiches{grid-column:1/-1}
.fiche{background:var(--panel2);border:1px solid var(--hl);border-radius:12px;padding:12px 16px;margin:4px 0}
.js .fiche{display:none}
.js .fiche.ouverte{display:block}
.fiche h4{margin:0 0 4px;display:flex;flex-wrap:wrap;gap:8px;align-items:baseline;font-size:1em}
.fiche .cc{font-weight:700;padding:1px 9px;border-radius:999px;background:rgba(39,74,138,.45)}
.fiche .form{margin:4px 0;font-weight:600}
.fiche .meta{margin:2px 0 8px;color:var(--sub);font-size:.85em}
.fiche ul{margin:4px 0 8px;padding-left:0;list-style:none}
.fiche li{margin:4px 0;overflow-wrap:anywhere}
.fiche details summary{cursor:pointer;color:var(--sub);font-size:.9em;min-height:32px}
.fiche .fiche-liens{font-size:.85em;margin:6px 0 0}
.fiche .fermer{float:right;min-height:36px;padding:2px 12px;border-radius:10px;border:1px solid var(--border);background:var(--btn);color:var(--text);font:inherit;cursor:pointer}
main[data-niveau="5e"] .niv-4e,main[data-niveau="5e"] .niv-3e,
main[data-niveau="4e"] .niv-5e,main[data-niveau="4e"] .niv-3e,
main[data-niveau="3e"] .niv-5e,main[data-niveau="3e"] .niv-4e{display:none!important}
main[data-niveau] .comp-ligne{grid-template-columns:minmax(220px,1.1fr) minmax(0,3fr)}
@media(max-width:780px){
  .couv{grid-template-columns:1fr}
  .comp-ligne,main[data-niveau] .comp-ligne{grid-template-columns:1fr;padding:12px}
  .niv-cellule h3{display:block}
  .comp-entetes{display:none}
  .theme-carte>h2{padding:12px}
}
@media print{.js .fiche{display:block}.filtre-niv{display:none}.tuile{border-color:#666}.theme-carte,.couv-niv,.fiche{background:#fff;border-color:#999}.fiche .cc{background:#e8eef8;color:#111}}
"""

SCRIPT_CARTE = """<script>
/* La carte des compétences (audit Copilot, EPIC-02) : une tuile ouvre la fiche de son repère sous sa ligne ; le
   filtre montre un niveau. Sans JavaScript, toutes les fiches restent affichées sous leur ligne. */
(function(){
  "use strict";
  document.documentElement.classList.add("js");
  var main = document.getElementById("contenu");
  function ouvrir(id, defiler){
    var fiche = document.getElementById(id);
    if (!fiche || !fiche.classList.contains("fiche")) return false;
    var zone = fiche.parentElement, dejaOuverte = fiche.classList.contains("ouverte");
    zone.querySelectorAll(".fiche.ouverte").forEach(function(f){ f.classList.remove("ouverte"); });
    zone.parentElement.querySelectorAll(".tuile[aria-expanded=true]").forEach(function(t){ t.setAttribute("aria-expanded","false"); });
    if (dejaOuverte && defiler !== "force") return true;
    fiche.classList.add("ouverte");
    var tuile = document.querySelector('.tuile[aria-controls="' + id + '"]');
    if (tuile) tuile.setAttribute("aria-expanded","true");
    if (defiler) {
      var reduit = matchMedia("(prefers-reduced-motion: reduce)").matches;
      fiche.scrollIntoView({behavior: reduit ? "auto" : "smooth", block: "nearest"});
      var h = fiche.querySelector("h4"); if (h) { h.setAttribute("tabindex","-1"); h.focus({preventScroll:true}); }
    }
    return true;
  }
  document.addEventListener("click", function(ev){
    var t = ev.target.closest(".tuile");
    if (t) { ev.preventDefault(); ouvrir(t.getAttribute("aria-controls"), true);
      try { history.replaceState(null, "", "#" + t.getAttribute("aria-controls")); } catch (e) {} return; }
    var f = ev.target.closest(".fermer");
    if (f) { var fi = f.closest(".fiche"); fi.classList.remove("ouverte");
      var tu = document.querySelector('.tuile[aria-controls="' + fi.id + '"]');
      if (tu) { tu.setAttribute("aria-expanded","false"); tu.focus(); } }
  });
  var boutons = [].slice.call(document.querySelectorAll(".filtre-niv button"));
  var CLE = "carte-competences:niveau";
  function filtrer(n){
    boutons.forEach(function(b){ b.setAttribute("aria-pressed", b.dataset.niveau === n ? "true" : "false"); });
    if (n) main.setAttribute("data-niveau", n); else main.removeAttribute("data-niveau");
    try { localStorage.setItem(CLE, n); } catch (e) {}
  }
  boutons.forEach(function(b){ b.addEventListener("click", function(){ filtrer(b.dataset.niveau); }); });
  var memo = ""; try { memo = localStorage.getItem(CLE) || ""; } catch (e) {}
  var h = decodeURIComponent(location.hash.slice(1));
  var m = h.match(/^fiche-([345]e)_/);
  filtrer(m ? "" : memo);
  if (h) ouvrir(h, "force");
})();
</script>"""


def page_carte(ressources, comp_by_level, c_parent, theme_titles, statut_par_code):
    rc = par_code(ressources)
    # la couverture, par niveau
    couv = []
    for niv in NIVEAUX:
        codes = [f"{niv}_{c}" for comps in [comp_by_level[niv]] for liste in comps.values() for c, _t, _s in liste]
        compte = {}
        for c in codes:
            s = statut_par_code.get(c, "À CRÉER")
            compte[s] = compte.get(s, 0) + 1
        nb_res = len({r["chemin"] for c in codes for r in rc.get(c, [])})
        seg = "".join(f'<span style="width:{100 * n / len(codes):.2f}%;background:{STATUT[s][2]}"></span>'
                      for s, n in sorted(compte.items(), key=lambda kv: [x[0] for x in STATUTS].index(kv[0])))
        leg = "".join(f'<li>{STATUT[s][1]} <b>{n}</b> {STATUT[s][4] if n > 1 else STATUT[s][3]}</li>'
                      for s, n in sorted(compte.items(), key=lambda kv: [x[0] for x in STATUTS].index(kv[0])))
        couv.append(f'<div class="couv-niv"><h3 style="color:{NIVEAU_COULEUR[niv]}">{niv} — {len(codes)} repères</h3>'
                    f'<div class="barre" aria-hidden="true">{seg}</div><ul class="couv-leg">{leg}'
                    f'<li>📚 <b>{nb_res}</b> ressources qui les travaillent</li></ul></div>')
    total_couverts = sum(1 for c, s in statut_par_code.items() if s in ("COMPLET ET VALIDABLE", "COUVERT PAR UNE SÉQUENCE MUTUALISÉE"))
    bloc_couv = (f'<section class="bloc" aria-labelledby="t-couv"><h2 id="t-couv">📈 La couverture du programme</h2>'
                 f'<p class="note">{total_couverts} repères sur 114 sont couverts : ✅ par leur propre séquence, ou 🔗 par '
                 f'une séquence qu\'ils partagent avec d\'autres repères (une « séquence mutualisée »).</p>'
                 f'<div class="couv">{"".join(couv)}</div></section>')

    filtre = ('<section class="bloc" aria-labelledby="t-filtre"><h2 id="t-filtre">👀 Ce que tu veux voir</h2>'
              '<div class="filtre-niv" role="group" aria-label="Niveau affiché">'
              '<button type="button" data-niveau="" aria-pressed="true">Tous</button>'
              + "".join(f'<button type="button" data-niveau="{n}" aria-pressed="false">{n}</button>' for n in NIVEAUX)
              + '</div><p class="legende">' + " ".join(f'<span>{s[1]} {s[3]}</span>' for s in STATUTS[:2])
              + '<span>· le nombre = les ressources du site qui travaillent ce repère</span></p>'
              '<p class="note">Touche un repère (par exemple <b>C4.1</b>) : sa fiche s\'ouvre dessous, avec ce qu\'il '
              'demande et les ressources à ouvrir.</p></section>')

    themes = []
    for th in (1, 2, 3):
        lignes = []
        for cnum in sorted(c_parent, key=lambda x: int(x[1:])):
            texte, socle, t = c_parent[cnum]
            if t != th:
                continue
            cellules, fiches = [], []
            for niv in NIVEAUX:
                tuiles = []
                for code, ctexte, csocle in comp_by_level[niv][cnum]:
                    full = f"{niv}_{code}"
                    s = STATUT.get(statut_par_code.get(full, "À CRÉER"), STATUTS[-1])
                    res = rc.get(full, [])
                    eleve = [r for r in res if r["type"] not in TYPES_ENSEIGNANT]
                    prof = [r for r in res if r["type"] in TYPES_ENSEIGNANT]
                    fid = f"fiche-{full}"
                    tuiles.append(
                        f'<a class="tuile" href="#{fid}" aria-controls="{fid}" aria-expanded="false" '
                        f'style="--c:{s[2]}" title="{e(ctexte)}"><b>{code}</b><span>{s[1]} {len(res)}</span>'
                        f'<span class="sr"> — {niv}, {s[3]}, {len(res)} ressource{"s" if len(res) > 1 else ""}</span></a>')
                    li_e = "".join(f'<li>{EMOJI_TYPE.get(r["type"], "📄")} <a href="{e(lien_ressource(r, full))}">'
                                   f'{e(r["titre"])}</a></li>' for r in eleve) or \
                        '<li class="note">Aucune ressource pour l\'élève à ce jour.</li>'
                    li_p = "".join(f'<li>{EMOJI_TYPE.get(r["type"], "📄")} <a href="{e(lien_ressource(r, full))}">'
                                   f'{e(r["titre"])}</a></li>' for r in prof)
                    fiches.append(
                        f'<section class="fiche niv-{niv}" id="{fid}" aria-labelledby="{fid}-t">'
                        f'<button type="button" class="fermer">Fermer</button>'
                        f'<h4 id="{fid}-t"><span class="cc" style="color:{NIVEAU_COULEUR[niv]}">{full}</span>'
                        f'<span style="color:{s[2]}">{s[1]} {s[3]}</span></h4>'
                        f'<p class="form">{e(ctexte)}</p>'
                        f'<p class="meta">Compétence {cnum} — {e(texte)} · Socle : {e(csocle)}</p>'
                        f'<ul>{li_e}</ul>'
                        + (f'<details><summary>Pour l\'enseignant ({len(prof)})</summary><ul>{li_p}</ul></details>' if prof else "")
                        + f'<p class="fiche-liens"><a href="index.html#{full}">Voir ce repère dans l\'index</a></p>'
                        f'</section>')
                cellules.append(f'<div class="niv-cellule niv-{niv}"><h3 style="color:{NIVEAU_COULEUR[niv]}">{niv}</h3>'
                                f'<div class="tuiles">{"".join(tuiles)}</div></div>')
            lignes.append(f'<div class="comp-ligne" id="carte-{cnum}"><p class="comp-titre"><b>{cnum}</b>{e(texte)}</p>'
                          + "".join(cellules) + f'<div class="fiches">{"".join(fiches)}</div></div>')
        entetes = ('<div class="comp-ligne comp-entetes" aria-hidden="true"><p>Compétence</p>'
                   + "".join(f'<p class="niv-{n}" style="color:{NIVEAU_COULEUR[n]}">{n}</p>' for n in NIVEAUX) + '</div>')
        themes.append(f'<section class="theme-carte" aria-labelledby="t-theme-{th}">'
                      f'<h2 id="t-theme-{th}" style="color:{THEME_COULEUR[th]}">{THEME_EMOJI[th]} Thème {th} — '
                      f'{e(theme_titles[th])}</h2>{entetes}{"".join(lignes)}</section>')
    note = ('<p class="note" style="text-align:center">Les codes du type <b>5e_C4.1</b> servent à ranger les séquences du '
            'site ; ils ne viennent pas du programme officiel (BO n°9 du 29 février 2024). Les couleurs et les pastilles '
            'sont celles de l\'index. Page engendrée par <code>_outils/make_index.py</code> à partir du catalogue des '
            'ressources et de la matrice de couverture.</p>')
    corps = bloc_couv + filtre + "".join(themes) + note
    return corps


def ecrire_carte(ressources, comp_by_level, c_parent, theme_titles, statut_par_code, racine, poser_hors_ligne,
                 mention_licence):
    corps = page_carte(ressources, comp_by_level, c_parent, theme_titles, statut_par_code)
    page = squelette(CARTE, "Carte des compétences — Technologie cycle 4 (programme 2024)",
                     "Les 114 repères de technologie du cycle 4 (5e, 4e, 3e) en un coup d'œil : thème, compétence, "
                     "niveau, couverture, et les ressources du site pour chacun.",
                     "🗺️ La carte des compétences",
                     "Les 114 repères du programme de technologie, de la 5e à la 3e, rangés par thème et par compétence. "
                     "Touche un repère pour voir ce qu'il demande et ouvrir ses ressources.",
                     corps, CSS_CARTE, SCRIPT_CARTE, racine, mention_licence)
    _ecrire(os.path.join(racine, CARTE), poser_hors_ligne(page, "./"))


# ───────────────────────────────────────────────────────────────── EPIC-03 — le tableau de bord qualité
CSS_TABLEAU = """
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px;margin:0 0 24px}
.kpi{background:var(--panel);border:1px solid var(--border);border-radius:14px;padding:12px 16px}
.kpi .v{display:block;font-size:1.9em;font-weight:700;color:var(--title);line-height:1.1}
.kpi .l{display:block;font-weight:600}
.kpi .d{display:block;color:var(--sub);font-size:.82em;margin-top:4px}
.kpi.alerte .v{color:var(--warn)}
.kpi.bien .v{color:var(--ok)}
.tab-wrap{overflow-x:auto}
table.mesures{border-collapse:collapse;width:100%;font-size:.88em;min-width:520px}
table.mesures th,table.mesures td{padding:7px 8px;border-bottom:1px solid rgba(39,74,138,.55);text-align:left;vertical-align:top}
table.mesures th{color:var(--sub);font-weight:600}
table.mesures td.n{white-space:nowrap}
table.mesures tr.theme td{color:var(--head);font-weight:700;padding-top:12px}
.jauge{display:block;height:6px;border-radius:999px;background:var(--hl);margin-top:3px;min-width:2px}
.det{color:var(--sub);font-size:.85em}
.liste{margin:6px 0 0;padding-left:20px}
.liste li{margin:4px 0;overflow-wrap:anywhere}
.liste code{font-size:.85em;color:var(--sub)}
.vide{color:var(--ok)}
details.groupe{border-top:1px solid rgba(39,74,138,.5);padding:8px 0}
details.groupe>summary{cursor:pointer;font-weight:600;min-height:32px}
details.groupe>summary .compte{color:var(--warn);margin-left:6px}
.sources{font-size:.85em;color:var(--sub)}
.sources li{margin:3px 0}
@media print{.kpi{background:#fff;border-color:#999}.jauge{background:#274a8a}details.groupe>*{display:block}}
"""


def _pages_du_site(racine):
    spec = importlib.util.spec_from_file_location("controle_atteignabilite", os.path.join(racine, "_outils", "controle_atteignabilite.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    # Le tableau se compte lui-même, même à sa toute première génération (sinon la page changerait d'un passage à
    # l'autre) : il est lié depuis l'index, comme la carte. Et la marche ne passe PAS par l'ancien tableau sur le disque
    # (ses liens d'hier changeraient le compte d'aujourd'hui) : elle part de l'index, saute le tableau, puis ajoute ce
    # que le tableau va lier exprès (les pages de démonstration des composants, plus bas).
    toutes = sorted(set(mod.pages(racine)) | {TABLEAU})
    vues, pile = set(), ["index.html"]
    while pile:
        rel = os.path.normpath(pile.pop()).replace(os.sep, "/")
        if rel in vues:
            continue
        plein = os.path.join(racine, rel)
        if not os.path.isfile(plein) or "_archive-anciennes-versions" in rel:
            continue
        vues.add(rel)
        if rel == TABLEAU:
            continue
        texte = open(plein, encoding="utf-8", errors="replace").read()
        for u in mod.LIEN.findall(texte):
            u = mod.unquote(u)
            if not u.startswith(("http://", "https://", "//", "mailto:")):
                pile.append(os.path.join(os.path.dirname(rel), u))
    vues |= {TABLEAU} | set(demos_du_site(toutes))
    orphelines = [p for p in toutes if p not in vues and p not in mod.TOLEREES]
    return toutes, orphelines, sorted(mod.TOLEREES)


def demos_du_site(toutes):
    """Les pages de démonstration des composants communs (`_ressources-communes/<composant>/demo-*.html`) : le tableau
    les lie exprès — elles servent à qui développe une page, pas à l'élève ; sans ce lien, aucune ne s'atteindrait."""
    return sorted(p for p in toutes if p.startswith("_ressources-communes/") and os.path.basename(p).startswith("demo"))


def mesures_tableau(ressources, comp_by_level, c_parent, statut_par_code, racine):
    """Tous les chiffres du tableau de bord, comptés dans le dépôt (le banc les relit)."""
    rc = par_code(ressources)
    toutes, orphelines, tolerees = _pages_du_site(racine)
    au_catalogue = {r["chemin"] for r in ressources}
    # ressources par compétence et par niveau
    grille = {}
    for cnum in c_parent:
        for niv in NIVEAUX:
            codes = [f"{niv}_{c}" for c, _t, _s in comp_by_level[niv][cnum]]
            res = {r["chemin"]: r for c in codes for r in rc.get(c, [])}
            grille[(cnum, niv)] = {
                "total": len(res),
                "sequences": sum(1 for r in res.values() if r["type"] in ("Séquence", "Séquence mutualisée")),
                "qcm": sum(1 for r in res.values() if r["type"] == "QCM"),
                "codes": len(codes)}
    peu = []
    for niv in NIVEAUX:
        for cnum, liste in comp_by_level[niv].items():
            for code, texte, _s in liste:
                full = f"{niv}_{code}"
                eleve = [r for r in rc.get(full, []) if r["type"] not in TYPES_ENSEIGNANT]
                if len(eleve) <= 2:
                    peu.append((len(eleve), full, texte))
    peu.sort(key=lambda x: (x[0], x[1]))
    # à mettre à jour
    heritees = sorted(r["chemin"] for r in ressources if r.get("heritee"))
    preuves = []
    try:
        with open(os.path.join(racine, "audit_couverture.csv"), encoding="utf-8-sig") as f:
            for ligne in csv.DictReader(f, delimiter=";"):
                if ligne.get("preuves_manquantes", "").strip():
                    preuves.append((ligne["code"], ligne["preuves_manquantes"].strip()))
    except OSError:
        pass
    sans_lexique = sorted(r["chemin"] for r in ressources if r["type"] == "Séquence"
                          and not any(n.startswith("vocabulaire_") for n in os.listdir(os.path.join(racine, os.path.dirname(r["chemin"])))))
    sans_licence, sans_hors_ligne = [], []
    for p in toutes:
        try:
            src = open(os.path.join(racine, p), encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        if 'data-licence="cc-by-nc-sa"' not in src:
            sans_licence.append(p)
        if p != "hors-ligne.html" and "<!-- hors-ligne " not in src and "Ressource déplacée" not in src[:4000]:
            sans_hors_ligne.append(p)
    demos = demos_du_site(toutes)
    types = {}
    for r in ressources:
        types[r["type"]] = types.get(r["type"], 0) + 1
    statuts = {}
    for c, s in statut_par_code.items():
        statuts[s] = statuts.get(s, 0) + 1
    return {"ressources": len(ressources), "types": types, "statuts": statuts, "pages": len(toutes),
            "pages_au_catalogue": sum(1 for p in toutes if p in au_catalogue), "orphelines": orphelines,
            "tolerees": tolerees, "grille": grille, "peu": peu, "heritees": heritees, "preuves": preuves,
            "sans_lexique": sans_lexique, "sans_licence": sans_licence, "sans_hors_ligne": sans_hors_ligne,
            "demos": demos}


def page_tableau(m, c_parent, theme_titles):
    a_jour = len(m["heritees"]) + len(m["preuves"]) + len(m["sans_lexique"]) + len(m["sans_licence"]) + len(m["sans_hors_ligne"])
    complet = m["statuts"].get("COMPLET ET VALIDABLE", 0)
    mutu = m["statuts"].get("COUVERT PAR UNE SÉQUENCE MUTUALISÉE", 0)
    types_top = sorted(m["types"].items(), key=lambda kv: (-kv[1], kv[0]))
    kpis = [
        ("", m["ressources"], "ressources au catalogue",
         " · ".join(f"{n} {t.lower() if t != 'QCM' else t}" for t, n in types_top[:5])),
        ("bien" if complet + mutu == 114 else "alerte", f"{complet + mutu}/114", "repères couverts",
         f"✅ {complet} par leur séquence · 🔗 {mutu} par une séquence mutualisée"),
        ("", m["pages"], "pages HTML du site",
         f"{m['pages_au_catalogue']} listées par l'index ; les autres (lexiques, animations…) s'ouvrent depuis leur séquence"),
        ("bien" if not m["orphelines"] else "alerte", len(m["orphelines"]), "page(s) orpheline(s)",
         "qu'aucun lien n'atteint depuis l'index (règle d'or n°272)"),
        ("bien" if not a_jour else "alerte", a_jour, "point(s) à mettre à jour", "détail plus bas, par raison"),
    ]
    bloc_kpi = '<section class="kpis" aria-label="Les chiffres clés">' + "".join(
        f'<div class="kpi {c}"><span class="v">{v}</span><span class="l">{l}</span><span class="d">{e(d)}</span></div>'
        for c, v, l, d in kpis) + "</section>"

    maxi = max(v["total"] for v in m["grille"].values()) or 1
    lignes = []
    for th in (1, 2, 3):
        lignes.append(f'<tr class="theme"><td colspan="5">Thème {th} — {e(theme_titles[th])}</td></tr>')
        for cnum in sorted(c_parent, key=lambda x: int(x[1:])):
            if c_parent[cnum][2] != th:
                continue
            cells, tot = [], 0
            for niv in NIVEAUX:
                g = m["grille"][(cnum, niv)]
                tot += g["total"]
                cells.append(f'<td class="n"><b>{g["total"]}</b> <span class="det">({g["codes"]} rep.)</span>'
                             f'<span class="jauge" style="width:{max(3, 100 * g["total"] / maxi):.0f}%"></span>'
                             f'<span class="det">{g["sequences"]} séq. · {g["qcm"]} QCM</span></td>')
            lignes.append(f'<tr><td><b>{cnum}</b> <span class="det">{e(c_parent[cnum][0])}</span></td>{"".join(cells)}'
                          f'<td class="n"><b>{tot}</b></td></tr>')
    bloc_grille = ('<section class="bloc" aria-labelledby="t-grille"><h2 id="t-grille">📚 Ressources par compétence et par niveau</h2>'
                   '<p class="note">Une ressource compte dans chaque case dont elle travaille un repère (une séquence '
                   'mutualisée compte donc plusieurs fois). « rep. » : le nombre de repères de la case ; « séq. » : '
                   'séquences.</p><div class="tab-wrap"><table class="mesures"><thead><tr><th scope="col">Compétence</th>'
                   + "".join(f'<th scope="col" style="color:{NIVEAU_COULEUR[n]}">{n}</th>' for n in NIVEAUX)
                   + '<th scope="col">Total</th></tr></thead><tbody>' + "".join(lignes) + '</tbody></table></div></section>')

    li_peu = "".join(f'<li><a href="index.html#{c}">{c}</a> — {n} ressource{"s" if n > 1 else ""} pour l\'élève · '
                     f'<span class="det">{e(t)}</span></li>' for n, c, t in m["peu"][:20])
    bloc_peu = ('<section class="bloc" aria-labelledby="t-peu"><h2 id="t-peu">🪫 Les repères les moins outillés</h2>'
                '<p class="note">Deux ressources pour l\'élève ou moins (synthèses professeur et fiches pédagogiques '
                'mises à part)' + (f' — les 20 premiers sur {len(m["peu"])}' if len(m["peu"]) > 20 else "") + '.</p>'
                + (f'<ul class="liste">{li_peu}</ul>' if li_peu else '<p class="vide">✅ Aucun.</p>') + '</section>')

    def groupe(titre, regle, items, rendu):
        if not items:
            return f'<details class="groupe"><summary>{titre} <span class="compte" style="color:var(--ok)">✅ 0</span></summary><p class="note">{regle}</p></details>'
        return (f'<details class="groupe"><summary>{titre} <span class="compte">{len(items)}</span></summary>'
                f'<p class="note">{regle}</p><ul class="liste">{"".join(rendu(x) for x in items)}</ul></details>')

    nomme = lambda p: f'<li><b>{e(p.rsplit("/", 1)[-1])}</b> <code>{e(p.rsplit("/", 1)[0] if "/" in p else "racine")}</code></li>'
    orph = set(m["orphelines"])
    # Une page orpheline est nommée partout ici, jamais liée (voir « Pages orphelines » plus bas).
    lien = lambda p: nomme(p) if p in orph else \
        f'<li><a href="{e(p)}">{e(p.rsplit("/", 1)[-1])}</a> <code>{e(p.rsplit("/", 1)[0] if "/" in p else "racine")}</code></li>'
    bloc_maj = ('<section class="bloc" aria-labelledby="t-maj"><h2 id="t-maj">🛠 Ressources à mettre à jour</h2>'
                '<p class="note">Chaque groupe dit la règle qui le compte ; ouvre-le pour la liste.</p>'
                + groupe("🛠 Ressources héritées", "Badge 🛠 de l'index : une version moderne est prévue (règle d'or n°12, "
                         "<code>_outils/heritees.json</code>).", m["heritees"], lien)
                + groupe("🧾 Preuves manquantes dans la matrice", "Colonne « preuves_manquantes » de "
                         "<code>audit_couverture.csv</code> (skill audit-couverture-cycle4).", m["preuves"],
                         lambda x: f'<li><a href="index.html#{x[0]}">{x[0]}</a> — {e(x[1])}</li>')
                + groupe("📖 Séquences sans lexique", "Aucun <code>vocabulaire_&lt;lot&gt;.json</code> dans le dossier de la "
                         "séquence (skill lexique-sequence) : ses mots difficiles ne sont définis nulle part.", m["sans_lexique"], lien)
                + groupe("📄 Pages sans mention de licence", "Règle d'or n°321 (<code>controle_licence.py --corriger</code>).",
                         m["sans_licence"], lien)
                + groupe("📶 Pages sans bloc hors ligne", "Règle d'or n°384 (<code>_outils/hors_ligne/poser.py</code>).",
                         m["sans_hors_ligne"], lien)
                + '</section>')
    bloc_orph = ('<section class="bloc" aria-labelledby="t-orph"><h2 id="t-orph">🧩 Pages orphelines</h2>'
                 '<p class="note">Une page qu\'aucun lien n\'atteint depuis l\'index, de proche en proche, n\'est pas livrée '
                 '(règle d\'or n°272, <code>controle_atteignabilite.py</code>).'
                 + (f' {len(m["tolerees"])} page(s) tolérée(s) avec leur raison.' if m["tolerees"] else "") + '</p>'
                 # Une orpheline est NOMMÉE, jamais liée : un lien d'ici la rendrait « atteignable » et la cacherait
                 # au contrôle n°272 (et à ce tableau même, au passage suivant).
                 + (f'<ul class="liste">{"".join(nomme(p) for p in m["orphelines"])}</ul>' if m["orphelines"]
                    else '<p class="vide">✅ Aucune : toutes les pages s\'atteignent depuis l\'index.</p>') + '</section>')
    bloc_src = ('<section class="bloc" aria-labelledby="t-src"><h2 id="t-src">🔎 D\'où viennent ces chiffres</h2><ul class="sources">'
                '<li>Le <b>catalogue</b> (<code>catalogue_ressources.json</code>) : les ressources que l\'index lie, avec les '
                'codes que chaque page dit travailler.</li>'
                '<li>La <b>matrice de couverture</b> (<code>audit_couverture.csv</code>) : les statuts des 114 repères.</li>'
                '<li>Les <b>pages du dépôt</b>, lues une à une (hors archive et <code>_outils/</code>) : liens, licence, bloc '
                'hors ligne, lexiques.</li>'
                '<li>Tout est recompté à chaque <code>python3 _outils/make_index.py</code> : la page reflète le dépôt à la '
                'dernière génération de l\'index. Aucun chiffre n\'est saisi à la main.</li></ul></section>')
    bloc_demo = ('<section class="bloc" aria-labelledby="t-demo"><h2 id="t-demo">🧪 Les composants communs, en démonstration</h2>'
                 '<p class="note">Pour qui écrit une page : chaque composant de <code>_ressources-communes/</code> a sa page '
                 'd\'essai (son mode d\'emploi est dans le <code>README.md</code> de son dossier).</p>'
                 + (f'<ul class="liste">{"".join(lien(p) for p in m["demos"])}</ul>' if m["demos"]
                    else '<p class="note">Aucune page de démonstration.</p>') + '</section>')
    return bloc_kpi + bloc_grille + bloc_peu + bloc_orph + bloc_maj + bloc_demo + bloc_src


def ecrire_tableau(ressources, comp_by_level, c_parent, theme_titles, statut_par_code, racine, poser_hors_ligne,
                   mention_licence):
    m = mesures_tableau(ressources, comp_by_level, c_parent, statut_par_code, racine)
    corps = page_tableau(m, c_parent, theme_titles)
    page = squelette(TABLEAU, "Tableau de bord qualité — Technologie cycle 4",
                     "Pour l'enseignant : ressources par compétence et par niveau, repères les moins outillés, pages "
                     "orphelines, ressources à mettre à jour — comptés dans le dépôt à chaque génération de l'index.",
                     "📊 Tableau de bord qualité",
                     "Pour l'enseignant : ce que le site couvre, ce qui manque, ce qui est à reprendre. Tout est compté "
                     "dans le dépôt, à chaque génération de l'index.",
                     corps, CSS_TABLEAU, "", racine, mention_licence)
    _ecrire(os.path.join(racine, TABLEAU), poser_hors_ligne(page, "./"))
    return m


# ───────────────────────────────────────────────────────────────── EPIC-04 — le parcours de révision
# La page est engendrée ici (sa structure : niveaux, compétences de chaque niveau, échelle du bulletin) ; ce qu'elle
# calcule est écrit à la main dans `_ressources-communes/parcours/parcours.js`, et la banque de questions est tirée des
# QCM du site par `banque_parcours.mjs` (node), relancé ici.
ECHELLE = [("1", "Pas encore", "maîtrise insuffisante"), ("2", "Un peu", "maîtrise fragile"),
           ("3", "Bien", "maîtrise satisfaisante"), ("4", "Très bien", "très bonne maîtrise")]


def page_parcours(comp_by_level, c_parent):
    niveaux = ('<section class="bloc" id="pr-niveau" aria-labelledby="t-niv"><h2 id="t-niv">① Ton niveau</h2>'
               '<div class="pr-niveaux" role="group" aria-label="Ton niveau">'
               # data-banque : le service worker (n°384) lit les attributs data-* d'une page qu'on « garde » ; la
               # banque du niveau est ainsi gardée avec la page, pas seulement après un premier chargement en ligne.
               + "".join(f'<button type="button" data-niveau="{n}" data-banque="_ressources-communes/parcours/banque_{n}.js" '
                         f'aria-pressed="false">{n}</button>' for n in NIVEAUX)
               + '</div><p class="pr-statut note" id="pr-statut" role="status" aria-live="polite"></p>'
               '<p class="pr-sans-js note">Cette page a besoin de JavaScript : sans lui, rouvre les QCM depuis '
               '<a href="index.html">l\'index</a> ou <a href="competences.html">la carte des compétences</a>.</p></section>')
    listes = []
    for niv in NIVEAUX:
        fs = []
        for cnum in sorted(comp_by_level[niv], key=lambda x: int(x[1:])):
            if not comp_by_level[niv][cnum]:
                continue
            nom = f"auto-{niv}-{cnum}"
            opts = "".join(f'<label title="{e(b)}"><input type="radio" name="{nom}" value="{v}" data-comp="{cnum}">'
                           f'<span>{l}</span></label>' for v, l, b in ECHELLE)
            fs.append(f'<fieldset class="pr-comp" data-comp="{cnum}"><legend><b>{cnum}</b>{e(c_parent[cnum][0])}</legend>'
                      f'<div class="pr-echelle">{opts}</div><p class="pr-preuve"></p></fieldset>')
        listes.append(f'<div class="pr-comp-liste" data-niveau="{niv}" hidden>{"".join(fs)}</div>')
    point = ('<section class="bloc" id="pr-point" aria-labelledby="t-point" hidden><h2 id="t-point">② Où tu en es</h2>'
             '<p class="note pr-echelle-aide">Pour chaque compétence, dis où tu en es. C\'est l\'échelle du bulletin :'
             '<br>Pas encore = maîtrise insuffisante · Un peu = fragile · Bien = satisfaisante · Très bien = très bonne.'
             '<br>Si tu as fait des QCM (questionnaires à choix multiples) du site sur cet appareil, tes réponses '
             'comptent aussi.</p>' + "".join(listes) + '</section>')
    conseils = ('<section class="bloc" id="pr-conseils" aria-labelledby="t-cons" hidden><h2 id="t-cons">③ Ce que tu devrais revoir</h2>'
                '<div id="pr-conseils-liste" aria-live="polite"></div></section>')
    revision = ('<section class="bloc" id="pr-revision" aria-labelledby="t-rev" hidden><h2 id="t-rev">④ Ta révision ciblée : '
                '7 questions au plus</h2><p class="note">Des questions des QCM du site, sur ce que tu dois revoir : '
                'd\'abord celles que tu as ratées, puis celles que tu n\'as jamais faites. Après chaque réponse, la '
                'correction complète.</p><p class="pr-actions"><button type="button" class="pr-btn" id="pr-commencer">'
                'Commencer ma révision (7 questions au plus)</button></p><div id="pr-quiz"></div></section>')
    prive = ('<section class="bloc" id="pr-vie-privee" aria-labelledby="t-prive"><h2 id="t-prive">🔒 Ce que garde cet appareil</h2>'
             '<p class="note">Ton niveau, ce que tu dis de toi et tes révisions restent dans ce navigateur, sur cet '
             'appareil : rien n\'est envoyé, personne d\'autre ne les voit. Sur un autre appareil, tout recommence.</p>'
             '<p class="pr-actions"><button type="button" class="pr-btn pr-btn2" id="pr-effacer">Effacer mon parcours</button></p>'
             '<p class="pr-efface" id="pr-efface" role="status" aria-live="polite"></p></section>')
    return niveaux + point + conseils + revision + prive


def banque(racine):
    """Relance `banque_parcours.mjs` (node). Sans node, garde la banque du dépôt et le dit (la page reste juste tant
    qu'aucun QCM n'a changé ; `banc_parcours.py` le vérifie)."""
    import shutil
    import subprocess
    if not shutil.which("node"):
        print("⚠ node absent : banque du parcours non régénérée (_ressources-communes/parcours/banque_*.js)")
        return False
    r = subprocess.run(["node", os.path.join(ICI, "banque_parcours.mjs"), "--racine", racine],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode not in (0,):
        print("⚠ banque du parcours :", (r.stderr or r.stdout).strip()[:600])
    return r.returncode == 0


def ecrire_parcours(comp_by_level, c_parent, racine, poser_hors_ligne, mention_licence):
    banque(racine)
    corps = page_parcours(comp_by_level, c_parent)
    tete = ('\n<link rel="stylesheet" href="_ressources-communes/parcours/parcours.css">')
    script = ('<script src="_ressources-communes/recherche/catalogue.js"></script>\n'
              '<script src="_ressources-communes/parcours/parcours.js"></script>')
    page = squelette(PARCOURS, "Mon parcours de révision — Technologie cycle 4",
                     "Choisis ton niveau, dis où tu en es : la page te montre quoi revoir et te fait réviser 7 questions "
                     "au plus, tirées des QCM du site, avec la correction complète. Rien n'est envoyé.",
                     "🎯 Mon parcours de révision",
                     "Choisis ton niveau, dis où tu en es : la page te montre quoi revoir, puis te fait réviser "
                     "7 questions au plus, avec la correction complète.",
                     corps, "", script, racine, mention_licence, tete=tete)
    _ecrire(os.path.join(racine, PARCOURS), poser_hors_ligne(page, "./"))
