# -*- coding: utf-8 -*-
"""expliquer_sigles.py — pose l'explication d'un sigle à sa première apparition dans le texte d'une page (n°44,
complément du 22/11/2026 : « Tous les sigles doivent être expliqués pour éviter les charges cognitives »).

    python3 _outils/expliquer_sigles.py --sigle QCM [pages…]            (essai : dit ce qu'il ferait, n'écrit rien)
    python3 _outils/expliquer_sigles.py --sigle QCM --ecrire [pages…]   (écrit)
    Sans page : toutes les pages où `controle_sigles_expliques.py` voit ce sigle jamais expliqué (E).

Où l'explication se pose : après la première apparition du sigle dans un texte de la page — « le QCM
(questionnaire à choix multiples) de l'atelier ». Jamais dans : <title>, <h1>, la barre de navigation (`nav`,
`#navharm`), un lien, un bouton, une étiquette de badge ou d'étape, une option de liste, un script, un style, un listing
(<pre>, <code>), un schéma (<svg>), une zone de saisie. Au pluriel (« des QCM », « les QCM »), l'explication se met au
pluriel. Une page où le sigle n'apparaît que dans ces endroits est signalée « à poser à la main ».

Avec `--infobulle` (décision de Pascal du 22/11/2026, pour tous les sigles autres que QCM) : le sigle est entouré
d'une infobulle `<abbr class="sigle" title="…" tabindex="0">` à sa première apparition dans la page, puis à la
première de chaque séance, en préférant le texte courant à un lien ou un bouton (où elle se pose alors sans
tabindex, pour ne pas imbriquer deux éléments focalisables) ; rien de visible ne change, sauf un pointillé ; jamais
dans la navigation, un listing, un script, une option de liste. Le style commun (`#sigles-css`, posé
une fois par page) l'affiche au survol, à l'appui au doigt et à l'impression.
Une apparition déjà suivie de son explication en clair (« QCM (questionnaire à choix multiples) ») ne reçoit pas
d'infobulle : l'explication s'écrirait deux fois, au focus et sur papier ; elle suffit à sa séance (22/11/2026).
Une page qui porte des infobulles reçoit toujours le style commun, même assemblée de morceaux, même sans </head>.
La barre de navigation en dernier recours (22/11/2026, carte blanche de Pascal) : quand un sigle n'apparaît d'abord
que dans la barre (« 🧠 QCM » d'une synthèse), sa première apparition dans la barre reçoit l'infobulle, sans tabindex
(c'est un lien) ; seulement si rien d'autre ne l'explique à sa première apparition. La barre ne s'imprime pas.

Un sigle à deux sens (IP : l'adresse d'une machine, ou l'indice de protection d'un boîtier) reçoit celui que dit le texte
autour (`controle_sigles_expliques.HOMONYMES`, 24/12/2026) ; `--contresens [--ecrire]` corrige les infobulles déjà
posées dans le mauvais sens.

Un outil qui réécrit prouve d'abord qu'il sait ne rien changer (n°149) : lancé deux fois, il ne pose rien la seconde
fois (la page est alors « ok » pour `controle_sigles_expliques.py`).
Sortie : 0 · 1 au moins une page à poser à la main · 2 rien n'a été lu (n°299).
"""
import argparse
import html
import pathlib
import re
import sys
from html.parser import HTMLParser

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import controle_sigles_expliques as cse  # noqa: E402

PLURIEL = {"QCM": "questionnaires à choix multiples"}
EXCLUS = {"title", "h1", "nav", "a", "button", "option", "select", "script", "style", "pre", "code", "svg",
          "textarea", "summary"}
VIDES = {"br", "img", "input", "meta", "link", "hr", "source", "wbr", "col", "area", "base", "embed", "param", "track"}


class Premiere(HTMLParser):
    def __init__(self, src, sigle):
        super().__init__(convert_charrefs=False)
        self.src, self.sigle = src, sigle
        self.pile = []          # (tag, exclu)
        self.lignes = [0]
        for m in re.finditer("\n", src):
            self.lignes.append(m.end())
        self.trouve = None
        self.ailleurs = False

    def exclu(self):
        return any(e for _, e in self.pile)

    def handle_starttag(self, tag, attrs):
        if tag in VIDES:
            return
        a = dict(attrs)
        marque = (a.get("id") or "") + " " + (a.get("class") or "")
        ex = tag in EXCLUS or any(k in marque for k in ("navharm", "badge", "nav-", "etape", "chip", "pastille"))
        self.pile.append((tag, ex))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                return

    def handle_data(self, d):
        if self.trouve is not None:
            return
        for m in re.finditer(r"(?<![\w./_-])" + re.escape(self.sigle) + r"(?![\w/_-])", d):
            if self.exclu():
                self.ailleurs = True
                return
            ligne, col = self.getpos()
            debut = self.lignes[ligne - 1] + col
            self.trouve = (debut + m.start(), debut + m.end(), d[max(0, m.start() - 12):m.start()])
            return


