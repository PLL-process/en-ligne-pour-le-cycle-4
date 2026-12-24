# -*- coding: utf-8 -*-
"""Les exercices des ateliers, incrustés dans les séquences des codes qu'ils servent.

Chaque incrustation est une section `.atelier-incruste`, posée dans une séance entre deux
marqueurs HTML :

    <!-- ateliers-representations:debut <id> --> … <!-- ateliers-representations:fin <id> -->

La première fois, elle prend la place d'un passage désigné (ou se pose avant une phrase
repère) ; ensuite, on ne réécrit QUE ce qui est entre les marqueurs. Le moteur des exercices
et sa feuille de style (limitée à la section incrustée) sont posés une seule fois par page,
juste avant </body>, entre leurs propres marqueurs.

Les exercices gardent la MÊME clé de sauvegarde que dans leur atelier et dans le cahier du
niveau : ce que l'élève fait dans sa séquence se retrouve dans l'atelier, et inversement.

Un bloc dont la source n'a pas bougé n'est PAS réécrit (24/12/2026) : il porte aussi ce que d'autres outils y ont posé
après coup — les boutons 🔊 des consignes (n°379), les mots en relief (n°398), les réponses justifiées une par une
(n°394). Quand la source a bougé, le bloc est réécrit, et l'outil dit ce qu'il faut y reposer.

    python3 incrustations.py            # pose ou met à jour toutes les incrustations
    python3 incrustations.py --verifier # dit seulement ce qui changerait (sortie 1 si écart)
"""
import importlib
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import build  # noqa: E402
import moteur  # noqa: E402

DEPOT = moteur.DEPOT
sys.path.insert(0, str(DEPOT / "_outils"))
import aerer_corrections  # noqa: E402


def _aerer(contenu):
    return aerer_corrections.aerer(contenu, tout=True)[0]
KIT = ("<!-- ateliers-representations:moteur -->", "<!-- /ateliers-representations:moteur -->")
GARDER = re.compile(r"^(\.(?:card|meta|consigne|note|btn|figure|schema-vivant|defile|retour|encoche|option|options|demo|retenir|piege|critere|"
                    r"croquis|verif|lsu|champ|tableau-menus|menus-schema|cles-grille|ms-[a-z-]+)|fieldset|textarea|input|select|table|th|td|details|label|a)")


def css_incruste():
    """La feuille du kit, limitée à .atelier-incruste (rien ne déborde sur la séquence)."""
    src = re.sub(r"/\*.*?\*/", "", moteur.KIT_CSS, flags=re.S)
    variables = re.search(r":root\{(.*?)\}", src, re.S).group(1)
    sortie = [".atelier-incruste{%s}" % variables.strip()]

    def portee(bloc):
        out = []
        for regle in re.finditer(r"([^{}@]+)\{([^{}]*)\}", bloc):
            sels = [x.strip() for x in regle.group(1).split(",")]
            gardes = []
            for sel in sels:
                tete = sel.lstrip(".") if False else sel
                if GARDER.match(sel) or sel.startswith("body.essentiel"):
                    if sel.startswith("body.essentiel"):
                        gardes.append("body.essentiel .atelier-incruste " + sel[len("body.essentiel"):].strip())
                    else:
                        gardes.append(".atelier-incruste " + sel)
            if gardes:
                out.append("%s{%s}" % (",".join(gardes), regle.group(2).strip()))
        return out

    # règles hors @media
    hors = re.sub(r"@(?:media|container)[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", src)
    sortie += portee(hors)
    for m in re.finditer(r"(@(?:media|container)[^{]*)\{((?:[^{}]*\{[^{}]*\})*[^{}]*)\}", src):
        regles = portee(m.group(2))
        if regles:
            sortie.append("%s{%s}" % (m.group(1).strip(), "".join(regles)))
    sortie.append(".atelier-incruste{border-left:5px solid var(--head);}")
    sortie.append(".atelier-incruste .card.exercice{background:rgba(10,27,61,.6)}")
    sortie.append(".atelier-incruste>h3,.atelier-incruste>h4{color:var(--head);font-size:1.08em;margin:4px 0 8px}")
    sortie.append(".atelier-incruste .card.exercice>h4,.atelier-incruste .card.exercice>h5{color:var(--hl);font-size:1.02em;margin:4px 0 8px}")
    sortie.append("@media print{.atelier-incruste,.atelier-incruste .card.exercice{background:#fff!important;color:#111}"
                  ".atelier-incruste>h3,.atelier-incruste>h4,.atelier-incruste .card.exercice>h4,.atelier-incruste .card.exercice>h5{color:#111}}")
    # Vague du 06/11/2026 (« les pages au doigt ») : un champ écrit en moins de 16 px fait zoomer
    # iOS. La règle du kit, une fois limitée à .atelier-incruste, n'est plus celle que
    # `controle_tactile.py` reconnaît (sa MARQUE est la règle nue) ; les panneaux avaient été
    # corrigés à la main le 06/11 et la régénération les cassait (vu le 07/11/2026). La règle nue
    # est donc ajoutée ici, à la source : elle vaut pour toute la page, ce qui est le but.
    sortie.append("@media (pointer:coarse){input,textarea,select{font-size:16px!important}}")
    # `replie` (08/11/2026) : une incrustation rangée dans un <details> fermé, son résumé bien visible
    sortie.append("details.incruste-repliee{margin:12px 0;border:1px dashed #4a6fb5;border-radius:12px;padding:6px 12px}"
                  "details.incruste-repliee>summary{cursor:pointer;font-weight:700;padding:6px 0;min-height:24px}"
                  "details.incruste-repliee[open]>summary{margin-bottom:8px}"
                  "@media print{details.incruste-repliee{border-color:#999}}")
    return "\n".join(sortie)


