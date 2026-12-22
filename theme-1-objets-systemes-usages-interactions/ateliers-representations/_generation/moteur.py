# -*- coding: utf-8 -*-
"""Moteur des ateliers des représentations : des données aux pages.

Une représentation = un module `donnees_<slug>.py` qui décrit, niveau par
niveau, ses exercices. Ce moteur en tire :
  · une page d'atelier par niveau (`<slug>/atelier_<niv>_<slug>.html`) ;
  · les exercices du même niveau pour le cahier de ce niveau (cahiers/) ;
  · des pages-panneaux dans le dossier de chaque code servi.

Les textes destinés à l'élève sont dans les données, jamais ici : ce fichier ne
fait que la mise en page. Rien n'est chargé depuis Internet.
"""
import html
import json
import os
import pathlib
import re

ICI = pathlib.Path(__file__).resolve().parent
RACINE_ATELIERS = ICI.parent                       # …/ateliers-representations
THEME1 = RACINE_ATELIERS.parent                    # …/theme-1-…

# Règle d'or n°321 (08/11/2026) : la mention de licence vient de `_outils/licence_cc.py`, source
# unique ; le générateur la pose lui-même, sinon la page régénérée la perd (constaté le
# 10/11/2026 : 52 pages d'ateliers en dérive, la mention ayant été posée à la main par PR #616).
import sys as _sys
_sys.path.insert(0, str(THEME1.parent / "_outils"))
from licence_cc import MENTION as MENTION_LICENCE, PIED as PIED_LICENCE  # noqa: E402
# PIED_LICENCE : la mention dans un <footer>, là où la page n'a pas d'autre pied — hors de tout repère, elle était du
# texte hors repère (axe-core `region`, 26/11/2026).
DEPOT = THEME1.parent

KIT_CSS = (ICI / "kit.css").read_text(encoding="utf-8")
KIT_JS = (ICI / "kit.js").read_text(encoding="utf-8")
#: n°375 (28/11/2026) : l'épinglé des pages d'atelier et des cahiers (`epingle`), à part du kit, que les séquences
#: reçoivent aussi (incrustations.py) et qui n'en ont pas l'usage : leur mode mission montre la ressource à chaque question
EPINGLE_CSS = (ICI / "epingle.css").read_text(encoding="utf-8")
EPINGLE_JS = (ICI / "epingle.js").read_text(encoding="utf-8")

NIVEAUX_NOMS = {"5e": "5e", "4e": "4e", "3e": "3e"}
LSU = ["Maîtrise insuffisante", "Maîtrise fragile", "Maîtrise satisfaisante", "Très bonne maîtrise"]
RONDS = "①②③④⑤⑥⑦⑧⑨"


LETTRES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def e(s):
    return html.escape(str(s), quote=True)


def rel(depuis_dossier, cible):
    """Chemin relatif POSIX d'un dossier vers un fichier du dépôt."""
    return os.path.relpath(str(cible), str(depuis_dossier)).replace(os.sep, "/")


# ─────────────────────────────────────────────────────────────────────────────
# Le référentiel : les formulations se recopient, elles ne se réécrivent pas.
# ─────────────────────────────────────────────────────────────────────────────
def _referentiel():
    import importlib.util
    spec = importlib.util.spec_from_file_location("dc", str(DEPOT / "_outils" / "data_competences.py"))
    dc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dc)
    table = {}
    for niv, nom in (("5e", "COMP_5E"), ("4e", "COMP_4E"), ("3e", "COMP_3E")):
        for cp, liste in getattr(dc, nom).items():
            for code, texte, socle in liste:
                table["%s_%s" % (niv, code)] = (texte, socle)
    return table, dc.C_PARENT, dc


REFERENTIEL, C_PARENT, _DC = _referentiel()


def avec_sigles(texte):
    """Aucun sigle nu : OST se lit en toutes lettres au survol et au lecteur d'écran."""
    return e(texte).replace("OST", '<abbr title="objet ou système technique">OST</abbr>')


def formulation(code):
    if code not in REFERENTIEL:
        raise SystemExit("Code inconnu du référentiel : %s" % code)
    return REFERENTIEL[code][0]


def dossier_code(code):
    """Le dossier d'un code, calculé comme le fait le générateur de l'index."""
    niv, cc = code.split("_")
    cnum = cc.split(".")[0]
    import importlib.util
    spec = importlib.util.spec_from_file_location("mi", str(DEPOT / "_outils" / "make_index.py"))
    # make_index régénère l'index à l'import : on recopie seulement sa règle de nommage.
    texte, _, theme = C_PARENT[cnum]
    slug = _slugify(texte)
    themes = {1: "theme-1-objets-systemes-usages-interactions",
              2: "theme-2-structure-fonctionnement-comportement",
              3: "theme-3-creation-conception-realisation-innovations"}
    return DEPOT / themes[theme] / ("%s-%s" % (cnum, slug)) / niv / ("%s_%s" % (niv, cc))


def _slugify(s, maxlen=45):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    parts, out, total = s.split("-"), [], 0
    for p in parts:
        if total + len(p) + 1 > maxlen and out:
            break
        out.append(p)
        total += len(p) + 1
    return "-".join(out)


def sequence_du_code(code):
    """La séquence qui porte ce code : dans son dossier, ou indiquée par son README."""
    d = dossier_code(code)
    if not d.is_dir():
        return None
    seq = sorted(d.glob("sequence*.html"))
    if seq:
        return seq[0]
    readme = d / "README.md"
    if readme.exists():
        m = re.search(r"\]\((\.\./[^)]+?sequence[^)]+?\.html)\)", readme.read_text(encoding="utf-8"))
        if m:
            p = (d / m.group(1)).resolve()
            if p.exists():
                return p
    # dossiers frères (un lot = un dossier : 4e_C4.1_book-train)
    for frere in sorted(d.parent.glob(d.name + "_*")):
        seq = sorted(frere.glob("sequence*.html"))
        if seq:
            return seq[0]
    return None