def poser(src, sigle):
    """Renvoie (nouveau source, contexte) ou (None, raison)."""
    p = Premiere(src, sigle)
    p.feed(src)
    if p.trouve is None:
        return None, "à poser à la main (le sigle n'apparaît que dans un titre, un lien, un bouton ou la navigation)" \
            if p.ailleurs else "sigle absent du texte"
    i, j, avant = p.trouve
    assert src[i:j] == sigle, (src[i - 10:j + 10], sigle)
    plur = re.search(r"(?:\b(?:des|les|aux|ces|mes|tes|nos|vos|deux|trois|quatre|plusieurs)\s*(?:&nbsp;)?)$", avant, re.I)
    expl = PLURIEL.get(sigle) if plur and sigle in PLURIEL else cse.explication(sigle, src, i)
    ajout = f" ({expl})"
    if src[j:j + len(ajout)] == ajout:
        return None, "déjà posé"
    return src[:j] + ajout + src[j:], src[max(0, i - 50):j + 30].replace("\n", " ")


CSS_SIGLES = ('<style id="sigles-css">/* n°44, décision du 22/11/2026 : un sigle s\'explique au survol, à l\'appui et '
              'sur papier */abbr.sigle{text-decoration:underline dotted;text-underline-offset:2px;cursor:help}'
              'abbr.sigle:focus{outline:2px solid currentColor;outline-offset:1px}'
              'abbr.sigle:focus::after{content:" (" attr(title) ")"}'
              '@media print{abbr.sigle::after{content:" (" attr(title) ")"}}</style>')
EXCLUS_BULLE = {"title", "script", "style", "pre", "code", "svg", "textarea", "option", "select", "nav", "abbr"}


INTERACTIFS = {"a", "button", "summary", "label"}


class Bulles(HTMLParser):
    """Relève chaque apparition du sigle : sa position, sa séance (onglet), et si elle est dans un élément qu'on
    clique (lien, bouton, étiquette de choix, titre de volet)."""
    def __init__(self, src, sigle):
        super().__init__(convert_charrefs=False)
        self.sigle, self.pile, self.occ = sigle, [], []
        self.lignes = [0] + [m.end() for m in re.finditer("\n", src)]
        # « QCM (questionnaire à choix multiples) » : une apparition suivie de son explication en clair est déjà
        # expliquée ; une infobulle de plus l'écrirait deux fois, au focus et sur papier (vu le 22/11/2026)
        mot = re.findall(r"[^\W\d_]{3,}", cse.SIGLES[sigle][0])[:1] if sigle in cse.SIGLES else []
        self.clair = re.compile(r"\s*\(\s*" + re.escape(mot[0]), re.I) if mot else None

    def handle_starttag(self, tag, attrs):
        if tag in VIDES:
            return
        a = dict(attrs)
        marque = (a.get("id") or "") + " " + (a.get("class") or "")
        ex = tag in EXCLUS_BULLE or "navharm" in marque
        seance = a.get("id") if "seance-panel" in (a.get("class") or "") else None
        inter = tag in INTERACTIFS or a.get("role") in ("tab", "button", "link")
        self.pile.append((tag, ex, seance, inter))

    def handle_endtag(self, tag):
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                return

    def handle_data(self, d):
        if any(e for _, e, _, _ in self.pile):
            return
        seance = next((s for _, _, s, _ in reversed(self.pile) if s), None)
        inter = any(i for _, _, _, i in self.pile)
        for m in re.finditer(r"(?<![\w./_-])" + re.escape(self.sigle) + r"(?![\w/_-])", d):
            ligne, col = self.getpos()
            clair = bool(self.clair and self.clair.match(d, m.end()))
            self.occ.append((self.lignes[ligne - 1] + col + m.start(), seance, inter, clair))

    def choisir(self):
        """La première apparition de la page, puis la première de chaque séance qui n'en a pas encore ; dans chaque
        groupe, une apparition dans le texte passe avant une apparition dans un élément qu'on clique. Une apparition
        expliquée en clair suffit à son groupe : on ne choisit que parmi celles qui la précèdent."""
        groupes = [self.occ] + [[o for o in self.occ if o[1] == s]
                                for s in dict.fromkeys(o[1] for o in self.occ if o[1])]
        choisis = []
        for g in groupes:
            if not g or any(o in choisis for o in g):
                continue
            avant = [o for o in g[:next((i for i, o in enumerate(g) if o[3]), len(g))]]
            if avant:
                choisis.append(next((o for o in avant if not o[2]), avant[0]))
        return choisis