#: Le moteur, posé une fois par page : feuille limitée à la section, et script commun.
def bloc_moteur():
    return "%s\n<style>\n%s\n</style>\n<script>\n%s</script>\n%s\n" % (KIT[0], css_incruste(), moteur.KIT_JS, KIT[1])


TITRE = re.compile(r'<h([1-6])\b([^>]*)>|<[a-z]+\b[^>]*\brole="heading"[^>]*>', re.I)
NIVEAU = re.compile(r'\baria-level="(\d)"')


def dernier_niveau(source):
    """Le niveau du dernier titre écrit avant le point de pose (balise, ou `aria-level` qui la corrige), sans compter
    ce que portent les scripts, les styles et les commentaires ; None s'il n'y en a pas."""
    source = re.sub(r"<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>", "", source, flags=re.S | re.I)
    dernier = None
    for m in TITRE.finditer(source):
        n = NIVEAU.search(m.group(0))
        if n:
            dernier = int(n.group(1))
        elif m.group(1):
            dernier = int(m.group(1))
    return dernier


def niveau_de_pose(inc, source_avant):
    """Le niveau du titre de l'incrustation dans la page : celui de sa balise, sauf s'il descendrait de plus d'un
    niveau sous le titre qui la précède (26/11/2026 : cinq séquences posaient un h4 sous un h2, ou leurs exercices
    en h5 sous les intertitres h3 du cours — vu page ouverte, axe-core `heading-order`)."""
    voulu = int(inc["balise"][1])
    dernier = dernier_niveau(source_avant)
    return min(voulu, dernier + 1) if dernier else voulu


