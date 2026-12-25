# -*- coding: utf-8 -*-
"""Assemble les ateliers des représentations.

    python3 build.py              # toutes les représentations, les cahiers, les panneaux
    python3 build.py interacteurs # une seule représentation (nom du module sans « donnees_ »)
    … --perdre-les-couches        # écrire aussi les pages qui y perdraient leur voix, leurs reliefs… (à reposer ensuite)

Écrit, pour chaque représentation <slug> :
  ../<slug>/atelier_<niv>_<slug>.html   une page par niveau servi
  ../<slug>/Images/*.svg                les dessins lus hors de la page (QCM, synthèses)
  ../<slug>/Synthèses/…                  synthèses élève et professeur
  <dossier du code>/atelier_<…>.html    un panneau dans le dossier de chaque code servi
puis les cahiers de niveau ../cahiers/cahier_<niv>_representations.html.

Le QCM s'assemble à part : build_qcm.py.
"""
import importlib
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))

import moteur  # noqa: E402
sys.path.append(str(moteur.DEPOT / "_outils"))   # en dernier : les modules de ce dossier passent avant
from expliquer_sigles import infobuller  # noqa: E402  (n°44, décision de Pascal du 22/11/2026)
import couches_posees  # noqa: E402  (24/12/2026 : ne pas effacer la voix et les reliefs posés après coup)
import syntheses  # noqa: E402

# Le mode mission (un écran à la fois) se pose par SA source unique, `_outils/mode_mission/poser.py` : une page engendrée
# ne se retouche pas à la main (n°283). Décision de Pascal du 25/11/2026 : le mode mission sur tous les documents élèves.
import importlib.util as _iu_mission
_spec_mission = _iu_mission.spec_from_file_location("poser_mission", next(d / "_outils" / "mode_mission" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "mode_mission" / "poser.py").is_file()))
MODE_MISSION = _iu_mission.module_from_spec(_spec_mission); _spec_mission.loader.exec_module(MODE_MISSION)
import importlib.util as _iu_lis  # la lisibilité à l'écran, source unique `_outils/lisibilite_ecran/` : posée ici,
_spec_lis = _iu_lis.spec_from_file_location("poser_lisibilite", next(d / "_outils" / "lisibilite_ecran" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "lisibilite_ecran" / "poser.py").is_file()))
LISIBILITE = _iu_lis.module_from_spec(_spec_lis); _spec_lis.loader.exec_module(LISIBILITE)  # une régénération ne l'efface pas (n°283)
_spec_ep = _iu_lis.spec_from_file_location("poser_epingle", next(d / "_outils" / "epingle_contexte" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "epingle_contexte" / "poser.py").is_file()))
EPINGLE = _iu_lis.module_from_spec(_spec_ep); _spec_ep.loader.exec_module(EPINGLE)  # l'épinglé du contexte des panneaux (n°375)
_spec_sac = _iu_lis.spec_from_file_location("poser_schema", next(d / "_outils" / "schema_a_completer" / "poser.py" for d in __import__("pathlib").Path(__file__).resolve().parents if (d / "_outils" / "schema_a_completer" / "poser.py").is_file()))
SCHEMA = _iu_lis.module_from_spec(_spec_sac); _spec_sac.loader.exec_module(SCHEMA)  # le schéma à compléter (n°386, 10/12/2026)
# Le bloc « hors-ligne » (n°384, 05/12/2026), DERNIER des blocs communs : sans lui, une régénération l'effaçait des 59 pages
# engendrées ici (constaté le 11/12/2026, avant la n°390). Source unique `_outils/hors_ligne/poser.py`.
_spec_hl = _iu_lis.spec_from_file_location("poser_hors_ligne", moteur.DEPOT / "_outils" / "hors_ligne" / "poser.py")
HORS_LIGNE = _iu_lis.module_from_spec(_spec_hl); _spec_hl.loader.exec_module(HORS_LIGNE)
# La voix des consignes (n°379), pour les pages qui ont leurs fichiers audio : posée ici, une régénération la garde (24/12/2026).
_spec_vx = _iu_lis.spec_from_file_location("poser_voix", moteur.DEPOT / "_outils" / "voix_consignes" / "poser.py")
VOIX = _iu_lis.module_from_spec(_spec_vx); _spec_vx.loader.exec_module(VOIX)
# La ligne des compétences au premier écran, chaque code avec sa bulle (n°388, n°390, 11/12/2026) : la ligne et son style
# viennent de `_outils/infobulle_competences/ligne_page.py`, la bulle de `poser.py` — posées ici, une régénération les garde.
_spec_lp = _iu_lis.spec_from_file_location("ligne_page", moteur.DEPOT / "_outils" / "infobulle_competences" / "ligne_page.py")
LIGNE = _iu_lis.module_from_spec(_spec_lp); _spec_lp.loader.exec_module(LIGNE)
syntheses.LIGNE = LIGNE