def poser_infobulle(src, sigle):
    if re.search(r'<abbr class="sigle"[^>]*>' + re.escape(sigle) + "</abbr>", src):
        return None, "déjà posé"
    p = Bulles(src, sigle)
    p.feed(src)
    choisis = p.choisir()
    if not choisis:
        return None, "sigle absent du texte (ou seulement dans la navigation, un listing, un titre d'onglet)"
    neuf = src
    for i, _, inter, _ in sorted(choisis, reverse=True):
        assert neuf[i:i + len(sigle)] == sigle
        # un sigle à deux sens (IP : l'adresse réseau, ou l'indice de protection d'un boîtier) : le texte autour choisit
        titre = html.escape(cse.explication(sigle, src, i), quote=True)
        # Dans un lien ou un bouton, pas de tabindex : un élément focalisable dans un élément focalisable gêne le
        # clavier et les lecteurs d'écran ; l'infobulle reste au survol et à l'impression.
        foc = "" if inter else ' tabindex="0"'
        neuf = neuf[:i] + f'<abbr class="sigle" title="{titre}"{foc}>{sigle}</abbr>' + neuf[i + len(sigle):]
    return poser_style(neuf), f"{len(choisis)} infobulle(s)"


def corriger_contresens(src):
    """Chaque infobulle qui donne à un sigle le sens d'un autre reçoit la bonne explication ; le reste ne bouge pas."""
    def juste(m):
        sigle, dit = m.group(3), html.unescape(m.group(2))
        if sigle not in cse.HOMONYMES:
            return m.group(0)
        voulu = cse.explication(sigle, src, m.start(3))
        if dit == voulu or cse.HOMONYMES[sigle][1] not in (dit, voulu):
            return m.group(0)
        return m.group(1) + html.escape(voulu, quote=True) + src[m.end(2):m.end()]
    return re.sub(r'(<abbr class="sigle" title=")([^"]*)"[^>]*>([A-Za-z]{2,6})</abbr>', juste, src)


def poser_style(src):
    """Le style commun, une fois par page : avant </head> ; une page écrite sans </head> (les quatre pages de la
    station, 3e_C9.2) le reçoit avant sa première feuille de style, ou avant <body>."""
    if 'id="sigles-css"' in src:
        return src
    for repere in ("</head>", "<style", "<body"):
        i = src.find(repere)
        if i >= 0:
            return src[:i] + CSS_SIGLES + "\n" + src[i:]
    return src


class Barre(HTMLParser):
    """La première apparition du sigle dans le texte d'une barre de navigation (`<nav>`, `#navharm`)."""
    def __init__(self, src, sigle):
        super().__init__(convert_charrefs=False)
        self.sigle, self.pile, self.trouve = sigle, [], None
        self.lignes = [0] + [m.end() for m in re.finditer("\n", src)]

    def handle_starttag(self, tag, attrs):
        if tag in VIDES:
            return
        a = dict(attrs)
        self.pile.append((tag, tag == "nav" or a.get("id") == "navharm"))

    def handle_endtag(self, tag):
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                return

    def handle_data(self, d):
        if self.trouve is not None or not any(n for _, n in self.pile):
            return
        if any(t in ("script", "style", "abbr", "option", "select") for t, _ in self.pile):
            return
        m = re.search(r"(?<![\w./_-])" + re.escape(self.sigle) + r"(?![\w/_-])", d)
        if m:
            ligne, col = self.getpos()
            self.trouve = self.lignes[ligne - 1] + col + m.start()


def poser_infobulle_barre(src, sigle):
    """L'infobulle sur la première apparition du sigle dans la barre de navigation, sans tabindex (un lien)."""
    if re.search(r'<abbr class="sigle"[^>]*>' + re.escape(sigle) + "</abbr>", src):
        return None, "déjà posé"
    p = Barre(src, sigle)
    p.feed(src)
    if p.trouve is None:
        return None, "sigle absent de la barre de navigation"
    i = p.trouve
    assert src[i:i + len(sigle)] == sigle
    titre = html.escape(cse.explication(sigle, src, i), quote=True)
    neuf = src[:i] + f'<abbr class="sigle" title="{titre}">{sigle}</abbr>' + src[i + len(sigle):]
    return poser_style(neuf), "1 infobulle dans la barre"