def section(inc, niveau=None):
    """`niveau` : le niveau du titre de la section dans la page (`niveau_de_pose`) ; ses exercices et les
    intertitres de son cours sont un niveau plus bas."""
    if inc.get("rappel"):
        # la piqûre de rappel du cahier des charges : un exercice hors série, décrit dans donnees_rappel_cdc.py
        import donnees_rappel_cdc as rc
        r = next(x for x in rc.RAPPELS if x["id"] == inc["rappel"])
        return moteur.rappel_cdc(r, (DEPOT / inc["sequence"]).parent, inc["balise"], inc["balise_exo"], fiche_repliee=True,
                                 niveau=niveau)
    sous = niveau + 1 if niveau else None
    at = importlib.import_module("donnees_" + inc["module"])
    niv = inc["niveau"]
    N = at.NIVEAUX[niv]
    seq = DEPOT / inc["sequence"]
    d = seq.parent
    defs = {}
    h = ['<section class="card atelier-incruste" id="incruste-%s" aria-labelledby="incruste-%s-titre">' % (inc["id"], inc["id"]),
         '<%s id="incruste-%s-titre"%s>%s</%s>' % (inc["balise"], inc["id"], moteur.niveau_aria(inc["balise"], niveau),
                                                 inc["titre"], inc["balise"]),
         '<p>%s</p>' % inc["intro"]]
    i_cours = None
    if inc.get("cours", True):
        i_cours = len(h)
        h.append(moteur.bloc_cours(at, niv, moteur.rel(d, build.synthese_eleve(at)), niveau=sous,
                                   cle=inc["cours"] if isinstance(inc.get("cours"), str) else None))
    # numérotés dans l'ordre du bloc inséré (1, 2…), pas dans celui de l'atelier : la séquence lit « Exercice 1 », « Exercice 2 »
    # `premier_numero` (facultatif, 1 par défaut) : quand deux blocs se suivent dans la même activité, le second
    # continue la numérotation du premier (« Exercice 2 », « Exercice 3 ») au lieu de repartir à 1.
    # Un exercice à `etiquette` (« 🧠 Rappel ») garde son nom et ne prend pas de numéro.
    # Les exercices propres à une séquence (`RAPPELS` du module : une piqûre de rappel sur l'objet de la séquence) ne sont
    # pas des onglets de l'atelier ; ils se cherchent là aussi.
    choisis = [next(x for x in N["exercices"] + getattr(at, "RAPPELS", []) if x["id"] == exo) for exo in inc["exos"]]
    numeros = dict(zip(inc["exos"], moteur.libelles(choisis, inc.get("premier_numero", 1))))
    for exo, ex in zip(inc["exos"], choisis):
        uid = "%s_%s_%s" % (at.COURT, niv, ex["id"])
        cle = "rep_%s_%s_%s" % (at.SLUG, niv, ex["id"])
        # Les minutes de l'exercice sont déjà comptées dans celles de l'activité qui l'accueille :
        # elles s'écrivent dans la ligne « Durée », pas dans le titre.
        # la fiche de l'exercice se replie dans la séquence (décision de Pascal du 15/11/2026)
        html, df = moteur.exercice(ex, numeros[exo], uid, cle, balise=inc["balise_exo"], duree_au_titre=False, fiche_repliee=True,
                                   niveau=sous)
        h.append(html)
        defs[uid] = df
    page = build.page_niveau(at, niv)
    # `note` (facultatif) : la phrase de fin, quand l'exercice n'est pas un onglet de l'atelier (un rappel propre à la séquence)
    note = ('<p class="note">%s %s</p>' % (at.EMOJI, inc["note"] % moteur.rel(d, page)) if inc.get("note") else
            '<p class="note">%s Ces exercices viennent de <a href="%s">l\'atelier de %s « %s »</a>&nbsp;: '
            'ce que tu fais ici s\'y retrouve, avec %s.</p>'
            % (at.EMOJI, moteur.rel(d, page), niv, at.TITRE, inc.get("suite", "les autres exercices et le QCM")))
    # 10/12/2026 (Pascal : « l'allègement des ateliers FAST incrustés ») : pour un FAST, la phrase qui renvoie à
    # l'atelier se range dans le cours replié — elle sert à qui veut aller plus loin, pas à faire l'exercice
    if at.SLUG == "fast" and i_cours is not None and h[i_cours].rstrip().endswith("</details>"):
        c = h[i_cours].rstrip()
        h[i_cours] = c[:-len("</details>")] + note + "</details>"
    else:
        h.append(note)
    h.append('<script type="application/json">%s</script>' % json.dumps({"exercices": defs}, ensure_ascii=False).replace("</", "<\\/"))
    h.append("</section>")
    return "".join(h)


def marqueurs(ident):
    return ("<!-- ateliers-representations:debut %s -->" % ident, "<!-- ateliers-representations:fin %s -->" % ident)


# Une infobulle de sigle (n°44) : `<abbr class="sigle" title="…">OST</abbr>`, avec ou sans tabindex
BALISE_SIGLE = re.compile(r'<abbr class="sigle" title="[^"]*"(?: tabindex="0")?>([^<]+)</abbr>')