import reserve_choix


def avec_schema(contenu):
    """Le moteur du schéma à compléter (n°386), une fois, dans une page qui en porte un ; retiré d'une page qui n'en
    porte plus."""
    if 'class="sac"' in contenu:
        contenu = SCHEMA.poser(contenu)
    else:
        for b in SCHEMA.blocs_de(contenu):
            contenu = contenu.replace(b + "\n", "").replace(b, "")
    return reserve_choix.poser(contenu)      # après le schéma : l'ordre des pages publiées
# la synthèse élève de chaque atelier le porte aussi, une partie par écran (26/11/2026, Pascal : « tout doit être en
# mode mission » ; du 25 au 26/11, c'était le « mode lecture »)

RACINE = moteur.RACINE_ATELIERS
DEPOT = moteur.DEPOT
CARTE = moteur.THEME1 / "_reperes" / "carte_des_representations.html"
CAHIERS = RACINE / "cahiers"

#: L'ordre est celui de la démarche : analyse externe, analyse interne, conception.
MODULES = ["besoin", "interacteurs", "exigences", "cas_utilisation", "croquis", "fast", "carte_mentale"]


def charger(noms=None):
    out = []
    for n in (noms or MODULES):
        try:
            out.append(importlib.import_module("donnees_" + n))
        except ModuleNotFoundError as err:
            if noms:
                raise
            print("  (pas encore de données pour « %s » : %s)" % (n, err))
    return out


def dossier(at):
    return RACINE / at.SLUG


def page_niveau(at, niv):
    return dossier(at) / ("atelier_%s_%s.html" % (niv, at.SLUG))


def qcm(at):
    return dossier(at) / ("qcm_%s.html" % at.SLUG)


def synthese_eleve(at):
    return dossier(at) / "Synthèses" / ("synthese_eleve_%s.html" % at.SLUG)


def synthese_prof(at):
    return dossier(at) / "Synthèses" / ("synthese_professeur_%s.html" % at.SLUG)


def cahier(niv):
    return CAHIERS / ("cahier_%s_representations.html" % niv)


def compte_qcm(at):
    """(nb de questions, nb illustrées), lus dans la banque — jamais recopiés."""
    try:
        q = importlib.import_module("q_" + at.MODULE)
        return len(q.Q), sum(1 for x in q.Q if "img" in x)
    except ModuleNotFoundError:
        return None


def resoudre(lien, at, niv, depuis):
    """Les liens de rattrapage écrits « @synthese#ancre » ou « @niveau:5e#ancre »."""
    if not lien or not lien.startswith("@"):
        return lien
    cible, _, ancre = lien[1:].partition("#")
    if cible == "synthese":
        chemin = synthese_eleve(at)
    elif cible.startswith("niveau:"):
        chemin = page_niveau(at, cible.split(":")[1])
    elif cible.startswith("atelier:"):
        _, nom, n2 = cible.split(":")
        autre = importlib.import_module("donnees_" + nom)
        chemin = page_niveau(autre, n2)
    else:
        raise SystemExit("Lien de rattrapage inconnu : %s" % lien)
    return moteur.rel(depuis, chemin) + ("#" + ancre if ancre else "")


def chemins(at, niv, depuis):
    seq = moteur.sequence_du_code(at.NIVEAUX[niv]["codes"][0])
    c = {"accueil": moteur.rel(depuis, DEPOT / "index.html"),
         "sequence": moteur.rel(depuis, seq) if seq else None,
         "cahier": moteur.rel(depuis, cahier(niv)),
         "carte": moteur.rel(depuis, CARTE),
         "synthese": moteur.rel(depuis, synthese_eleve(at)),
         "synthese_prof": moteur.rel(depuis, synthese_prof(at))}
    n = compte_qcm(at)
    if n:
        c.update(qcm=moteur.rel(depuis, qcm(at)), qcm_nb=n[0], qcm_illustrees=n[1], qcm_ancre="?codes=" + ",".join(at.NIVEAUX[niv]["codes"]))
    return c