# ─────────────────────────────────────────────────────────────────────────────
# Les questions : HTML + définition pour le moteur de la page
# ─────────────────────────────────────────────────────────────────────────────
class Rendu:
    """Accumule le HTML d'un exercice et la définition JSON de ses vérificateurs."""

    def __init__(self, uid):
        self.uid = uid
        self.defs = []

    def nom(self, n):
        return "%s__%s" % (self.uid, n)

    def options(self, name, options, miroir=None):
        h = ['<div class="options">']
        for i, (val, lib) in enumerate(options):
            ident = "%s-%d" % (name, i)
            extra = (' data-miroir="%s" data-texte="%s"' % (miroir, e(lib))) if miroir else ""
            h.append('<label class="option" for="%s"><input type="radio" id="%s" name="%s" value="%s"%s>'
                     '<span>%s</span></label>' % (ident, ident, name, e(val), extra, lib))
        h.append("</div>")
        return "".join(h)

    def choix(self, w):
        name = self.nom(w["name"])
        self.defs.append({"type": "choix", "name": name, "bonne": w["bonne"],
                          "retours": w.get("retours", {}), "indice": w.get("indice")})
        return ('<fieldset class="qcm-groupe"><legend>%s <span class="encoche" data-pour="%s"></span></legend>%s</fieldset>'
                % (w["legende"], name, self.options(name, w["options"])))

    def cases(self, w):
        name = self.nom(w["name"])
        toutes = [v for v, _ in w["options"]]
        self.defs.append({"type": "cases", "name": name, "toutes": toutes, "bonnes": w["bonnes"],
                          "retours": w.get("retours", {}), "indice": w.get("indice")})
        h = ['<fieldset class="qcm-groupe"><legend>%s <span class="note">(plusieurs réponses possibles)</span></legend><div class="options">' % w["legende"]]
        for i, (val, lib) in enumerate(w["options"]):
            ident = "%s-%d" % (name, i)
            h.append('<label class="option" for="%s"><input type="checkbox" id="%s" name="%s" value="%s">'
                     '<span>%s <span class="encoche" data-pour="%s::%d"></span></span></label>'
                     % (ident, ident, name, e(val), lib, name, i))
        h.append("</div></fieldset>")
        return "".join(h)

    def classer(self, w):
        items = []
        h = []
        if w.get("intro"):
            h.append("<div>%s</div>" % w["intro"])
        # 08/11/2026 (révision des trois thèmes, la charge de lecture) : trois items ou plus qui partagent trois
        # catégories ou plus se lisent EN GRILLE — les catégories écrites une fois, lettrées A, B, C ; chaque item, une
        # rangée de lettres. La valeur de chaque bouton ne change pas (vérification, sauvegarde, bancs) ; le texte
        # entier est dans son `aria-label`. Sans grille, six questions à cinq réponses écrivaient trente réponses.
        grille = len(w["items"]) >= 3 and len(w["categories"]) >= 3 and not w.get("sans_grille")
        if grille:
            h.append('<div class="cles-grille"><p class="cles-titre">Les réponses possibles — choisis une lettre pour '
                     'chaque ligne&nbsp;:</p><ol>%s</ol></div>'
                     % "".join("<li><b>%s</b>%s</li>" % (LETTRES[k], lib) for k, (_, lib) in enumerate(w["categories"])))
        for i, (lib, bonne, indice) in enumerate(w["items"]):
            name = self.nom("%s_%d" % (w["name"], i))
            items.append({"name": name, "bonne": bonne, "indice": indice})
            opts = self.options_grille(name, w["categories"]) if grille else self.options(name, w["categories"])
            # règle d'or n°335 : hors grille, chaque item porte sa question (le gabarit `question` du widget)
            leg = w["question"] % lib if (w.get("question") and not grille and "?" not in lib) else lib
            h.append('<fieldset class="qcm-groupe%s"><legend>%s <span class="encoche" data-pour="%s"></span></legend>%s</fieldset>'
                     % (" qcm-grille" if grille else "", leg, name, opts))
        self.defs.append({"type": "classer", "items": items})
        return "".join(h)

    def options_grille(self, name, options):
        """les boutons d'une rangée de grille : la lettre à l'écran, le texte entier pour le lecteur d'écran"""
        h = ['<div class="options options-grille">']
        for i, (val, lib) in enumerate(options):
            ident = "%s-%d" % (name, i)
            clair = html.unescape(re.sub(r"<[^>]+>", "", lib)).strip()
            h.append('<label class="option" for="%s" title="%s"><input type="radio" id="%s" name="%s" value="%s" '
                     'aria-label="%s"><span>%s</span></label>'
                     % (ident, e(clair), ident, name, e(val), e("%s — %s" % (LETTRES[i], clair)), LETTRES[i]))
        h.append("</div>")
        return "".join(h)

    def liste(self, w):
        name = self.nom(w["name"])
        self.defs.append({"type": "liste", "name": name, "min": w["min"], "attendus": w["attendus"],
                          "refuses": w.get("refuses", []), "inconnu": w.get("inconnu"), "vide": w.get("vide")})
        h = ['<label class="champ" for="%s">%s <span class="encoche" data-pour="%s"></span></label>' % (name, w["label"], name),
             '<textarea id="%s" name="%s" rows="%d" spellcheck="true"></textarea>' % (name, name, w.get("lignes", 6))]
        if w.get("intro"):
            h.insert(0, "<div>%s</div>" % w["intro"])
        if w.get("etayage"):
            h.append(self.etayage(w["etayage"]))
        return "".join(h)

    def texte(self, w):
        name = self.nom(w["name"])
        crit = [{"motifs": c["motifs"], "min": c.get("min", 1), "manque": c["manque"]} for c in w["criteres"]]
        self.defs.append({"type": "texte", "name": name, "criteres": crit, "minCar": w.get("minCar", 12),
                          "interdits": w.get("interdits", []), "vide": w.get("vide")})
        miroir = (' data-miroir="%s"' % w["miroir"]) if w.get("miroir") else ""
        h = ['<label class="champ" for="%s">%s <span class="encoche" data-pour="%s"></span></label>' % (name, w["label"], name),
             '<textarea id="%s" name="%s" rows="%d" spellcheck="true"%s></textarea>' % (name, name, w.get("lignes", 3), miroir)]
        if w.get("intro"):
            h.insert(0, "<div>%s</div>" % w["intro"])
        h.append('<div class="note">Ce que je regarde dans ta réponse&nbsp;:<ul>')
        for i, c in enumerate(w["criteres"]):
            h.append('<li>%s <span class="encoche" data-pour="%s::%d"></span></li>' % (c["label"], name, i))
        h.append("</ul></div>")
        if w.get("etayage"):
            h.append(self.etayage(w["etayage"]))
        return "".join(h)

    def slots(self, w):
        defs = []
        h = []
        # n°386 (10/12/2026, clé de voûte « Le schéma est la question ») : quand les cases sont dans le dessin (`cible`),
        # l'élève y pose ses étiquettes lui-même (_outils/schema_a_completer/) ; les boutons restent dessous, comme données
        # (le widget l'annonce par `sac=True` : le FAST d'abord, décision de Pascal ; les autres dessins pourront suivre)
        sac = bool(w.get("sac")) and any(s.get("cible") for s in w["slots"]) and "schema-vivant" in (w.get("intro") or "")
        if sac:
            conf = {"auto": "miroir", "nom": "Les cases en pointillés du schéma, à compléter avec les étiquettes"}
            if w.get("lecture"):
                conf["lecture"] = w["lecture"]
            if w.get("sac_propres"):
                conf["propres"] = True
            h.append("<div class=\"sac\" data-sac='%s'>" % json.dumps(conf, ensure_ascii=False).replace("&", "&amp;").replace("'", "&#39;"))
        if w.get("intro"):
            h.append("<div>%s</div>" % w["intro"])
        if sac:
            h.append('<div class="sac-questions">')
        for s in w["slots"]:
            name = self.nom(s["name"])
            defs.append({"name": name, "bonnes": s["bonnes"], "groupe": s.get("groupe"), "indice": s.get("indice")})
            # règle d'or n°335 (15/11/2026) : une consigne par question — chaque case dit ce qu'on y pose
            leg = s["legende"] if "?" in s["legende"] else (s.get("question") or w.get("question") or "%s&nbsp;: quelle étiquette y poses-tu&nbsp;?") % s["legende"]
            h.append('<fieldset class="qcm-groupe"><legend>%s <span class="encoche" data-pour="%s"></span></legend>%s</fieldset>'
                     % (leg, name, self.options(name, [(o, o) for o in s["options"]], miroir=s.get("cible"))))
        if sac:
            h.append("</div></div>")
        self.defs.append({"type": "slots", "slots": defs})
        return "".join(h)

    def tableau(self, w):
        """Un tableau (cahier des charges, tableau de critères) qui se complète dans ses cases.

        Chaque case est soit un texte donné (une chaîne), soit un menu déroulant (un dict) :
          options   [(valeur, libellé)] — ou `menu` : le nom d'une liste de `w["menus"]`, partagée par plusieurs cases ;
          bonne     la valeur juste ;
          retours   {valeur fausse : pourquoi elle ne va pas} — affiché sous la case après « Vérifier » ;
          indice    le retour d'une valeur fausse qui n'a pas le sien (facultatif) ;
          avant / apres  un texte posé dans la case, avant ou après le menu (« (la cuve) »).
        Une ligne : {"nom": "Ligne 3, la cuve", "cases": [...]}. Le nom de chaque menu, pour le lecteur
        d'écran, est « <nom de la ligne> — <colonne> ». Facultatifs : `intro` et `note` (au-dessus et
        au-dessous du tableau), `legende` (la légende du tableau), `largeurs` (une par colonne, en %),
        `vide` (le message quand rien n'est choisi).
        Un menu par case à faire réfléchir : une case qui ne demande rien reste un texte."""
        menus = w.get("menus", {})
        cols = w["colonnes"]
        cases = []
        h = ['<div class="tableau-menus">']
        if w.get("intro"):
            h.append("<div>%s</div>" % w["intro"])
        h.append('<div class="defile"><table class="cdcf">')
        if w.get("legende"):
            h.append("<caption>%s</caption>" % w["legende"])
        if w.get("largeurs"):          # en %, une par colonne : le tableau ne bouge pas quand l'élève choisit
            if len(w["largeurs"]) != len(cols):
                raise SystemExit("Tableau %s : %d largeurs pour %d colonnes" % (w["name"], len(w["largeurs"]), len(cols)))
            h.append("<colgroup>%s</colgroup>" % "".join('<col style="width:%s%%">' % x for x in w["largeurs"]))
        h.append("<thead><tr>%s</tr></thead><tbody>" % "".join('<th scope="col">%s</th>' % c for c in cols))
        for i, ligne in enumerate(w["lignes"]):
            if len(ligne["cases"]) != len(cols):
                raise SystemExit("Tableau %s, ligne %d : %d cases pour %d colonnes" % (w["name"], i + 1, len(ligne["cases"]), len(cols)))
            h.append("<tr>")
            for j, (col, c) in enumerate(zip(cols, ligne["cases"])):
                col_txt = html.unescape(re.sub(r"<[^>]+>", "", col)).strip()
                if isinstance(c, str):
                    h.append('<td data-col="%s">%s</td>' % (e(col_txt), c))
                    continue
                name = self.nom("%s_%d_%d" % (w["name"], i, j))
                opts = menus[c["menu"]] if "menu" in c else c["options"]
                valeurs_ok = [v for v, _ in opts]
                if c["bonne"] not in valeurs_ok:
                    raise SystemExit("Tableau %s, ligne %d, colonne %s : la bonne réponse %r n'est pas une option"
                                     % (w["name"], i + 1, col_txt, c["bonne"]))
                inconnus = set(c.get("retours", {})) - set(valeurs_ok)
                if inconnus:
                    raise SystemExit("Tableau %s, ligne %d, colonne %s : retours pour des options absentes %s"
                                     % (w["name"], i + 1, col_txt, sorted(inconnus)))
                cases.append({"name": name, "bonne": c["bonne"], "indice": insecables(c.get("indice")),
                              "retours": {k: insecables(v) for k, v in c.get("retours", {}).items()}})
                nom_lu = "%s — %s" % (html.unescape(re.sub(r"<[^>]+>", "", ligne["nom"])), col_txt)
                sel = ['<select id="%s" name="%s" aria-label="%s" aria-describedby="%s-retour">' % (name, name, e(nom_lu), name),
                       '<option value="">— choisir —</option>']
                for v, lib in opts:
                    sel.append('<option value="%s">%s</option>' % (e(v), e(html.unescape(re.sub(r"<[^>]+>", "", lib)))))
                sel.append("</select>")
                # les plus longs mots des options (dans le cadre du menu) et des retours (à leur taille, sous le menu)
                # (les retours, comme dans la case : avec leurs espaces insécables)
                retours_possibles = [insecables(x) for x in list(c.get("retours", {}).values()) + [c.get("indice") or ""]]
                h.append('<td data-col="%s" class="case-menu">%s<span class="menu-case">%s<span class="menu-vu" aria-hidden="true"></span>'
                         '<span class="menu-mesure" aria-hidden="true">%s</span>'
                         '<span class="menu-fleche" aria-hidden="true">▾</span></span>%s<span class="encoche" data-pour="%s"></span>'
                         '<span class="retour-case" id="%s-retour" data-pour="%s"></span>'
                         '<span class="retour-mesure" aria-hidden="true">%s</span></td>'
                         % (e(col_txt), ('<span class="case-texte">%s</span> ' % c["avant"]) if c.get("avant") else "", "".join(sel),
                            e("\n".join(mots_longs([lib for _, lib in opts]))),
                            (' <span class="case-texte">%s</span>' % c["apres"]) if c.get("apres") else "", name, name, name,
                            e("\n".join(mots_longs(retours_possibles)))))
            h.append("</tr>")
        h.append("</tbody></table></div>")
        if w.get("note"):
            h.append("<div>%s</div>" % w["note"])
        h.append("</div>")
        self.defs.append({"type": "tableau", "name": self.nom(w["name"]), "cases": cases, "vide": w.get("vide")})
        return "".join(h)

    def menus(self, w):
        """Des menus posés dans les cases d'un schéma (la bête à cornes vide) : quand le dessin est assez large, chaque
        menu est dans sa case ; sinon, les menus passent sous le dessin et le choix s'écrit dans la case (miroir, kit.js).
        « Vérifier » écrit sous le dessin, avec le repère de la case, ✔ et pourquoi, ou ✘ et le retour propre à l'option
        choisie : un retour par option fausse de chaque menu, exigé ici. Champs : `schema` (le SVG et ses cases vivantes),
        `cadre` (le viewBox : x0, y0, largeur, hauteur), `cases` [dict(name, cible, x, y, l — centre et largeur du menu,
        en unités du dessin —, repere, legende, options [(valeur, libellé)], bonne, ok, retours {valeur fausse : pourquoi})],
        `papier` (la consigne sur la feuille imprimée), `intro`, `vide`."""
        x0, y0, larg, haut = w["cadre"]
        cases, ctrl, retours = [], [], []
        for c in w["cases"]:
            name = self.nom(c["name"])
            valeurs_ok = [v for v, _ in c["options"]]
            if c["bonne"] not in valeurs_ok:
                raise SystemExit("Menus %s, case %s : la bonne réponse n'est pas une option" % (w["name"], c["name"]))
            sans = [v for v in valeurs_ok if v != c["bonne"] and v not in c.get("retours", {})]
            if sans:
                raise SystemExit("Menus %s, case %s : options fausses sans retour %s" % (w["name"], c["name"], sans))
            cases.append({"name": name, "bonne": c["bonne"], "ok": insecables(c.get("ok")), "indice": c.get("indice"),
                          "retours": {k: insecables(v) for k, v in c.get("retours", {}).items()}})
            opts = '<option value="">— choisir —</option>' + "".join(
                '<option value="%s">%s</option>' % (e(v), e(lib)) for v, lib in c["options"])
            ctrl.append('<div class="ms-case" data-pour="%s" style="--x:%.2f%%;--y:%.2f%%;--l:%.2f%%">'
                        '<label class="ms-etiquette" for="%s">%s %s</label><span class="ms-menu">'
                        '<select id="%s" name="%s" data-miroir="%s" aria-describedby="%s-retour">%s</select>'
                        '<span class="encoche" data-pour="%s"></span></span></div>'
                        % (name, (c["x"] - x0) / larg * 100, (c["y"] - y0) / haut * 100, c["l"] / larg * 100,
                           name, c["repere"], c["legende"], name, name, c["cible"], name, opts, name))
            retours.append('<li><b>%s</b> <span class="retour-case" id="%s-retour" data-pour="%s"></span></li>'
                           % (c["repere"], name, name))
        self.defs.append({"type": "menus", "cases": cases, "vide": w.get("vide")})
        h = ["<div>%s</div>" % w["intro"]] if w.get("intro") else []
        h.append('<div class="menus-schema"><div class="ms-dessin">%s%s</div>' % (w["schema"], "".join(ctrl)))
        h.append('<ol class="ms-retours" aria-live="polite">%s</ol>' % "".join(retours))
        if w.get("papier"):
            h.append('<p class="ms-papier">%s</p>' % w["papier"])
        h.append("</div>")
        return "".join(h)

    def croquis(self, w, cle):
        name = self.nom(w["name"])
        self.defs.append({"type": "croquis", "name": name, "cle": cle, "minTraits": w.get("minTraits", 4),
                          "checklist": [c for c in w["checklist"]], "vide": w.get("vide")})
        h = ['<p class="champ" id="%s-lab"><b>%s</b> <span class="encoche" data-pour="%s"></span></p>' % (name, w["label"], name),
             '<div class="croquis-boite">',
             '<div class="croquis-outils" role="toolbar" aria-label="Outils du croquis">',
             '<button type="button" class="btn" data-outil="crayon" aria-pressed="true">✏ Crayon fin</button>',
             '<button type="button" class="btn" data-outil="epais" aria-pressed="false">🖊 Trait épais</button>',
             '<button type="button" class="btn" data-outil="rouge" aria-pressed="false">🔴 Crayon rouge (cotes, flèches)</button>',
             '<button type="button" class="btn" data-outil="gomme" aria-pressed="false">🧽 Gomme</button>',
             '<button type="button" class="btn ghost" data-action="annuler">↶ Annuler le dernier trait</button>',
             '<button type="button" class="btn ghost" data-action="effacer">🗑 Tout effacer</button>',
             '</div>',
             '<canvas class="croquis-zone" width="760" height="440" data-cle-croquis="%s__croquis" '
             'aria-labelledby="%s-lab" role="img" tabindex="0">Zone de dessin</canvas>' % (cle, name),
             '</div>',
             '<label class="champ" for="%s_desc">Si tu ne peux pas dessiner à l\'écran&nbsp;: décris ton croquis en mots '
             '(ce que l\'on voit, où, avec quelles légendes)</label>' % name,
             '<textarea id="%s_desc" name="%s_desc" rows="3"></textarea>' % (name, name),
             self.etayage(["Au centre de mon croquis, on voit …", "Les légendes nomment …", "La flèche montre …"]),
             '<fieldset class="qcm-groupe"><legend>Relis ton croquis&nbsp;: coche ce qui y est vraiment.</legend><div class="options">']
        for i, c in enumerate(w["checklist"]):
            ident = "%s_check-%d" % (name, i)
            h.append('<label class="option" for="%s"><input type="checkbox" id="%s" name="%s_check" value="%d"><span>%s</span></label>'
                     % (ident, ident, name, i, c))
        h.append("</div></fieldset>")
        return "".join(h)

    def etayage(self, amorces):
        return ('<details class="etayage"><summary>🪜 Version étayée : des débuts de phrase pour t\'aider</summary><ul>%s</ul></details>'
                % "".join("<li>%s</li>" % a for a in amorces))