def _apparitions(src, sigle):
    """Les apparitions d'un sigle dans le texte (jamais dans une balise) : (début, fin, balise d'infobulle ou None)."""
    mot = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(sigle))
    vues, pos = [], 0
    for morceau in re.split(r"(<[^>]+>)", src):
        if not morceau.startswith("<"):
            vues += [(pos + m.start(), pos + m.end()) for m in mot.finditer(morceau)]
        pos += len(morceau)
    balises = {m.start(1): m for m in BALISE_SIGLE.finditer(src) if m.group(1) == sigle}
    return [(a, b, balises[a].group(0) if a in balises else None) for a, b in vues]


def garder_infobulles(ancien, neuf):
    """Les infobulles qu'une vague a posées dans un bloc déjà écrit (n°44) passent dans le bloc réécrit : la k-ième
    apparition d'un sigle reçoit la même balise, tant que le bloc a autant d'apparitions de ce sigle. Sans cela, un
    bloc régénéré perdait l'infobulle de sa séance — la page ailleurs l'explique, `infobuller` ne la reposait pas — et
    `--verifier` voyait cinq pages des thèmes 2 et 3 en retard pour cette seule raison (constaté le 25/11/2026)."""
    for sigle in dict.fromkeys(m.group(1) for m in BALISE_SIGLE.finditer(ancien)):
        avant, apres = _apparitions(ancien, sigle), _apparitions(neuf, sigle)
        if len(avant) != len(apres):
            continue
        for (_, _, balise), (a, b, deja) in sorted(zip(avant, apres), key=lambda x: -x[1][0]):
            if balise and not deja:
                neuf = neuf[:a] + balise + neuf[b:]
    return neuf


#: ce que d'autres outils posent dans un bloc déjà écrit : (son nom, ce qui le reconnaît, l'outil qui le repose)
COUCHES = (
    ("boutons 🔊", re.compile(r'<button type="button" class="voix-(?:consigne|lent)"[^>]*>.*?</button>', re.S),
     "_outils/voix_consignes/poser.py"),
    ("réponses justifiées", re.compile(r"\n?<!-- questions-394 « [^»]+ » : début.*?<!-- questions-394 « [^»]+ » : fin -->", re.S),
     "_outils/demonstration/questions.py"),
    ("mots en relief", re.compile(r'<(?:b|strong|span)\b[^>]*\bdata-relief="[^>]*>'), "skill mots-en-relief"),
)
_RELIEF = re.compile(r'<span\b[^>]*\bdata-relief="[^>]*>(.*?)</span>', re.S)
_GRAS = re.compile(r"</?(?:b|strong)\b[^>]*>")
_SIGLE = re.compile(r'<abbr class="sigle"[^>]*>(.*?)</abbr>', re.S)
_QCM = re.compile(r"\s*\(questionnaires? à choix multiples\)")      # le seul sigle qu'`infobuller` écrit en clair


def nu(bloc):
    """Le bloc tel que sa source l'écrit : sans la voix, les réponses justifiées, le relief ni les sigles expliqués, sans le
    gras — depuis les mots en relief (n°398), le gras du fil du texte se règle dans la page. Les repères de la réserve
    d'étiquettes, posés sur la page entière (`build.avec_schema`), et les blancs ne comptent pas non plus."""
    for _, motif, _ in COUCHES[:2]:
        bloc = motif.sub("", bloc)
    bloc = _RELIEF.sub(r"\1", bloc)
    for repere in (" data-relief-cache", " data-reserve-cdc", " data-reserve-bac-menu"):
        bloc = bloc.replace(repere, "")
    return re.sub(r"\s+", " ", _QCM.sub("", _SIGLE.sub(r"\1", _GRAS.sub("", bloc))))


def couches(bloc):
    """{nom de la couche: combien} dans un bloc."""
    return {nom: len(motif.findall(bloc)) for nom, motif, _ in COUCHES}


def a_reposer(ancien, neuf):
    """Ce que la réécriture d'un bloc lui fait perdre, dit avec l'outil qui le repose ; vide si rien."""
    avant, apres = couches(ancien), couches(neuf)
    return ["%s : %d (%s)" % (nom, avant[nom] - apres[nom], outil) for nom, _, outil in COUCHES if avant[nom] > apres[nom]]


PERDU = []        # rempli par poser() : (identifiant de l'incrustation, [ce qu'il faut reposer])