def preparer(at):
    """Les liens « @… » de l'ouverture deviennent des chemins réels, niveau par niveau."""
    for niv, N in at.NIVEAUX.items():
        depuis = dossier(at)
        N["avant"] = [(t, code, resoudre(l, at, niv, depuis), lib) for (t, code, l, lib) in N["avant"]]


# Les contre-épreuves du thème 1 (`_transfert/`, 20/12/2026) : un exercice de décision posé dans 21 pages d'atelier et
# de cahier par `_transfert/poser.py`, APRÈS la régénération. Tant que l'assemblage ne le posait pas, il refusait
# d'écrire ces 21 pages (elles auraient perdu le bloc « transfert t1 » — 25/12/2026). Il le pose maintenant lui-même,
# avec la fonction de cet outil, à la même place et en dernier : une régénération le garde.
_spec_tr = _iu_lis.spec_from_file_location("transfert_poser", moteur.THEME1 / "_transfert" / "poser.py")
TRANSFERT = _iu_lis.module_from_spec(_spec_tr); _spec_tr.loader.exec_module(TRANSFERT)
if str(moteur.THEME1 / "_transfert") not in sys.path:
    sys.path.append(str(moteur.THEME1 / "_transfert"))     # son module `voix` (identifiants des lectures)


def avec_transfert(chemin, contenu):
    try:
        nom = pathlib.Path(chemin).resolve().relative_to(moteur.THEME1.resolve()).as_posix()
    except ValueError:
        return contenu
    cas = TRANSFERT.CAS.get(nom)
    return TRANSFERT.poser_texte(nom, cas, contenu) if cas else contenu


def ecrire(chemin, contenu, mission=False, epingler=False):
    if chemin.suffix == ".html":
        # chaque sigle s'explique : QCM en clair, les autres en infobulle (n°44, décision de Pascal du 22/11/2026) ;
        # posé ici, une régénération ne l'efface pas (n°283)
        contenu = infobuller(contenu)
        contenu = LIGNE.intituler_codes.poser_texte(contenu)   # chaque code dit sa compétence (17/11/2026)
        contenu = LIGNE.INFOBULLE.poser(contenu)               # et l'ouvre au doigt comme à la souris (n°388)
        if mission:          # les pages d'atelier, les cahiers (25/11/2026), les synthèses élève (26/11/2026)
            contenu = MODE_MISSION.poser(contenu)
        contenu = LISIBILITE.poser_page(contenu, chemin)   # la lisibilité à l'écran, en dernier (n°283)
        if epingler:         # n°375 (28/11/2026) : un panneau incruste son exercice comme la séquence, sans épinglé du
            contenu = EPINGLE.poser(contenu)   # moteur ; il reçoit celui des séquences (_outils/epingle_contexte/)
        contenu, _ = VOIX.poser(contenu, str(chemin))   # n°379 : chaque consigne s'écoute, si ses fichiers audio sont là
        # Le schéma à compléter, puis les étiquettes, leur aide et la vérification des cases : à la fin de l'en-tête,
        # après la voix — là où ces outils les ont posés sur les pages publiées (ils gardent un bloc « à sa place »).
        # Posés plus tôt, l'assemblage les remontait de 1 700 lignes dans 19 pages (25/12/2026).
        contenu = avec_schema(contenu)
        contenu = HORS_LIGNE.poser(contenu, HORS_LIGNE.racine_de(chemin))   # le site se garde (n°384), en dernier
        contenu = avec_transfert(chemin, contenu)   # la contre-épreuve du thème 1, posée après tout le reste
    chemin.parent.mkdir(parents=True, exist_ok=True)
    ancien = chemin.read_text(encoding="utf-8") if chemin.exists() else None
    if ancien != contenu:
        if couches_posees.refuser(chemin, contenu, forcer="--perdre-les-couches" in sys.argv):
            REFUSEES.append(chemin)
            return False
        chemin.write_text(contenu, encoding="utf-8")
        return True
    return False


REFUSEES = []        # les pages que la régénération aurait privées de ce que d'autres outils y ont posé


def ecrire_images(at):
    n = 0
    for nom, contenu in getattr(at, "IMAGES", {}).items():
        n += ecrire(dossier(at) / "Images" / nom, '<?xml version="1.0" encoding="UTF-8"?>\n' + contenu + "\n")
    return n