def mots_longs(textes, n=5):
    """Les n plus longs mots (ce qui ne se coupe pas : entre deux espaces) des options, ou des retours, d'un menu.
    Posés, cachés, dans la case (.menu-mesure, .retour-mesure), un par ligne, ils lui donnent dès le départ la largeur du
    plus long : le navigateur mesure chacun avec la vraie police, la colonne s'élargit s'il le faut, et le tableau ne
    bouge plus ensuite."""
    vus = []
    for t in textes:
        brut = html.unescape(re.sub(r"<[^>]+>", " ", t or ""))
        for m in re.split(r"[ \t\r\n]+", brut):
            if m and m not in vus:
                vus.append(m)
    return sorted(vus, key=len, reverse=True)[:n]


def insecables(t):
    """Un retour affiché dans une case étroite : les guillemets et les signes doubles ne restent pas seuls en bout de ligne."""
    if not t:
        return t
    t = t.replace("« ", "« ").replace(" »", " »")
    return re.sub(r" ([:;?!])", " \\1", t)


def figure(doc, base_rel=""):
    """Un document lu par l'élève : SVG dans la page, ou image du dossier Images/."""
    h = ['<figure class="figure">']
    if doc.get("svg"):
        h.append(doc["svg"])
    else:
        h.append('<img src="%s%s" alt="%s" loading="lazy">' % (base_rel, doc["src"], e(doc["alt"])))
    if doc.get("legende"):
        h.append("<figcaption>%s <span class=\"note\">(clique sur l'image pour l'agrandir)</span></figcaption>" % doc["legende"])
    h.append("</figure>")
    if doc.get("description"):
        h.append('<details class="description"><summary>📝 Ce que montre le schéma, en mots</summary>%s</details>' % doc["description"])
    return "".join(h)