def poser(inc, texte):
    debut, fin = marqueurs(inc["id"])
    # le point de pose, pour lire le titre qui précède l'incrustation (son niveau en dépend)
    if debut in texte:
        pos = texte.index(debut)
    elif "remplacer" in inc:
        pos = texte.index(inc["remplacer"][0])
    else:
        pos = texte.find(inc.get("avant", ""))
    # `html` : le nom d'un texte du module (un dessin, sans exercice) — posé tel quel, sans le moteur des exercices
    contenu = (getattr(importlib.import_module("donnees_" + inc["module"]), inc["html"]) if inc.get("html")
               else section(inc, niveau_de_pose(inc, texte[:max(pos, 0)])))
    # `replie` (facultatif, 08/11/2026, révision des trois thèmes : la charge de lecture) : le texte d'un résumé ; la
    # section se range dans un <details> fermé, au même endroit. Pour un rappel, qui ne sert qu'à qui l'a oublié.
    # 10/11/2026 (révision des trois thèmes) : le texte de l'incrustation s'aère ici, à sa source — un retour à la
    # ligne entre les phrases d'une correction, d'une consigne, d'une introduction trop longues, sans changer un mot
    # (`_outils/aerer_corrections.py`, qui ne touche jamais une incrustation déjà posée dans une page)
    contenu = _aerer(contenu)
    if inc.get("replie"):
        contenu = '<details class="incruste-repliee"><summary>%s</summary>\n%s\n</details>' % (inc["replie"], contenu)
    bloc = "%s\n%s\n%s" % (debut, contenu, fin)
    if debut in texte:
        i, j = texte.index(debut), texte.index(fin) + len(fin)
        if nu(texte[i:j]) != nu(bloc):
            neuf = garder_infobulles(texte[i:j], bloc)
            if a_reposer(texte[i:j], neuf):
                PERDU.append((inc["id"], a_reposer(texte[i:j], neuf)))
            texte = texte[:i] + neuf + texte[j:]
    elif "remplacer" in inc:
        a, b = inc["remplacer"]
        i = texte.index(a)
        j = texte.index(b, i) + len(b)
        texte = texte[:i] + bloc + "\n" + texte[j:]
    elif "avant" in inc:
        if texte.count(inc["avant"]) != 1:
            raise SystemExit("Repère absent ou ambigu dans %s : %r" % (inc["sequence"], inc["avant"][:60]))
        i = texte.index(inc["avant"])
        texte = texte[:i] + bloc + "\n" + texte[i:]
    else:
        raise SystemExit("Incrustation sans point de pose : %s" % inc["id"])
    if inc.get("html"):
        return texte
    # le moteur, une fois par page
    m = bloc_moteur()
    if KIT[0] in texte:
        i, j = texte.index(KIT[0]), texte.index(KIT[1]) + len(KIT[1]) + 1
        texte = texte[:i] + m + texte[j:]
    else:
        i = texte.rindex("</body>")
        texte = texte[:i] + m + texte[i:]
    return texte


def main(argv):
    """python3 incrustations.py [--verifier] [--seq <morceau du chemin de séquence>]…"""
    verifier = "--verifier" in argv
    filtres = [argv[i + 1] for i, a in enumerate(argv) if a == "--seq" and i + 1 < len(argv)]
    import incrustations_table as table
    ecarts = 0
    par_page = {}
    for inc in table.INCRUSTATIONS:
        if filtres and not any(f in inc["sequence"] for f in filtres):
            continue
        par_page.setdefault(inc["sequence"], []).append(inc)
    for seq, incs in par_page.items():
        p = DEPOT / seq
        avant = p.read_text(encoding="utf-8")
        texte = avant
        PERDU.clear()
        for inc in incs:
            texte = poser(inc, texte)
        # un bloc réécrit perd les infobulles que la page y avait (n°44) : la page entière les retrouve, aux mêmes places
        texte = build.infobuller(texte)
        texte = build.avec_schema(texte)          # le schéma à compléter (n°386)
        if texte != avant:
            ecarts += 1
            print(("À METTRE À JOUR : " if verifier else "écrit : ") + seq)
            for ident, quoi in PERDU:
                print("    ⚠ %s, à reposer %s — %s" % (ident, "ensuite" if verifier else "maintenant", " · ".join(quoi)))
            if not verifier:
                p.write_text(texte, encoding="utf-8")
        else:
            print("à jour : " + seq)
    return 1 if (verifier and ecarts) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