def ecrire_sources(at):
    """SOURCES_MEDIAS.md : d'où vient chaque image du dossier (toutes sont écrites par programme)."""
    lignes = ["# Sources des médias — atelier « %s »" % at.TITRE_COURT, "",
              "Toutes les images de ce dossier sont des **SVG originaux**, écrits par programme pour ce dépôt "
              "(`_generation/figures.py` pour les schémas, `_generation/dessins.py` pour les scènes). Aucune image "
              "n'est reprise d'un manuel, d'un site ou d'une banque d'images.", "",
              "| Fichier | Nature | Auteur | Licence | Ce que l'élève en fait |", "|---|---|---|---|---|"]
    for nom, contenu in sorted(getattr(at, "IMAGES", {}).items()):
        m = re.search(r"<title[^>]*>(.*?)</title>", contenu)
        titre = moteur.html.unescape(m.group(1)) if m else nom
        role = getattr(at, "ROLES_IMAGES", {}).get(nom, titre)
        lignes.append("| `Images/%s` | SVG original, écrit par programme | Claude (Anthropic), pour ce dépôt | CC0 1.0 | %s |"
                      % (nom, role.replace("|", "/")))
    lignes += ["", "Les schémas des pages d'atelier sont écrits **dans** la page (SVG en ligne) par le même générateur : "
               "la version « à compléter » et la version « corrigée » sont le même dessin, case pour case.", ""]
    return ecrire(dossier(at) / "SOURCES_MEDIAS.md", "\n".join(lignes))


def ecrire_atelier(at):
    faits = []
    for niv in at.NIVEAUX:
        p = page_niveau(at, niv)
        html = moteur.page_atelier(at, niv, chemins(at, niv, p.parent))
        ecrire(p, html, mission=True)
        faits.append(p)
    return faits


# ─────────────────────────────────────────────────────────────────────────────
# Panneaux dans le dossier de chaque code servi (une ressource partagée doit
# être atteignable depuis chaque code qu'elle sert)
# ─────────────────────────────────────────────────────────────────────────────
PANNEAU_CSS = """body{background:#050f24;color:#e4eaf5;font-family:'Segoe UI',system-ui,sans-serif;line-height:1.6;margin:0;padding:0 0 40px}
.page{max-width:760px;margin:0 auto;padding:0 18px}h1{color:#81aaff;font-size:1.45em;margin:26px 0 6px}
.sous{color:#9bbefc;margin:0 0 18px}.card{background:#0d2347;border:1px solid #274a8a;border-radius:12px;padding:16px 20px;margin:16px 0}
a,a:where(:visited){color:#61dafb}.btn{display:inline-block;background:#1d4e89;color:#fff!important;text-decoration:none;padding:11px 18px;border-radius:10px;font-weight:700;margin-top:6px}
.note{color:#9bbefc;font-size:.92em}b{color:#c68ef2}
#navharm{display:flex;flex-wrap:wrap;gap:10px;max-width:760px;margin:14px auto 0;padding:0 18px}
#navharm a{padding:6px 12px;border:1.5px solid #274a8a;border-radius:999px;background:#0d2347;color:#9bbefc;font-size:.92em;text-decoration:none;line-height:1.2}
.evitement{position:absolute;left:-9999px}.evitement:focus{left:10px;top:10px;background:#fff;color:#000;padding:8px;z-index:2000}
@media print{body{background:#fff;color:#111}.card{background:#fff;border-color:#999}h1{color:#111}#navharm{display:none}
a,a:visited{color:#00309e!important}.btn{background:#fff!important;color:#00309e!important;border:1px solid #00309e}b{color:#5a1a9a}.note,.sous{color:#1a3a7a}}
"""


def nom_panneau(at):
    return "atelier_%s.html" % at.NOM_PANNEAU


#: Règle d'or n°322 (sauvegarde locale, 10/11/2026) : un panneau qui porte un rappel incrusté garde la réponse de
#: l'élève dans le navigateur ; il sait donc l'effacer, en deux clics et sans boîte modale, et prévient du poste
#: partagé (texte canonique de `_outils/controle_sauvegarde_locale.py`). Posé ici et non à la main (n°283) : audit
#: hebdomadaire du 15/11/2026 (#721), les trois panneaux de la bête à cornes étaient refusés.
EFFACER_PANNEAU = (
    '<div class="card"><p><button class="btn" id="btnReset" type="button" style="border:0;cursor:pointer;font:inherit;'
    'font-weight:700" title="Effacer définitivement ce rappel, ici et dans ta séquence. Un second clic te sera demandé.">'
    '🗑 Tout effacer</button></p>\n'
    '<p class="note" data-note="poste-partage">🖥️ <b>Ordinateur partagé</b> (salle de techno, CDI — le centre de documentation et d\'information)&nbsp;: un autre élève '
    'qui ouvre cette page sur la même session verra tes réponses.<br>Quand tu as fini&nbsp;: imprime en PDF si tu veux '
    'garder une trace, puis clique sur «&nbsp;🗑 Tout effacer&nbsp;».</p></div>')
