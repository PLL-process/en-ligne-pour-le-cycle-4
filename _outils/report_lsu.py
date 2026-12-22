# -*- coding: utf-8 -*-
"""Le tableau « activité → repère → maîtrise attendue » de chaque fiche pédagogique, pour remplir le LSU.

    python3 _outils/report_lsu.py [<dossier de lot>…]      # écrit (par défaut : tous les lots du thème 2)
    python3 _outils/report_lsu.py --verifier [<dossier>…]   # sortie 1 si une fiche n'a pas son tableau à jour

Né de l'audit externe du thème 2 joint par Pascal le 20/12/2026 (« Dans chaque fiche pédagogique, ajouter un petit
tableau du type : Activité 2 → 4e_C4.2 (flux d'énergie) → maîtrise attendue en fin de séance »). Rien n'est inventé :
  · repères, activités, productions et questions du QCM viennent de la matrice de couverture du lot
    (`matrice_couverture_*.csv`, colonnes competence ; activite_enseignement ; production_demandee ; questions_qcm) ;
  · la maîtrise attendue est le « 🎯 Critère de réussite » que la séquence écrit sous chaque activité
    (`class="critere"`), rattaché à l'activité qui le précède dans la page.
Le tableau s'écrit dans la fiche entre deux marqueurs ; relancer l'outil le remet à jour quand la matrice change.
Sortie 0 · 1 (à reprendre) · 2 (aucun lot lu, n°299).
"""
import csv
import html as H
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
DEBUT = "<!-- report-lsu : début — engendré par _outils/report_lsu.py depuis la matrice et les critères de la séquence ; ne pas modifier ici -->"
FIN = "<!-- report-lsu : fin -->"
BLOC = re.compile(r"\n*<!-- report-lsu : début.*?<!-- report-lsu : fin -->\n*", re.S)


def texte(h):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def criteres(page):
    """{numéro d'activité: [critères]} d'après la page de la séquence."""
    s = page.read_text(encoding="utf-8")
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    # « Activité 6 bis » est sa propre activité ; l'échauffement et le réinvestissement ferment l'activité d'avant : leur
    # critère ne lui appartient pas (5e_C4.1, 22/12/2026 : « les huit fonctions justes » tombait sous l'activité 6).
    reperes = [(m.start(), re.sub(r"\s+", " ", m.group(1)) if m.group(1) else "hors activité")
               for m in re.finditer(r">\s*(?:Activit[ée]\s+(\d+(?:\s+bis|[a-z])?)\b|(?:Échauffement|Réinvestissement)\s*<)", s)]
    out = {}
    for m in re.finditer(r'<(\w+)[^>]*class="critere"[^>]*>(.*?)</\1>', s, re.S):
        avant = [a for p, a in reperes if p < m.start()]
        if avant:
            cle = avant[-1]
        else:                                     # un atelier sans « Activité n » : le critère garde son titre
            ti = re.findall(r"<h[23][^>]*>(.*?)</h[23]>", s[:m.start()], re.S)
            cle = "titre:" + (texte(ti[-1]) if ti else "")
        t = re.sub(r"^🎯\s*Critère de réussite\s*:?\s*", "", texte(m.group(2)))
        t = re.sub(r"^✅\s*Tu as réussi si…?\s*", "", t)
        if len(t) > 230:
            t = t[:228].rsplit(" ", 1)[0] + "…"
        if t and not t.startswith("🔁"):           # un exercice jumeau n'est pas un critère
            out.setdefault(cle, []).append(t)
    return out


def actes(chaine):
    return re.findall(r"Act(?:ivité|\.)?\s*(\d+(?:\s+bis|[a-z])?)\b", chaine)