def correction_demo(lignes):
    h = ['<div class="demo">']
    for l in lignes:
        if isinstance(l, tuple):
            genre, contenu = l
        else:
            genre, contenu = "ligne", l
        h.append('<div class="ligne%s">%s</div>' % (" conclusion" if genre == "conclusion" else "", contenu))
    h.append("</div>")
    return "".join(h)


def mots(liste):
    if not liste:
        return ""
    return ('<details class="mots"><summary>📖 Les mots de cet exercice</summary><dl>%s</dl></details>'
            % "".join("<dt>%s</dt><dd>%s</dd>" % (m, d) for m, d in liste))


def libelles(exercices, premier=1):
    """Le nom de chaque exercice, dans l'ordre : « Exercice 1 », « Exercice 2 »… ; un exercice qui porte une
    `etiquette` (« 🧠 Rappel », « Pour commencer ») garde la sienne et ne prend pas de numéro — les autres gardent ceux
    que les ouvertures et les séquences citent."""
    n, out = premier, []
    for ex in exercices:
        if ex.get("etiquette"):
            out.append(ex["etiquette"])
        else:
            out.append("Exercice %d" % n)
            n += 1
    return out


def portee_qcm(at):
    """« Il va de la 5e à la 3e » : les niveaux que le QCM de l'atelier sert vraiment (la pieuvre s'arrête en 4e ; le
    croquis et les exigences y commencent). Lu dans les niveaux de l'atelier, jamais recopié (21/12/2026)."""
    niveaux = sorted(at.NIVEAUX, reverse=True)
    return "Il va de la %s à la %s" % (niveaux[0], niveaux[-1])


def niveau_aria(balise, niveau):
    """` aria-level="N"` quand le niveau du titre dans la page n'est pas celui de sa balise, sinon rien.
    Une incrustation se pose sous le titre qui la précède dans la séquence : son titre ne peut descendre que d'un
    niveau (axe-core `heading-order`, refusé page ouverte depuis le 26/11/2026). La balise, donc le style, ne change
    pas : seul le niveau lu par un lecteur d'écran est corrigé, comme dans les pages (PR #925, #927, #929)."""
    return ' aria-level="%d"' % niveau if niveau and niveau != int(balise[1]) else ""


def suffixer_ids(html, suffixe):
    """Une copie d'un morceau de page dont chaque `id` (et chaque renvoi à lui : `url(#…)`, `href="#…"`,
    `aria-labelledby`, `aria-describedby`, `for`) porte un suffixe — deux schémas identiques dans la page ne partagent
    alors ni leurs flèches (leurs marqueurs SVG), ni leurs titres."""
    ids = set(re.findall(r'\bid="([^"]+)"', html))
    if not ids:
        return html
    nouv = lambda x: x + suffixe if x in ids else x  # noqa: E731
    html = re.sub(r'\bid="([^"]+)"', lambda m: 'id="%s"' % nouv(m.group(1)), html)
    html = re.sub(r'url\(#([^)\s]+)\)', lambda m: "url(#%s)" % nouv(m.group(1)), html)
    html = re.sub(r'((?:xlink:)?href)="#([^"]+)"', lambda m: '%s="#%s"' % (m.group(1), nouv(m.group(2))), html)
    html = re.sub(r'\b(aria-labelledby|aria-describedby|for)="([^"]+)"',
                  lambda m: '%s="%s"' % (m.group(1), " ".join(nouv(x) for x in m.group(2).split())), html)
    return html


def epingle(ex, uid, base_img=""):
    """Règle d'or n°375 (28/11/2026) : « quand je regarde les questions, je ne me souviens plus du contexte… parce que
    ce n'est pas dans la même fenêtre » (Pascal). Un exercice de l'atelier fait 2 000 px au téléphone, et son document
    est souvent plus haut que la fenêtre : aucune place ne le met à côté de toutes ses questions. Il est donc épinglé :
    un dépliant collé en haut de l'écran tant que l'élève est dans les questions de l'exercice — la situation et le
    document s'y rouvrent sur place, sans remonter, à côté de la question. Fermé au départ (le document est juste
    au-dessus) ; un `<details>`, donc sans JavaScript aussi ; caché à l'impression et en mode mission, où chaque écran
    de question montre déjà la ressource de l'exercice, ouverte (n°331). Rien de neuf dedans : la copie de
    la situation et des documents de l'exercice, mot pour mot (n°341)."""
    docs = ex.get("documents", [])
    # le document d'abord (c'est lui que les questions interrogent), puis le cas ; une étiquette d'une ligne au téléphone.
    # Un exercice sans document ni situation épingle sa consigne (les quatre familles d'interacteurs, par exemple).
    quoi = ("le cas et le document" if ex.get("intro") and docs else "le document" if docs else "le cas"
            if ex.get("intro") else "la consigne")
    corps = [figure(doc, base_img) for doc in docs]
    if ex.get("intro"):
        corps.append('<div>%s</div>' % ex["intro"])
    if not corps:
        corps.append('<div class="consigne">%s</div>' % ex["consigne"])
    return ('<details class="epingle" data-cas="epingle"><summary>📌 Revoir %s</summary>'
            # la copie défile dans sa boîte (50 % de l'écran au plus) : elle se prend au clavier (axe-core,
            # scrollable-region-focusable)
            '<div class="epingle-corps" tabindex="0" role="region" aria-label="%s, copie épinglée">%s</div></details>'
            % (quoi, quoi[0].upper() + quoi[1:], suffixer_ids("".join(corps), "-epingle")))


