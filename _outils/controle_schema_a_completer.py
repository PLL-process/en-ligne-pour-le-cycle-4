# -*- coding: utf-8 -*-
"""Les schémas à compléter (clé de voûte n°386) : l'outil commun, à jour, et des banc d'essai qui disent vrai.

    python3 _outils/controle_schema_a_completer.py [racine | page.html …]

Sortie 0 : chaque page qui porte un schéma `div.sac[data-sac]` porte le bloc de `_outils/schema_a_completer/` une
           fois, identique à la source ; chaque schéma a son dessin (`<svg>`) et ses questions (`.sac-questions`) ;
           chaque case nomme une forme du dessin et un groupe de boutons qui existent, dans le schéma ; un banc
           d'algorigramme a des nœuds qui se suivent, des étiquettes qui ont un sens, un cahier des charges cas par
           cas — et il **discrimine** : au moins une façon de remplir les cases le satisfait, au moins une autre
           échoue (un banc que tout satisfait ne dit rien, n°299) ; aucune page à schéma ne s'arrête sur une
           fenêtre modale (`showModal`, n°188).
Sortie 1 : une page refusée, nommée, avec la raison.
Sortie 2 : aucun schéma lu (règle n°299 : un contrôle qui n'a rien vérifié est en panne).

Pourquoi : décision de Pascal du 10/12/2026 (clé de voûte n°386, « Le schéma est la question, le jumeau la met à
l'essai »). L'élève pose ses étiquettes dans le diagramme FAST ou dans l'algorigramme, puis un jumeau numérique fait
tourner SON algorigramme sur les cas limites. Ce contrôle refuse un banc qui ne pourrait jamais dire « juste », ou qui
le dirait à tout.

Ce qu'il NE vérifie PAS : le geste au navigateur (banc `_outils/schema_a_completer/banc_schema.mjs`), la justesse des
mots du dessin. Les archives (`_archive-anciennes-versions/`) ne sont pas lues.
"""
import importlib.util
import itertools
import json
import pathlib
import sys

from bs4 import BeautifulSoup

ICI = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("poser_sac", ICI / "schema_a_completer" / "poser.py")
poser = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(poser)
EXCLUS = ("_archive-anciennes-versions", "node_modules", ".git/")


def vrai(c, v):
    a, op, n = v.get(c[0]), c[1], c[2]
    if a is None:
        return False
    return {"<": a < n, "<=": a <= n, "≤": a <= n, ">": a > n, ">=": a >= n, "≥": a >= n,
            "=": a == n, "==": a == n, "!=": a != n, "≠": a != n}.get(op, False)


def evalue(c, v):
    if isinstance(c, list):
        return vrai(c, v)
    if isinstance(c, dict) and c.get("et"):
        return all(evalue(x, v) for x in c["et"])
    if isinstance(c, dict) and c.get("ou"):
        return any(evalue(x, v) for x in c["ou"])
    return False


def condition(s, v):
    r = evalue(s["si"], v)
    if s.get("et"):
        et = s["et"] if isinstance(s["et"][0], list) else [s["et"]]
        r = r and all(vrai(c, v) for c in et)
    if s.get("ou"):
        r = r or any(vrai(c, v) for c in s["ou"])
    return r


def executer(B, choix, en, etat0):
    """Le même tour que schema.js : None si l'algorigramme s'arrête (case vide, étiquette de la mauvaise forme)."""
    st, n, vus = dict(etat0), B["debut"], set()
    for _ in range(80):
        N = B["noeuds"].get(n)
        if N is None:
            return None
        if N.get("tour") and n in vus:
            return st
        vus.add(n)
        if N.get("fin"):
            return st
        s = N
        if N.get("case"):
            v = choix.get(N["case"])
            if not v:
                return None
            s = B.get("sens", {}).get(v, {})
        if "oui" in N or "non" in N:
            if "si" not in s:
                return None
            n = N["oui"] if condition(s, {**st, **en}) else N["non"]
            continue
        if N.get("case") and "si" in s:
            return None
        st.update(s.get("fait") or {})
        n = N.get("suite")
    return None


def juge(B, choix):
    for a in B["attendu"]:
        en = {e["nom"]: e.get("depart", (e.get("cas") or [e.get("min", 0)])[0]) for e in B.get("entrees", [])}
        en.update(a["si"])
        avant = {**B.get("etat", {}), **(a.get("avant") or {})}
        r = executer(B, choix, en, avant)
        if r is None or any(str(r.get(k)) != str(x) for k, x in a["alors"].items()):
            return False
    return True