def tableau(lot):
    mats = sorted(lot.glob("matrice_couverture_*.csv"))
    pages = sorted(p for p in lot.glob("sequence*.html"))
    if not mats or not pages:
        return None
    lignes = list(csv.DictReader(open(mats[0], encoding="utf-8"), delimiter=";"))
    crit = {}
    for p in pages:
        for k, v in criteres(p).items():
            crit.setdefault(k, []).extend(x for x in v if x not in crit.get(k, []))
    par_code = {}
    for l in lignes:
        for c in re.findall(r"[345]e_C\d+\.\d+", l.get("competence") or ""):
            d = par_code.setdefault(c, {"act": [], "prod": [], "qcm": []})
            for a in actes(l.get("activite_enseignement", "")):
                if a not in d["act"]:
                    d["act"].append(a)
            pr = (l.get("production_demandee") or "").strip()
            if pr and pr not in d["prod"] and len(d["prod"]) < 3:
                d["prod"].append(pr)
            for q in re.findall(r"\d+", l.get("questions_qcm") or ""):
                if q not in d["qcm"]:
                    d["qcm"].append(q)
    if not par_code:
        return None
    t = [DEBUT, "", "## Report LSU — activité → repère → maîtrise attendue", "",
         "Pour chaque repère : les activités qui le portent, ce qu'on regarde dans la production de l'élève, et la "
         "maîtrise attendue en fin d'activité (le critère de réussite écrit dans la séquence ; atteint = maîtrise "
         "satisfaisante, niveau 3 du LSU). Les numéros du QCM permettent de croiser. Source : la matrice de couverture "
         "et la page de la séquence (`_outils/report_lsu.py`, audit du 20/12/2026).", "",
         "| Repère | Activités | Ce qu'on regarde | Maîtrise attendue en fin d'activité | QCM |",
         "|---|---|---|---|---|"]
    for c in sorted(par_code, key=lambda x: [int(n) if n.isdigit() else n for n in re.split(r"(\d+)", x)]):
        d = par_code[c]
        acts = sorted(set(d["act"]), key=lambda a: (int(re.match(r"\d+", a).group()), a))
        att = []
        for a in acts:
            for x in crit.get(a, crit.get(re.match(r"\d+", a).group(), [])):
                if x not in att:
                    att.append("Act. %s : %s" % (a, x))
        cell = lambda xs: " ; ".join(x.replace("|", "/") for x in xs) or "—"
        t.append("| %s | %s | %s | %s | %s |" % (c, cell(["Act. " + a for a in acts]) if acts else "réinvestissement, bilan",
                                                 cell(d["prod"]), cell(att[:3]) if att else ("critères de l'atelier, sous le tableau" if any(k.startswith("titre:") for k in crit) else "voir le critère de réussite de l'activité dans la séquence"),
                                                 ", ".join("q" + q for q in d["qcm"][:8]) or "—"))
    libres = [(k[6:], v) for k, v in crit.items() if k.startswith("titre:")]
    if libres:
        t += ["", "Cette séquence est un atelier : ses activités ne portent pas de numéro dans la page. Ses critères de "
              "réussite, dans l'ordre de la page (la maîtrise attendue pour les repères ci-dessus) :", ""]
        for titre, v in libres:
            for x in v:
                t.append("- **%s** — %s" % (titre, x))
    t += ["", FIN]
    return "\n".join(t)


def lots(args):
    if args:
        return [pathlib.Path(a).resolve() for a in args]
    return sorted({p.parent for p in RACINE.glob("theme-2-*/**/matrice_couverture_*.csv") if "_archive" not in p.parts})


def main(argv):
    verifier = "--verifier" in argv
    vus = a_reprendre = 0
    for lot in lots([a for a in argv if not a.startswith("--")]):
        fiches = sorted(lot.glob("fiche_pedagogique_*.md"))
        t = tableau(lot)
        if not fiches or t is None:
            continue
        vus += 1
        f = fiches[0]
        s = f.read_text(encoding="utf-8")
        neuf = BLOC.sub("\n\n", s).rstrip("\n") + "\n\n" + t + "\n"
        if neuf != s:
            if verifier:
                a_reprendre += 1
                print("✘ %s : tableau LSU absent ou pas à jour" % f.relative_to(RACINE))
            else:
                f.write_text(neuf, encoding="utf-8")
                print("✎ %s" % f.relative_to(RACINE))
    if not vus:
        print("⛔ aucun lot lu (n°299)")
        return 2
    print("%d fiche(s) lue(s)%s" % (vus, " · %d à reprendre" % a_reprendre if verifier else ""))
    return 1 if a_reprendre else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