def exercice(ex, numero, uid, cle, base_img="", balise="h2", duree_au_titre=True, fiche_repliee=False, niveau=None,
             rapprocher=False):
    """Rend la carte d'un exercice ; renvoie (html, def_json).
    `balise` : le niveau du titre (h2 dans une page d'atelier, plus bas quand l'exercice est
    incrusté dans une activité de séquence). `niveau` (facultatif) : le niveau que le titre a dans la page, quand il
    n'est pas celui de la balise (`niveau_aria`).
    `fiche_repliee` : dans une séquence (incrustations.py), la fiche de l'exercice (objectif, compétence, ce que tu
    produis, durée) se range dans un dépliant fermé, comme la fiche de chaque activité (décision de Pascal du
    15/11/2026, _outils/replier_fiches_activite.py, qui écrit la même chose) ; la page d'atelier la garde ouverte.
    `rapprocher` (n°375, 28/11/2026 ; pages d'atelier et cahiers) : le document se pose juste au-dessus des questions,
    et la situation et le document s'épinglent pendant les questions (`epingle`). Une séquence ne le demande pas
    encore : son mode mission montre déjà la ressource à chaque question (n°331)."""
    r = Rendu(uid)
    corps = []
    for w in ex["widgets"]:
        t = w["type"]
        if t == "croquis":
            corps.append(r.croquis(w, cle))
        else:
            corps.append(getattr(r, t)(w))
    code = ex["code"]
    # numero=None : un exercice hors série (la piqûre de rappel du cahier des charges), titré sans « Exercice N — » ;
    # numero texte, ou une « etiquette » dans l'exercice (« Pour commencer », « 🧠 Rappel ») : elle remplace « Exercice N ».
    if numero is None and not ex.get("etiquette"):
        titre_ex = ex["titre"]
    else:
        nom_ex = numero if isinstance(numero, str) else (ex.get("etiquette") or "Exercice %d" % numero)
        titre_ex = "%s — %s" % (nom_ex, ex["titre"])
    fiche = ('<div class="meta"><b>🎯 Objectif&nbsp;:</b> %s<br><b>🧩 Compétence&nbsp;:</b> <span title="%s" aria-label="%s : %s">%s</span>'
             '<br><b>✍ Ce que tu produis&nbsp;:</b> %s%s</div>'
             % (ex["objectif"], e(formulation(code)), e(code), e(formulation(code)), e(code), ex["production"],
                "" if duree_au_titre else "<br><b>Durée&nbsp;:</b> environ %d minutes, comptées dans celle de l'activité." % ex["duree"]))
    if fiche_repliee:
        fiche = ('<details class="fiche-activite"><summary>🗂 La fiche de l\'exercice : objectif, compétence, ce que tu produis%s'
                 '</summary>%s</details>' % ("" if duree_au_titre else ", durée", fiche))
    h = ['<section class="card exercice" id="%s" data-exo="%s" data-cle="%s" aria-labelledby="%s-titre">' % (uid, uid, cle, uid),
         ('<%s id="%s-titre"%s>%s <span class="note">(≈ %d min)</span></%s>'
          % (balise, uid, niveau_aria(balise, niveau), titre_ex, ex["duree"], balise))
         if duree_au_titre else ('<%s id="%s-titre"%s>%s</%s>' % (balise, uid, niveau_aria(balise, niveau), titre_ex, balise)),
         fiche,
         mots(ex.get("mots"))]
    # Règle d'or n°375 (28/11/2026) : le document se lit dans la même fenêtre que les questions qu'il sert. Il venait
    # avant la situation, la consigne et le critère — 500 à 900 px au téléphone le séparaient de la première question.
    # Dans une page d'atelier (`rapprocher`), il se pose juste au-dessus d'elle (n°331 : la question juste dessous).
    if not rapprocher:
        for doc in ex.get("documents", []):
            h.append(figure(doc, base_img))
    if ex.get("intro"):
        h.append('<div>%s</div>' % ex["intro"])
    h.append('<div class="consigne">%s</div>' % ex["consigne"])
    if ex.get("critere"):
        h.append('<p class="critere"><b>✅ Tu as réussi si…</b> %s</p>' % ex["critere"])
    if rapprocher:
        for doc in ex.get("documents", []):
            h.append(figure(doc, base_img))
        h.append(epingle(ex, uid, base_img))
    h.extend(corps)
    h.append('<p><button type="button" class="btn verifier">✔ Vérifier mes réponses</button></p>')
    h.append('<div class="retour" data-retour aria-live="polite"></div>')
    aides = ex.get("aides", [])
    if aides:
        h.append('<details class="aide"><summary>💡 Aide 1 — pour démarrer</summary>%s</details>' % aides[0])
    if len(aides) > 1:
        jumeau = ""
        if ex.get("jumeau"):
            jumeau = ('<div class="critere"><b>🔁 Exercice jumeau, à faire seul ensuite&nbsp;:</b> %s</div>' % ex["jumeau"]["consigne"])
            jumeau += ('<label class="champ" for="%s__jumeau">Ma réponse à l\'exercice jumeau</label>'
                       '<textarea id="%s__jumeau" name="%s__jumeau" rows="2"></textarea>'
                       '%s<details class="correction"><summary>🔍 Correction de l\'exercice jumeau</summary>%s</details>'
                       % (uid, uid, uid, r.etayage(ex["jumeau"].get("amorces", ["Dans cette nouvelle situation, je pose la même question que dans l'aide 2 : …",
                                                                                    "Ma réponse : … parce que …"])), ex["jumeau"]["correction"]))
        h.append('<details class="aide"><summary>💡 Aide 2 — le raisonnement pas à pas</summary>%s%s</details>' % (aides[1], jumeau))
    h.append('<details class="correction"><summary>🔍 La correction complète, et pourquoi</summary>%s</details>'
             % correction_demo(ex["correction"]))
    if ex.get("retenir"):
        h.append('<p class="retenir"><b>📌 À retenir&nbsp;:</b> %s</p>' % ex["retenir"])
    if ex.get("piege"):
        h.append('<p class="piege"><b>⚠ Le piège classique&nbsp;:</b> %s</p>' % ex["piege"])
    h.append("</section>")
    return "".join(h), {"cle": cle, "widgets": r.defs}


# ─────────────────────────────────────────────────────────────────────────────
# La page d'atelier d'un niveau
# ─────────────────────────────────────────────────────────────────────────────
def entete(titre_onglet, description, css_extra=""):
    return ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="UTF-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="description" content="%s">\n<title>%s</title>\n<style>\n%s%s</style>\n'
            # sans JavaScript, les onglets ne s'ouvrent pas : tous les panneaux restent lisibles, l'un sous l'autre
            '<noscript><style>.panneau[hidden]{display:block}.onglets{display:none}</style></noscript>\n</head>\n'
            % (e(description), e(titre_onglet), KIT_CSS, css_extra))


def _replier_outil():
    """L'outil du dépôt pour la n°298 amendée — une seule source, importée (même geste que la loupe)."""
    src = (DEPOT / "_outils" / "replier_referentiel.py").read_text(encoding="utf-8")
    ns = {"__file__": str(DEPOT / "_outils" / "replier_referentiel.py")}
    exec(compile(src.split('\nif __name__ == "__main__":')[0], "replier_referentiel", "exec"), ns)
    return ns