def controler_banc(B, cases_ids, labels, par_case=None):
    """Les fautes d'un banc ; [] s'il est cohérent et qu'il discrimine."""
    f = []
    noeuds = B.get("noeuds") or {}
    if B.get("debut") not in noeuds:
        f.append("banc : le nœud de départ %r n'existe pas" % B.get("debut"))
    for k, N in noeuds.items():
        for s in ("suite", "oui", "non"):
            if N.get(s) is not None and N[s] not in noeuds:
                f.append("banc : le nœud %s mène à %r, qui n'existe pas" % (k, N[s]))
        if N.get("case") and N["case"] not in cases_ids:
            f.append("banc : le nœud %s lit la case %r, qui n'est pas une case du schéma" % (k, N["case"]))
        if not N.get("case") and not N.get("fin") and N.get("suite") is None and "oui" not in N:
            f.append("banc : le nœud %s ne mène nulle part" % k)
    for v in B.get("sens", {}):
        if v not in labels:
            f.append("banc : le sens de %r est donné, mais aucune case ne propose cette étiquette" % v)
    if not B.get("attendu"):
        f.append("banc : pas de cahier des charges cas par cas (`attendu`)")
    if f:
        return f
    lues = sorted({N["case"] for N in noeuds.values() if N.get("case")})
    choixs = [(par_case or {}).get(c) or labels for c in lues]
    total = 1
    for x in choixs:
        total *= len(x)
    if total > 400000:
        return ["banc : trop de combinaisons pour le vérifier (%d cases, %d étiquettes)" % (len(lues), len(labels))]
    bons = mauvais = 0
    for combi in itertools.product(*choixs):
        if juge(B, dict(zip(lues, combi))):
            bons += 1
        else:
            mauvais += 1
        if bons and mauvais:
            break
    if not bons:
        f.append("banc : aucune façon de remplir les cases ne satisfait le cahier des charges — il dirait toujours « ✗ »")
    if not mauvais:
        f.append("banc : toute façon de remplir les cases le satisfait — il ne dit rien")
    return f


def pages(args):
    if args and all(a.endswith(".html") for a in args):
        return [pathlib.Path(a) for a in args]
    racine = pathlib.Path(args[0] if args else ICI.parent)
    return [p for p in sorted(racine.rglob("*.html")) if not any(x in str(p) for x in EXCLUS)]


def main(args):
    lus, refus, bloc = 0, [], poser.bloc()
    for p in pages(args):
        t = p.read_text(encoding="utf-8", errors="replace")
        blocs = poser.blocs_de(t)
        if 'class="sac' not in t and not blocs:
            continue
        soup = BeautifulSoup(t, "html.parser")
        schemas = soup.select("div.sac[data-sac]")
        f = []
        if blocs and not schemas and "exemple.html" not in p.name:
            f.append("porte le bloc du schéma à compléter sans s'en servir")
        if schemas:
            if len(blocs) != 1:
                f.append("%d blocs du schéma à compléter (il en faut un)" % len(blocs))
            elif blocs[0] != bloc:
                f.append("le bloc n'est pas celui de la source : python3 _outils/schema_a_completer/poser.py %s" % p)
            if "showModal" in t:
                f.append("une fenêtre modale (showModal) dans une page à schéma (n°188)")
        for i, s in enumerate(schemas, 1):
            lus += 1
            try:
                conf = json.loads(s["data-sac"])
            except ValueError as e:
                f.append("schéma %d : data-sac illisible (%s)" % (i, e))
                continue
            svg, q = s.find("svg"), s.select_one(".sac-questions")
            if not svg or not q:
                f.append("schéma %d : il faut un <svg> et un .sac-questions" % i)
                continue
            ids = {x.get("id") for x in svg.find_all(id=True)}
            radios = q.select("input[type=radio]")
            noms = {r.get("name") for r in radios}
            cases_ids, labels, par_case = [], [], {}
            if conf.get("auto") == "miroir":
                cibles = {r.get("data-miroir") for r in radios if r.get("data-miroir")}
                cases_ids = [c for c in cibles if c in ids]
                if not cases_ids:
                    f.append("schéma %d : aucune case « miroir » ne désigne un texte du dessin" % i)
            else:
                for forme, ref in (conf.get("cases") or {}).items():
                    fs = q.find("fieldset", id=ref)
                    rs = fs.select("input[type=radio]") if fs else [r for r in radios if r.get("name") == ref]
                    par_case[forme] = [r.get("value") for r in rs]
                    if forme not in ids:
                        f.append("schéma %d : la case %r n'est pas une forme du dessin" % (i, forme))
                    if not q.find("fieldset", id=ref) and ref not in noms:
                        f.append("schéma %d : le groupe %r n'existe pas dans ses questions" % (i, ref))
                    cases_ids.append(forme)
                if not cases_ids:
                    f.append("schéma %d : aucune case" % i)
            for r in radios:
                if r.get("value") not in labels:
                    labels.append(r.get("value"))
            if conf.get("banc"):
                f += ["schéma %d : %s" % (i, x) for x in controler_banc(conf["banc"], set(cases_ids), labels, par_case if conf.get("propres") else None)]
                j = conf["banc"].get("jumeau")
                if j and not s.find(id=j):
                    f.append("schéma %d : le jumeau %r n'est pas dans le schéma" % (i, j))
        if f:
            refus.append((p, f))
    if not lus:
        print("✘ aucun schéma à compléter lu : le contrôle n'a rien vérifié (n°299)")
        return 2
    for p, f in refus:
        print("✘ %s" % p)
        for x in f:
            print("    · %s" % x)
    print("%s %d schéma(s) à compléter lu(s), %d page(s) refusée(s)" % ("✔" if not refus else "✘", lus, len(refus)))
    return 1 if refus else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