SCRIPT_EFFACER_PANNEAU = """<script>
/* Effacer le rappel (sa réponse et son croquis), en deux clics et sans boîte modale (règle d'or n°322 ; posé par build.py). */
(function(){
  "use strict";
  var b = document.getElementById("btnReset"); if (!b) return;
  var cle = %s, arme = 0, texte = b.textContent;
  b.setAttribute("aria-live", "polite");
  b.addEventListener("click", function(){
    var t = Date.now();
    if (arme && t - arme < 6000){ try { localStorage.removeItem(cle); localStorage.removeItem(cle + "__croquis"); } catch (e) {} location.reload(); return; }
    arme = t; b.textContent = "🗑 Clique encore pour confirmer l'effacement";
    setTimeout(function(){ if (arme === t){ arme = 0; b.textContent = texte; } }, 6000);
  });
})();
</script>"""


def rappel_panneau(at, niv, code, d):
    """La piqûre de rappel d'un panneau de code (`RAPPEL_PANNEAU` du module, Pascal le 04/11/2026) : l'exercice sur l'objet
    de la séquence du code, incrusté comme dans la séquence (même clé de sauvegarde), avec le moteur des exercices.
    Rend (section, moteur, clé de sauvegarde) ; trois chaînes vides si le code n'a pas de rappel."""
    exo = getattr(at, "RAPPEL_PANNEAU", {}).get(code)
    if not exo:
        return "", "", ""
    import incrustations
    ex = next(x for x in at.NIVEAUX[niv]["exercices"] + getattr(at, "RAPPELS", []) if x["id"] == exo)
    uid = "%s_%s_%s" % (at.COURT, niv, ex["id"])
    cle = "rep_%s_%s_%s" % (at.SLUG, niv, ex["id"])
    html, df = moteur.exercice(ex, ex.get("etiquette") or "Exercice 1", uid, cle, balise="h3")
    section = ('<section class="card atelier-incruste" id="incruste-%s" aria-labelledby="incruste-%s-titre">'
               '<h2 id="incruste-%s-titre">🧠 Avant l\'atelier&nbsp;: un rappel, sur l\'objet de ta séquence</h2>'
               '<p>Deux à trois minutes pour retrouver les mots de référence de la bête à cornes. Ce que tu fais ici se '
               'retrouve dans ta séquence.</p>%s<script type="application/json">%s</script></section>'
               % (uid, uid, uid, html, json.dumps({"exercices": {uid: df}}, ensure_ascii=False).replace("</", "<\\/")))
    return section, incrustations.bloc_moteur(), cle


def surtout(exercices, code):
    """« Pour cette compétence, fais surtout l'exercice 3. » : quand l'atelier du niveau sert plusieurs codes, le panneau
    d'un code nomme les siens, avec les numéros affichés dans l'atelier ; rien si tous les exercices le servent."""
    numerotes = [(ex, lib) for ex, lib in zip(exercices, moteur.libelles(exercices)) if not ex.get("etiquette")]
    siens = [lib.split()[-1] for ex, lib in numerotes if ex["code"] == code]
    if not siens or len(siens) == len(numerotes):
        return ""
    if len(siens) == 1:
        return "Pour cette compétence, fais surtout l'<b>exercice %s</b>.<br>" % siens[0]
    return "Pour cette compétence, fais surtout les <b>exercices %s et %s</b>.<br>" % (", ".join(siens[:-1]), siens[-1])