EMPILE_CSS = ("@media (max-width:600px){table.empile thead{position:absolute;width:1px;height:1px;overflow:hidden;"
              "clip:rect(0 0 0 0);white-space:nowrap}table.empile,table.empile tbody,table.empile tr,table.empile td{display:block;"
              "width:100%}table.empile tr{border:1px solid #2f5695;border-radius:8px;margin:0 0 10px}table.empile td{border:none;"
              "border-top:1px solid rgba(47,86,149,.45);padding:5px 10px}table.empile tr>td:first-child{border-top:none}"
              "table.empile td::before{content:attr(data-label) \" : \";font-weight:700;color:var(--sub)}}")
"""Un tableau qui s'empile sur téléphone (26/11/2026) : à 390 px, les tableaux à cinq colonnes des synthèses professeur
défilaient de 120 à 200 px, sans clavier (axe-core `scrollable-region-focusable`) — et ce qui défile est caché
(n°364). Sous 600 px, chaque ligne devient une carte ; chaque case dit sa colonne (`data-label`). L'en-tête reste
lu par un lecteur d'écran. Au-delà de 600 px, et sur papier, rien ne change."""


def ligne_empilee(entetes, cases):
    """Une ligne de tableau dont chaque case porte le nom de sa colonne (`data-label`, voir EMPILE_CSS)."""
    return "<tr>%s</tr>" % "".join('<td data-label="%s">%s</td>' % (e(t), c) for t, c in zip(entetes, cases))