def infobuller(src):
    """Explique dans ce source tous les sigles que `controle_sigles_expliques.py` voit non expliqués (E) ou expliqués trop
    bas (P), et le rend : QCM jamais expliqué s'écrit en clair (`poser`) quand il est dans le texte, tout le reste reçoit
    son infobulle. Pour un générateur : `page = infobuller(page)` avant d'écrire, et la page régénérée garde ses
    explications (n°283)."""
    for sigle, etat in cse.mesurer_source(src).items():
        if etat == "ok":
            continue
        neuf = poser(src, sigle)[0] if (sigle == "QCM" and etat == "E") else None
        neuf = neuf or poser_infobulle(src, sigle)[0]
        if neuf:
            src = neuf
    # l'explication en clair a pu se poser plus bas qu'une première apparition dans un titre ou un lien (P, vu le
    # 22/11/2026 sur le QCM de l'atelier de planification : « <h1>… QCM : … » puis « QCM (questionnaire…) ») : cette
    # première apparition reçoit l'infobulle, et l'explication en clair reste
    for sigle, etat in cse.mesurer_source(src).items():
        if etat == "P":
            src = poser_infobulle(src, sigle)[0] or src
    # en dernier recours, la barre de navigation : le sigle n'apparaît d'abord que là (« 🧠 QCM » d'une synthèse)
    for sigle, etat in cse.mesurer_source(src).items():
        if etat != "ok":
            src = poser_infobulle_barre(src, sigle)[0] or src
    # une infobulle sans le style commun ne s'ouvre ni au doigt ni sur papier : une page assemblée de morceaux qui en
    # portent déjà (les quatre pages de la station, 3e_C9.2) reçoit le style elle aussi (vu le 22/11/2026)
    return poser_style(src) if 'class="sigle"' in src else src


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sigle")
    ap.add_argument("--contresens", action="store_true", help="corriger les infobulles posées dans le mauvais sens")
    ap.add_argument("--ecrire", action="store_true")
    ap.add_argument("--infobulle", action="store_true", help="une infobulle <abbr> au lieu d'une explication en clair")
    ap.add_argument("pages", nargs="*")
    a = ap.parse_args(argv)
    if a.contresens:
        pages = [pathlib.Path(x) for x in a.pages] or list(cse.pages_tout())
        n = 0
        for page in pages:
            src = page.read_text(encoding="utf-8")
            neuf = corriger_contresens(src)
            if neuf != src:
                n += 1
                print(f"{'✎' if a.ecrire else '→'} {page} — {len(cse.contresens(src))} infobulle(s)")
                if a.ecrire:
                    page.write_text(neuf, encoding="utf-8")
        print(f"\n{len(pages)} page(s) lues · {n} {'corrigée(s)' if a.ecrire else 'à corriger'}")
        return 0 if pages else 2
    if a.sigle not in cse.SIGLES:
        print(f"✘ {a.sigle} n'est pas dans la liste de controle_sigles_expliques.py : l'ajouter d'abord, avec son explication")
        return 2
    pages = [pathlib.Path(x) for x in a.pages] or [p for p in cse.pages_tout() if cse.mesurer(p).get(a.sigle) == "E"]
    if not pages:
        print("Rien à lire.")
        return 2
    poses, main_ = 0, []
    for page in pages:
        src = page.read_text(encoding="utf-8")
        neuf, info = poser_infobulle(src, a.sigle) if a.infobulle else poser(src, a.sigle)
        rel = page.resolve().relative_to(cse.RACINE) if cse.RACINE in page.resolve().parents else page
        if neuf is None:
            if info.startswith("à poser") or (a.infobulle and info.startswith("sigle absent")):
                main_.append(str(rel))
            print(f"○ {rel} — {info}")
            continue
        poses += 1
        print(f"{'✎' if a.ecrire else '→'} {rel}\n    … {info} …")
        if a.ecrire:
            page.write_text(neuf, encoding="utf-8")
    print(f"\n{poses} explication(s) {'posée(s)' if a.ecrire else 'à poser'} · {len(main_)} page(s) à poser à la main")
    return 1 if main_ else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