def ecrire_panneaux(at):
    faits = []
    for niv, N in at.NIVEAUX.items():
        for code in N["codes"]:
            d = moteur.dossier_code(code)
            if not d.is_dir():
                raise SystemExit("Dossier du code introuvable : %s" % d)
            p = d / nom_panneau(at)
            seq = moteur.sequence_du_code(code)
            n = compte_qcm(at)
            liens = ['<a href="%s">&#8962; Accueil</a>' % moteur.rel(d, DEPOT / "index.html")]
            if seq:
                liens.append('<a href="%s">&#8592; Revenir à la séquence</a>' % moteur.rel(d, seq))
            if n:
                liens.append('<a href="%s">&#129504; Le QCM</a>' % moteur.rel(d, qcm(at)))
            corps = [
                '<!DOCTYPE html>\n<html lang="fr">\n<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">',
                '<meta name="description" content="%s">' % moteur.e("Atelier de %s : %s, pour le code %s." % (niv, at.TITRE_COURT, code)),
                '<title>%s</title>' % moteur.e("%s — Atelier : %s (%s)" % (niv, at.TITRE_COURT, code)),
                "<style>%s</style>\n%s</head>\n<body>" % (PANNEAU_CSS, LIGNE.STYLE),
                '<a class="evitement" href="#contenu">Aller au contenu</a>',
                '<nav id="navharm" aria-label="Navigation du site">%s</nav>' % "".join(liens),
                '<main id="contenu" class="page">',
                "<h1>%s %s</h1>" % (at.EMOJI, at.TITRE),
                '<p class="sous">%s · %s — %s</p>' % (niv, code, moteur.avec_sigles(moteur.formulation(code))),
                LIGNE.ligne([code]).rstrip("\n"),   # la ligne des compétences, au premier écran (n°390)
                '<div class="card"><p>%s</p>' % at.PANNEAU_TEXTE[niv],
                '<p><a class="btn" href="%s">%s Ouvrir l\'atelier de %s</a></p>' % (moteur.rel(d, page_niveau(at, niv)), at.EMOJI, niv),
                '<p class="note">%s%d exercices corrigés, environ %d minutes en tout. Ton travail s\'enregistre dans ce navigateur, '
                'et se retrouve aussi dans <a href="%s">ton cahier de %s</a>, qui rassemble les exercices de toutes les représentations.</p></div>'
                % (surtout(N["exercices"], code), len(N["exercices"]), sum(x["duree"] for x in N["exercices"]), moteur.rel(d, cahier(niv)), niv),
            ]
            rappel, kit, cle_rappel = rappel_panneau(at, niv, code, d)
            if rappel:
                corps.append(rappel)
                corps.append(EFFACER_PANNEAU)
                kit += "\n" + SCRIPT_EFFACER_PANNEAU % json.dumps(cle_rappel)
            if n:
                corps.append('<div class="card"><p>Pour t\'entraîner ensuite&nbsp;: <a href="%s">&#129504; le QCM de l\'atelier</a> — '
                             '%d questions, dont %d illustrées. %s&nbsp;: tu peux ne garder que les questions de '
                             'ton niveau.</p></div>' % (moteur.rel(d, qcm(at)) + "?codes=" + code, n[0], n[1], moteur.portee_qcm(at)))
            corps.append('<div class="card"><p>Les autres façons de représenter une idée technique&nbsp;: '
                         '<a href="%s">🧭 la carte des représentations</a>.</p></div>' % moteur.rel(d, CARTE))
            # Règle d'or n°321 : la mention de licence, posée par le générateur, là où injecter() la met — dans un pied.
            corps.append("</main>%s%s\n</body></html>\n" % (("\n" + kit) if rappel else "", moteur.PIED_LICENCE))
            # le panneau aussi, une carte par écran (26/11/2026) ; l'épinglé quand il porte un exercice de rappel (n°375)
            ecrire(p, "\n".join(corps), mission=True, epingler=bool(rappel))
            faits.append(p)
    return faits


def main(argv):
    noms = [a for a in argv[1:] if not a.startswith("--")] or None
    ats = charger(noms)
    for at in ats:
        preparer(at)
    for at in ats:
        n_img = ecrire_images(at)
        ecrire_sources(at)
        pages = ecrire_atelier(at)
        pann = ecrire_panneaux(at)
        syn = syntheses.ecrire(at, page_niveau, synthese_eleve, synthese_prof, chemins, ecrire)
        print("%-24s %d page(s) de niveau · %d panneau(x) · %d image(s) · %d synthèse(s)"
              % (at.SLUG, len(pages), len(pann), n_img, syn))
    if not noms:
        import cahiers
        tous = charger()
        n = cahiers.ecrire(tous, cahier, page_niveau, chemins, ecrire)
        print("cahiers : %d page(s)" % n)
    if REFUSEES:
        print("⛔ %d page(s) pas écrite(s) : voir plus haut" % len(REFUSEES))
    return 1 if REFUSEES else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