def tableau_referentiel(at, empile=False):
    """Le référentiel de l'atelier, mot pour mot : la même table pour la synthèse professeur et,
    repliée, pour la page élève (n°298 amendée, 07/11/2026). `empile` : la table s'empile sur téléphone (synthèse
    professeur, qui porte EMPILE_CSS) ; la page élève garde la sienne, que `kit.js` rend atteignable au clavier."""
    entetes = ("Code", "Formulation", "Domaines du socle")
    h = ['<div class="defile"><table%s><thead><tr><th scope="col">Code</th><th scope="col">Formulation</th>'
         '<th scope="col">Domaines du socle</th></tr></thead><tbody>' % (' class="empile"' if empile else "")]
    for niv, N in at.NIVEAUX.items():
        for c in N["codes"]:
            texte, socle = REFERENTIEL[c]
            h.append(ligne_empilee(entetes, (e(c), e(texte), e(socle))) if empile
                     else "<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (e(c), e(texte), e(socle)))
    h.append("</tbody></table></div>")
    return "".join(h)


def referentiel_replie(at):
    """Le dépliant fermé sous les étiquettes : la table, puis la phrase BO / codification dans les
    mots de l'index (règle n°309 : l'élève lit le savoir, pas la fabrique)."""
    corps = (tableau_referentiel(at)
             + "<p><small>Référence normative&nbsp;: programme de technologie du cycle 4, BO n°9 du 29 février 2024. "
               "Codification opérationnelle&nbsp;: les codes (5e_C2.1…) servent à ranger les séquences&nbsp;; "
               "ils ne viennent pas du programme officiel.</small></p>")
    return _replier_outil()["envelopper"](corps, "📚 Le référentiel de l'atelier — en toutes lettres")


def loupe():
    """L'agrandisseur d'images du site (images et schémas), recopié tel quel."""
    src = (DEPOT / "theme-3-creation-conception-realisation-innovations" / "audit" / "loupe.py").read_text(encoding="utf-8")
    ns = {}
    exec(compile(src.split("\ndef injectable")[0], "loupe", "exec"), ns)
    return ns["BLOC"]


LOUPE = loupe()


def fin_page(donnees):
    return ('<script type="application/json" id="donnees-page">%s</script>\n<script>\n%s%s</script>\n%s</body>\n</html>\n'
            % (json.dumps(donnees, ensure_ascii=False).replace("</", "<\\/"), KIT_JS, EPINGLE_JS, LOUPE))


def avant_de_commencer(liste, cle):
    h = ['<section class="card" data-cle="%s"><h2>🔄 Avant de commencer&nbsp;: ce que je vérifie</h2>' % cle,
         '<p>Coche ce que tu sais déjà faire. Pour ce qui n\'est pas encore en place, ouvre le lien&nbsp;: '
         'il te donne de quoi le rattraper en quelques minutes.</p><ul class="verif-liste">']
    for i, (texte, code, lien, libelle) in enumerate(liste):
        ident = "%s-%d" % (cle, i)
        h.append('<li><label for="%s"><input type="checkbox" id="%s" name="avant" value="%d"><span>%s '
                 '<span class="code">(%s)</span></span></label>' % (ident, ident, i, texte, e(code)))
        if lien:
            h.append('<div class="note">Pour le rattraper&nbsp;: <a href="%s">%s</a></div>' % (e(lien), libelle))
        h.append("</li>")
    h.append("</ul></section>")
    return "".join(h)


def bloc_cours(at, niv, lien=None, ouvert=False, niveau=None, cle=None):
    """L'encadré « 📘 Le cours » d'un niveau : COURS[niv] dans le module de données (facultatif).
    Ses intertitres sont des <h3> (style `.cours-corps h3`) ; `niveau` (facultatif) : le niveau qu'ils ont dans la
    page, quand le cours est incrusté sous un titre plus bas qu'un h2 (`niveau_aria`) ; `cle` (facultatif) : une autre
    entrée de COURS que le niveau (« 4e-lisible » : le seul passage utile, le cours entier étant déjà dans la séquence)."""
    cours = getattr(at, "COURS", {}).get(cle or niv)
    if not cours:
        return ""
    if niveau_aria("h3", niveau):
        cours = cours.replace("<h3>", "<h3%s>" % niveau_aria("h3", niveau))
    suite = ('<p class="note">Le cours complet, avec les schémas et les mots&nbsp;: <a href="%s">la synthèse</a>.</p>' % lien) if lien else ""
    return ('<details class="cours"%s><summary>📘 Le cours — ce qu\'il faut savoir</summary><div class="cours-corps">%s</div>%s</details>'
            % (" open" if ouvert else "", cours, suite))


def rappel_de_l_atelier(slug, niv):
    """La piqûre de rappel du cahier des charges posée en tête d'une page d'atelier, s'il y en a une."""
    import donnees_rappel_cdc as rc
    return next((r for r in rc.RAPPELS if r.get("atelier") == (slug, niv)), None)


def rappel_cdc(r, depuis_dossier, balise="h3", balise_exo="h4", fiche_repliee=False, niveau=None):
    """La piqûre de rappel du cahier des charges (règle n°317 : le tableau se complète par menus) : une section
    `.atelier-incruste`, avec ses propres données, que le kit lance comme un exercice incrusté — dans une séquence
    (incrustations.py) comme dans une page d'atelier. Les textes sont dans donnees_rappel_cdc.py."""
    import donnees_rappel_cdc as rc
    ex = rc.exercice(r)
    uid = "%s_%s" % (rc.COURT, r["id"].replace("-", "_"))
    cle = "rep_%s_%s" % (rc.SLUG, r["id"])
    sid = "incruste-%s-%s" % (rc.COURT, r["id"])
    # `niveau` (facultatif) : le niveau du titre du rappel dans la page ; l'exercice est un niveau plus bas
    carte, df = exercice(ex, None, uid, cle, balise=balise_exo, duree_au_titre=False, fiche_repliee=fiche_repliee,
                         niveau=niveau + int(balise_exo[1]) - int(balise[1]) if niveau else None)
    lecon = rel(depuis_dossier, RACINE_ATELIERS / rc.LECON[0]) + rc.LECON[1]
    h = ['<section class="card atelier-incruste rappel-cdc" id="%s" aria-labelledby="%s-titre">' % (sid, sid),
         '<%s id="%s-titre"%s>%s %s</%s>' % (balise, sid, niveau_aria(balise, niveau), rc.EMOJI, rc.TITRE, balise),
         '<p>%s</p>' % r["pourquoi"],
         '<p><b>Ce que dit un cahier des charges, en trois mots&nbsp;:</b> pour chaque fonction, un <b>critère</b>, un '
         '<b>niveau</b> et une <b>flexibilité</b>. Les mots de référence&nbsp;:</p>',
         # une liste, pas un tableau : elle se lit aussi bien au fond d'une activité, sur un téléphone
         '<ul class="mots-reference">%s</ul>' % "".join("<li><b>%s</b>&nbsp;: %s</li>" % m for m in rc.MOTS_REFERENCE),
         '<p class="note">%s La leçon complète, avec un cahier des charges entier à compléter&nbsp;: <a href="%s">%s</a>.</p>'
         % (rc.LECON[2], e(lecon), rc.LECON[3]),
         carte,
         '<script type="application/json">%s</script>' % json.dumps({"exercices": {uid: df}}, ensure_ascii=False).replace("</", "<\\/"),
         "</section>"]
    return "".join(h)


def page_atelier(at, niv, chemins):
    """at : module de données ; niv : '5e' ; chemins : dict des liens calculés."""
    N = at.NIVEAUX[niv]
    slug = at.SLUG
    page_id = "rep_%s_%s" % (slug, niv)
    codes = N["codes"]
    exos_html, defs, onglets, panneaux = [], {}, [], []
    total_min = sum(x["duree"] for x in N["exercices"])
    noms = libelles(N["exercices"])
    for i, ex in enumerate(N["exercices"]):
        uid = "%s_%s_%s" % (at.COURT, niv, ex["id"])
        cle = "rep_%s_%s_%s" % (slug, niv, ex["id"])
        h, d = exercice(ex, noms[i], uid, cle, rapprocher=True)
        defs[uid] = d
        onglets.append(('%s<span class="etat" id="onglet-etat-%s">à faire</span>' % (noms[i], uid), "p-" + uid))
        suivant_lib = noms[i + 1] if i + 1 < len(N["exercices"]) else "Pour finir"
        panneaux.append((h + '<p><button type="button" class="btn suivant" data-vers="%d">%s ›</button></p>'
                         % (i + 1, suivant_lib), "p-" + uid))
    # La piqûre de rappel du cahier des charges (donnees_rappel_cdc.py), en tête du premier onglet, avant l'exercice 1
    r = rappel_de_l_atelier(at.SLUG, niv)
    if r and panneaux:
        panneaux[0] = (rappel_cdc(r, RACINE_ATELIERS / slug, "h2", "h3") + panneaux[0][0], panneaux[0][1])
    # La clôture : à retenir → Bonus → Bilan → QCM
    fin = [cloture(at, niv, chemins)]
    onglets.append(('🏁 Pour finir<span class="etat">retenir, bonus, bilan</span>', "p-fin"))
    panneaux.append(("".join(fin), "p-fin"))

    titre = "%s %s" % (at.EMOJI, at.TITRE)
    # La ligne des compétences, juste sous le titre et la mission : au premier écran (règle d'or n°390, Pascal, 11/12/2026 :
    # « Partout elles doivent être impérativement à la première page »). `badges` : le mode mission part d'elle au premier
    # écran et le contrôle n°390 la lit ; `badge code` : chaque code ouvre sa bulle (n°388). Les styles restent ceux du kit.
    etq = ['<div class="badges etiquettes">',
           '<span class="etiquette niveau" title="Niveau de classe" aria-label="Niveau : %s">%s</span>' % (niv, niv)]
    for c in codes:
        etq.append('<span class="etiquette badge code" title="%s" aria-label="Compétence %s : %s">%s</span>' % (e(formulation(c)), e(c), e(formulation(c)), e(c)))
    etq.append('<span class="etiquette duree" title="Durée indicative de tous les exercices" aria-label="Durée indicative : environ %d minutes">⏱ ≈ %d min</span>' % (total_min, total_min))
    etq.append('<span class="etiquette" title="%s" aria-label="Représentation : %s">%s</span>' % (e(at.TITRE_COMPLET), e(at.TITRE_COMPLET), e(at.ETIQUETTE)))
    etq.append("</div>")
    h = [entete("Thème 1 · %s — Atelier : %s (%s)" % (niv, at.TITRE_COURT, " · ".join(codes)),
                "Atelier de %s : %s — exercices corrigés, %s." % (niv, at.TITRE_COURT, " · ".join(codes)),
                _replier_outil()["CSS"] + EPINGLE_CSS),   # la feuille du dépliant (n°298 amendée), sur la page élève seulement ; l'épinglé (n°375)
         '<body>\n<a class="evitement" href="#contenu">Aller au contenu</a>\n',
         navigation(chemins, niv),
         '<main id="contenu" class="page">',
         '<h1>%s</h1>' % titre,
         '<p class="mission">%s</p>' % N["mission"],
         "".join(etq),
         '<div class="toolbar"><button type="button" class="btn" id="btnImprimer">🖨 Imprimer</button>'
         '<button type="button" class="btn ghost" id="btnEffacer">🗑 Effacer ma sauvegarde</button>'
         '<button type="button" class="btn ghost" id="btnEssentiel" aria-pressed="false">🎯 Mode essentiel : désactivé</button></div>',
         '<p class="note" id="noteSauvegarde" style="text-align:center" aria-live="polite">Ton travail s\'enregistre tout seul dans ce navigateur.</p>',
         # Audit externe A05 (08/11/2026) : sur un poste partagé, l'élève suivant lit les réponses du précédent.
         '<p class="note" data-note="poste-partage" style="text-align:center">🖥️ <b>Ordinateur partagé</b> (salle de techno, CDI — le centre de documentation et d\'information)&nbsp;: '
         'un autre élève qui ouvre cette page sur la même session verra tes réponses.<br>Quand tu as fini&nbsp;: imprime en PDF '
         'si tu veux garder une trace, puis clique sur «&nbsp;🗑 Effacer ma sauvegarde&nbsp;».</p>']
    h.append(referentiel_replie(at))          # n°298 amendée : replié, fermé, sous les étiquettes
    # Ouverture (repliée à partir du 2e onglet)
    h.append('<details class="rappel-ouverture" open><summary>📖 Rappel : la situation et ton hypothèse</summary>')
    h.append(avant_de_commencer(N["avant"], page_id + "__avant"))
    h.append('<section class="card"><h2>🧭 %s</h2>%s</section>' % (N["situation_titre"], N["situation"]))
    h.append('<section class="card" data-cle="%s__hyp"><h2>💭 Ton hypothèse de départ</h2>'
             '<p><b>La question&nbsp;:</b> %s</p><label class="champ" for="%s__hyp_t">Ce que je pense avant les exercices</label>'
             '<textarea id="%s__hyp_t" name="hyp" rows="3"></textarea>%s</section>'
             % (page_id, N["question"], page_id, page_id, Rendu("x").etayage(N["hypothese_amorces"])))
    h.append("</details>")
    cours = bloc_cours(at, niv, chemins.get("synthese") if isinstance(chemins, dict) else None)
    if cours:
        h.append('<section class="card cours-carte">%s</section>' % cours)
    h.append('<div class="progression"><div class="barre" aria-hidden="true"><div id="barreProgression"></div></div>'
             '<p id="texteProgression" aria-live="polite"></p></div>')
    h.append('<div class="onglets" role="tablist" aria-label="Les exercices de l\'atelier">')
    for i, (lib, pid) in enumerate(onglets):
        h.append('<button type="button" class="onglet" role="tab" id="tab-%s" aria-controls="%s" aria-selected="%s" tabindex="%d">%s</button>'
                 % (pid, pid, "true" if i == 0 else "false", 0 if i == 0 else -1, lib))
    h.append("</div>")
    for i, (contenu, pid) in enumerate(panneaux):
        h.append('<section class="panneau" role="tabpanel" id="%s" aria-labelledby="tab-%s"%s>%s</section>'
                 % (pid, pid, "" if i == 0 else " hidden", contenu))
    h.append("</main>")
    h.append('<footer class="pied"><p>%s</p><p>Technologie cycle 4 · programme 2024 · page utilisable sans Internet · '
             'ton travail reste dans ce navigateur, rien n\'est envoyé.</p>%s\n</footer>' % (at.MENTION_FICTION, MENTION_LICENCE))
    h.append(fin_page({"page": page_id, "exercices": defs}))
    return "".join(h)


def navigation(chemins, niv):
    liens = ['<a href="%s">&#8962; Accueil</a>' % chemins["accueil"]]
    if chemins.get("sequence"):
        liens.append('<a href="%s">&#8592; Revenir à la séquence</a>' % chemins["sequence"])
    liens.append('<a href="%s">📒 Mon cahier de %s</a>' % (chemins["cahier"], niv))
    liens.append('<a href="%s">🧭 Toutes les représentations</a>' % chemins["carte"])
    if chemins.get("qcm"):
        liens.append('<a href="%s">🧠 Le QCM</a>' % chemins["qcm"])
    return '<nav id="navharm" aria-label="Navigation du site">%s</nav>\n' % "".join(liens)


def bonus_vivant(pid, i, b):
    """Un défi Bonus qui se fait à l'écran : des champs courts (`champs`) qui s'écrivent, à mesure, dans un schéma
    vivant (`schema`, ses cases nommées par `cible` ; le moteur des miroirs, comme pour les widgets `texte`).
    Les champs sont sauvegardés avec le Bonus. `ecran` dit le geste à l'écran ; `papier`, ce qui reste faisable sans
    JavaScript et sur la feuille imprimée (le schéma s'imprime, avec ce que l'élève a écrit)."""
    h = ['<div class="bonus-vivant">',
         '<div class="consigne-ecran">%s</div>' % b["ecran"],
         '<div class="consigne-papier">%s</div>' % b["papier"],
         # n°375 : les champs du défi s'écrivent dans ce schéma, juste au-dessus d'eux — c'est leur contexte
         '<figure class="figure schema-vivant" data-cas="schema">%s<figcaption>%s</figcaption></figure>' % (b["schema"], b["legende"]),
         '<div class="bonus-champs">']
    # un champ sans `groupe` (le centre) prend toute la largeur ; ceux d'un même `groupe` (une branche) vont dans un
    # cadre à son nom, et les cadres se rangent côte à côte, dans l'ordre des branches du schéma
    groupe, ouverts = None, False
    for c in b["champs"]:
        if c.get("groupe") != groupe:
            if groupe:
                h.append("</fieldset>")
            groupe = c.get("groupe")
            if groupe and not ouverts:
                h.append('<div class="bonus-branches">')
                ouverts = True
            if groupe:
                h.append('<fieldset class="bonus-branche"><legend>%s</legend>' % groupe)
        ident = "%s__bonus%d_%s" % (pid, i, c["name"])
        h.append('<div class="bonus-champ%s"><label class="champ" for="%s">%s</label>'
                 '<input type="text" id="%s" name="bonus%d_%s" data-miroir="%s" autocomplete="off" spellcheck="true"></div>'
                 % ("" if groupe else " large", ident, c["label"], ident, i, c["name"], c["cible"]))
    if groupe:
        h.append("</fieldset>")
    if ouverts:
        h.append("</div>")
    h.append("</div></div>")
    return "".join(h)


def cloture(at, niv, chemins):
    N = at.NIVEAUX[niv]
    pid = "rep_%s_%s" % (at.SLUG, niv)
    h = ['<section class="card"><h2>📌 À retenir de l\'atelier</h2>%s' % N["a_retenir"]]
    if chemins.get("synthese"):
        h.append('<p>📜 La trace à garder&nbsp;: <a href="%s">la synthèse de l\'atelier</a>, à imprimer ou à recopier.</p>' % chemins["synthese"])
    if chemins.get("synthese_prof"):
        h.append('<p class="note">🎓 Pour le professeur&nbsp;: <a href="%s">la synthèse professeur</a> (référentiel, déroulé, corrigés en bref).</p>' % chemins["synthese_prof"])
    h.append("</section>")
    # Bonus
    h.append('<section class="card bonus" data-cle="%s__bonus"><h2>🎁 Bonus (facultatif — hors parcours obligatoire)</h2>' % pid)
    for i, b in enumerate(N["bonus"]):
        h.append('<h3>Défi %d — %s</h3><div>%s</div>' % (i + 1, b["titre"], b["consigne"]))
        if b.get("champs"):
            h.append(bonus_vivant(pid, i, b))
        else:
            h.append('<label class="champ" for="%s__bonus%d">Ma réponse</label><textarea id="%s__bonus%d" name="bonus%d" rows="3"></textarea>'
                     % (pid, i, pid, i, i))
        h.append(Rendu("x").etayage(b.get("amorces", ["Je relis la question du défi : on me demande …", "Ma réponse : … parce que …"])))
        h.append('<details class="corrige-bonus"><summary>🔍 Voir la correction du défi %d</summary>%s</details>'
                 % (i + 1, correction_demo(b["correction"])))
    h.append("</section>")
    # Bilan
    h.append('<section class="card bilan" data-cle="%s__bilan"><h2>🏁 Bilan</h2>' % pid)
    h.append('<p><b>Retour à ton hypothèse.</b> La question était&nbsp;: %s</p>' % N["question"])
    h.append('<label class="champ" for="%s__bilan_h">Relis ton hypothèse de départ (onglet 1). Qu\'est-ce que tu gardes, qu\'est-ce que tu changes&nbsp;?</label>'
             '<textarea id="%s__bilan_h" name="bilan_h" rows="3"></textarea>' % (pid, pid))
    h.append(Rendu("x").etayage(["Au départ je pensais que… ; maintenant je sais que…",
                                 "Je garde l'idée que… parce que…",
                                 "Je change d'avis sur… : l'exercice … m'a montré que…"]))
    h.append('<label class="champ" for="%s__bilan_m">%s</label><textarea id="%s__bilan_m" name="bilan_m" rows="3"></textarea>'
             % (pid, N.get("metacognition", "Où as-tu hésité&nbsp;? Qu'est-ce que tu dois encore revoir, et comment vas-tu t'y prendre&nbsp;?"), pid))
    h.append(Rendu("x").etayage(["J'ai hésité entre … et … dans l'exercice …", "Je dois encore revoir … ; pour cela, je vais refaire …"]))
    h.append('<h3>Je me positionne</h3><p class="lsu-legende">Pour chaque compétence travaillée, choisis la phrase qui te ressemble aujourd\'hui. '
             'Ce n\'est pas une note&nbsp;: c\'est ce qui t\'aide, toi et ton professeur, à savoir quoi reprendre.</p>')
    for c in N["codes"]:
        name = "pos_%s" % c.replace(".", "_")
        # n°375 : la compétence est écrite dans la question, avec son code — elle se lit seule
        h.append('<fieldset class="qcm-groupe" data-cas="dans-la-question"><legend>%s <span class="note">(%s)</span>&nbsp;: où en suis-je&nbsp;?</legend><div class="options">'
                 % (avec_sigles(formulation(c)), e(c)))
        for j, niveau in enumerate(LSU):
            ident = "%s__%s-%d" % (pid, name, j)
            h.append('<label class="option" for="%s"><input type="radio" id="%s" name="%s" value="%d"><span>%s</span></label>'
                     % (ident, ident, name, j, niveau))
        h.append("</div></fieldset>")
    h.append("</section>")
    # QCM
    if chemins.get("qcm"):
        h.append('<section class="card"><h2>🧠 Prêt·e à t\'entraîner&nbsp;?</h2><p>Le QCM (questionnaire à choix multiples) de cet atelier compte <b>%d questions</b>, '
                 'dont <b>%d illustrées</b>, chacune avec sa correction complète. %s&nbsp;: '
                 'tu peux choisir de ne travailler que les questions de ton niveau.</p>'
                 '<p><a class="btn qcm" href="%s">🧠 Ouvrir le QCM de l\'atelier</a></p></section>'
                 % (chemins["qcm_nb"], chemins["qcm_illustrees"], portee_qcm(at), chemins["qcm"] + chemins.get("qcm_ancre", "")))
    return "".join(h)
