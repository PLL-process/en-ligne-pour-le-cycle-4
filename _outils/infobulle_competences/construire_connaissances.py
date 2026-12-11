# -*- coding: utf-8 -*-
"""Engendre `connaissances.json` : les « Connaissances » du programme officiel, par code de compétence (n°388).

    python3 _outils/infobulle_competences/construire_connaissances.py [--ecrire]

Source : `_ressources-communes/Documents institutionnels/Programme 2024/arrete-programme-technologie-cycle-4-2024.pdf`
(BO n°9 du 29/02/2024), lu avec `pdftotext -layout` (poppler). Le programme range ses connaissances par sous-ensemble
(« L'OST dans son environnement », « La programmation des OST »…), communes aux trois niveaux ; chaque code du dépôt
(5e_C4.1…) est rattaché au sous-ensemble de SA famille (C1 à C9) dont le tableau « Repères de progressivité »
recoupe le mieux sa formulation. Un rattachement ambigu (deux sous-ensembles à égalité) est signalé et tranché dans
`ARBITRAGE` ci-dessous, avec sa raison. Le fichier engendré n'est jamais édité à la main.
Sortie 0 : tous les codes rattachés ; 1 : un code sans sous-ensemble ou ambigu non arbitré ; 2 : PDF illisible.
"""
import json
import pathlib
import re
import subprocess
import sys
import unicodedata

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
sys.path.insert(0, str(ICI.parent))
import data_competences as D  # noqa: E402

PDF = RACINE / "_ressources-communes" / "Documents institutionnels" / "Programme 2024" / "arrete-programme-technologie-cycle-4-2024.pdf"
SORTIE = ICI / "connaissances.json"
# Rattachements ambigus tranchés à la main (code → titre du sous-ensemble), avec la raison.
ARBITRAGE = {}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9 ]", " ", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def mots(s):
    return {w[:6] for w in norm(s).split() if len(w) > 3}


def lire():
    try:
        r = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.split("\n") if r.returncode == 0 and r.stdout.strip() else None


def blocs(L):
    debuts = {}
    for fam, (t, _d, _n) in D.C_PARENT.items():
        h = [i for i, l in enumerate(L) if l.strip().startswith(t[:40])]
        if h:
            debuts[fam] = h[0]
    ordre = sorted(debuts.items(), key=lambda kv: kv[1])
    idx = [i for i, l in enumerate(L) if l.strip().startswith("Repères de progressivité")]
    out = []
    for k, i in enumerate(idx):
        j = i - 1
        while not L[j].strip():
            j -= 1
        fin = idx[k + 1] - 1 if k + 1 < len(idx) else len(L)
        c = next((x for x in range(i, fin) if L[x].strip().startswith("Connaissances")), None)
        etiq = L[c].strip() if c else "Connaissances"
        items = []
        if c:
            for x in range(c + 1, fin):
                s = L[x].strip()
                if re.match(r"^(Liens? avec|Compétences|Bulletin|©)", s):
                    break
                if not s:
                    continue
                if ord(s[0]) >= 0xE000:                       # puce de la police du PDF
                    items.append(s[1:].strip())
                elif s[0] == "o" and len(s) > 2 and s[1] == " " and items:   # sous-puce
                    items[-1] += " — " + s[2:].strip()
                elif items:
                    items[-1] += " " + s
        fam = [f for f, d in ordre if d <= i][-1]
        out.append({"titre": L[j].strip(), "famille": fam, "mots": mots(" ".join(L[i:c or fin])), "connaissances": items, "etiquette": etiq})
    return out


def construire():
    L = lire()
    if not L:
        return None, ["✘ PDF illisible (pdftotext absent ?)"]
    B = blocs(L)
    res, err = {}, []
    for niv, tab in D.COMP_BY_LEVEL.items():
        for fam, lst in tab.items():
            cand = [b for b in B if b["famille"] == fam]
            for c, txt, _d in lst:
                code = "%s_%s" % (niv, c)
                m = mots(txt)
                sc = sorted(((len(m & b["mots"]) / max(1, len(m)), b["titre"], b) for b in cand), key=lambda x: -x[0])
                if code in ARBITRAGE:
                    b = next(x for x in cand if x["titre"] == ARBITRAGE[code])
                elif not sc or sc[0][0] < 0.6:
                    err.append("✘ %s : aucun sous-ensemble de %s ne recoupe sa formulation" % (code, fam)); continue
                elif len(sc) > 1 and sc[0][0] - sc[1][0] < 0.1:
                    err.append("✘ %s : ambigu entre « %s » et « %s » (à arbitrer)" % (code, sc[0][1], sc[1][1])); continue
                else:
                    b = sc[0][2]
                if not b["connaissances"]:
                    err.append("✘ %s : « %s » sans connaissances lues" % (code, b["titre"])); continue
                res[code] = {"ensemble": b["titre"], "etiquette": b["etiquette"], "connaissances": [re.sub(r"\s+", " ", x).strip() for x in b["connaissances"]]}
    return res, err


def main(argv):
    res, err = construire()
    if res is None:
        print(err[0]); return 2
    for e in err:
        print(e)
    print("%d code(s) rattaché(s) sur %d" % (len(res), sum(len(v) for t in D.COMP_BY_LEVEL.values() for v in t.values())))
    if "--ecrire" in argv and not err:
        SORTIE.write_text(json.dumps(res, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print("écrit :", SORTIE.relative_to(RACINE))
    return 1 if err else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
