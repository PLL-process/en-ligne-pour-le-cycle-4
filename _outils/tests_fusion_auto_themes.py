#!/usr/bin/env python3
"""Banc du flux « Fusion automatique des PR de thème » (.github/workflows/fusion-auto-themes.yml).

Le flux ne tourne que sur GitHub. Ce banc en extrait le script et le joue ici, scénario par scénario, avec un faux
`gh` : rien n'est lu ni écrit sur GitHub. Il vérifie deux choses.
1. Une fusion refusée est réessayée sur le même commit, et ne passe jamais inaperçue (24/12/2026 : 4 PR de thème sur
   49 restées ouvertes, garde verte, dans un flux terminé « en succès »).
2. Une garde lue trop tôt est relue : son contrôle « perimetre » absent, en file ou en cours dans la liste des contrôles
   juste après sa réussite (25/12/2026 : 7 PR de thème sur 32 restées ouvertes sur « perimetre = absent »). Si le
   contrôle ne se montre toujours pas, le flux échoue ; il ne fusionne jamais à l'aveugle.
3. Aucune garde n'a bougé : garde verte, contrôle « perimetre » réussi, pas d'autre contrôle en cours, ni brouillon,
   ni fork, ni étiquette attendre-Pascal, ni branche hors thème — et toujours `--match-head-commit`.

Usage : python3 _outils/tests_fusion_auto_themes.py [chemin du flux]        Sortie : 0 vert · 1 rouge · 2 en panne
"""
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import textwrap

ICI = os.path.dirname(os.path.abspath(__file__))
FLUX = os.path.join(ICI, "..", ".github", "workflows", "fusion-auto-themes.yml")
SHA = "a" * 40
DEPOT = "PLL-process/depot-de-banc"

FAUX_GH = r'''#!/usr/bin/env python3
import json, os, subprocess, sys
sc = json.load(open(os.environ["FAUX_GH"])); chemin = os.environ["FAUX_GH"] + ".etat"
etat = json.load(open(chemin)) if os.path.exists(chemin) else {"fusions": 0, "appels": [], "lectures": 0}
a = sys.argv[1:]
def pr():
    p = dict(sc["pr"])
    for n in sorted(sc.get("apres", {}), key=int):          # l'état de la PR après n tentatives de fusion
        if etat["fusions"] >= int(n): p.update(sc["apres"][n])
    return {"number": 7, "state": p["state"], "draft": p["draft"], "merged": p["merged"], "mergeable_state": p["mergeable_state"],
            "labels": [{"name": x} for x in p["labels"]], "base": {"ref": "main"},
            "head": {"ref": p["branche"], "sha": p["sha"], "repo": {"full_name": p["origine"]}}}
if a[:2] == ["pr", "merge"]:
    etat["fusions"] += 1; etat["appels"].append(a); json.dump(etat, open(chemin, "w"))
    issue = (sc["fusions"] + [sc["fusions"][-1]] * 9)[etat["fusions"] - 1]
    if issue != "ok": sys.stderr.write("Base branch was modified. Review and try the merge again.\n")
    sys.exit(0 if issue == "ok" else 1)
if a[0] == "api":
    url = a[1]
    if "/check-runs" in url:                                # « lectures » : ce que la liste des contrôles montre à la 1re, 2e… lecture
        etat["lectures"] = etat.get("lectures", 0) + 1; json.dump(etat, open(chemin, "w"))
        vues = sc.get("lectures") or [sc["controles"]]
        rep = {"check_runs": vues[min(etat["lectures"], len(vues)) - 1]}
    elif url.endswith("/status"): rep = {"total_count": 0, "state": "pending"}
    elif "/pulls?" in url: rep = [pr()]
    elif "/pulls/" in url: rep = pr()
    else: sys.stderr.write("faux gh : adresse imprévue " + url + "\n"); sys.exit(9)
    if "--jq" in a:
        sys.exit(subprocess.run(["jq", "-r", a[a.index("--jq") + 1]], input=json.dumps(rep), text=True).returncode)
    print(json.dumps(rep)); sys.exit(0)
sys.stderr.write("faux gh : commande imprévue " + " ".join(a) + "\n"); sys.exit(9)
'''

PR_VERTE = {"state": "open", "draft": False, "merged": False, "mergeable_state": "clean", "labels": [],
            "branche": "fable/theme-2/relief-banc", "sha": SHA, "origine": DEPOT}
PERIMETRE = {"name": "perimetre", "status": "completed", "conclusion": "success", "started_at": "2026-12-24T12:00:00Z"}
EN_FILE = {"name": "perimetre", "status": "queued", "conclusion": None, "started_at": "2026-12-25T11:00:00Z"}

# nom, issues des fusions, PR, état après n fusions, contrôles, garde → code de sortie, nombre de fusions tentées, mot attendu
CAS = [
    ("fusion acceptée du premier coup", ["ok"], {}, {}, [PERIMETRE], "success", 0, 1, "essai 1"),
    ("refusée deux fois puis acceptée : main bougeait", ["non", "non", "ok"], {}, {}, [PERIMETRE], "success", 0, 3, "essai 3"),
    ("refusée quatre fois, sans conflit : le flux échoue", ["non"], {}, {}, [PERIMETRE], "success", 1, 4, "::error::"),
    ("refusée, puis fusionnée par ailleurs : rien à redire", ["non"], {}, {"1": {"merged": True, "state": "closed"}}, [PERIMETRE], "success", 0, 1, "déjà fusionnée"),
    ("refusée, puis un commit arrive : on ne fusionne pas ce qu'on n'a pas validé", ["non"], {}, {"1": {"sha": "b" * 40}}, [PERIMETRE], "success", 0, 1, "un commit est arrivé"),
    ("refusée pour conflit : le flux échoue, sans insister", ["non"], {}, {"1": {"mergeable_state": "dirty"}}, [PERIMETRE], "success", 1, 1, "conflit"),
    ("garde rouge : aucune fusion", ["ok"], {}, {}, [PERIMETRE], "failure", 0, 0, "rien à fusionner"),
    ("contrôle perimetre rouge sur le commit : aucune fusion", ["ok"], {}, {}, [dict(PERIMETRE, conclusion="failure")], "success", 0, 0, "pas de fusion"),
    ("un autre contrôle encore en cours : aucune fusion", ["ok"], {}, {}, [PERIMETRE, {"name": "autre", "status": "in_progress", "conclusion": None, "started_at": "2026-12-24T12:00:00Z"}], "success", 0, 0, "on attend"),
    ("étiquette attendre-Pascal : aucune fusion", ["ok"], {"labels": ["attendre-Pascal"]}, {}, [PERIMETRE], "success", 0, 0, "attendre-Pascal"),
    ("brouillon : aucune fusion", ["ok"], {"draft": True}, {}, [PERIMETRE], "success", 0, 0, "brouillon"),
    ("PR venue d'un fork : aucune fusion", ["ok"], {"origine": "ailleurs/depot"}, {}, [PERIMETRE], "success", 0, 0, "fork"),
    ("branche hors thème : aucune fusion", ["ok"], {"branche": "fable/transversal"}, {}, [PERIMETRE], "success", 0, 0, "hors thème"),
    # la garde lue trop tôt (25/12/2026) — dernier élément : ce que montre chaque lecture, l'événement, le nombre de lectures attendu
    ("garde lue trop tôt, contrôle absent deux fois puis réussi : fusion", ["ok"], {}, {}, [PERIMETRE], "success", 0, 1, "relecture",
     {"lectures": [[], [], [PERIMETRE]], "lues": 3}),
    ("contrôle encore en file à la première lecture, puis réussi : fusion", ["ok"], {}, {}, [PERIMETRE], "success", 0, 1, "essai 1",
     {"lectures": [[EN_FILE], [PERIMETRE]], "lues": 2}),
    ("garde réussie, contrôle jamais montré : le flux échoue, sans fusionner", ["ok"], {}, {}, [], "success", 1, 0, "::error::",
     {"lectures": [[]], "lues": 5}),
    ("garde réussie, contrôle resté en file : le flux échoue, sans fusionner", ["ok"], {}, {}, [], "success", 1, 0, "::error::",
     {"lectures": [[EN_FILE]], "lues": 5}),
    ("contrôle rouge : une seule lecture, aucune fusion", ["ok"], {}, {}, [dict(PERIMETRE, conclusion="failure")], "success", 0, 0, "pas de fusion",
     {"lues": 1}),
    ("contrôle réussi du premier coup : une seule lecture", ["ok"], {}, {}, [PERIMETRE], "success", 0, 1, "essai 1", {"lues": 1}),
    ("étiquette retirée alors que la garde n'a pas encore tourné : on attend, sans erreur", ["ok"], {}, {}, [], "", 0, 0, "pas de fusion",
     {"lectures": [[]], "lues": 5, "evenement": "pull_request_target"}),
]


def script_du_flux(chemin):
    lignes = open(chemin, encoding="utf-8").read().split("\n")
    debut = next(i for i, l in enumerate(lignes) if l.strip() == "run: |")
    return textwrap.dedent("\n".join(lignes[debut + 1:])) + "\n"


def main():
    flux = sys.argv[1] if len(sys.argv) > 1 else FLUX
    if not shutil.which("jq") or not shutil.which("bash"):
        print("EN PANNE : jq ou bash introuvable — le banc ne dit rien du flux"); return 2
    try:
        script = script_du_flux(flux)
    except (OSError, StopIteration) as e:
        print("EN PANNE : script du flux introuvable (%s)" % e); return 2
    echecs = 0
    with tempfile.TemporaryDirectory() as d:
        gh = os.path.join(d, "gh")
        open(gh, "w", encoding="utf-8").write(FAUX_GH)
        os.chmod(gh, os.stat(gh).st_mode | stat.S_IEXEC)
        open(os.path.join(d, "flux.sh"), "w", encoding="utf-8").write(script)
        for i, (nom, fusions, pr, apres, controles, garde, code, tentatives, mot, *plus) in enumerate(CAS):
            plus = plus[0] if plus else {}
            sc = os.path.join(d, "cas%d.json" % i)
            json.dump({"fusions": fusions, "pr": dict(PR_VERTE, **pr), "apres": apres, "controles": controles, "lectures": plus.get("lectures")}, open(sc, "w"))
            env = dict(os.environ, PATH=d + os.pathsep + os.environ["PATH"], FAUX_GH=sc, PAUSE="0", GH_REPO=DEPOT, GH_TOKEN="banc",
                       EVENEMENT=plus.get("evenement", "workflow_run"), GARDE_CONCLUSION=garde, GARDE_SHA=SHA, GARDE_ORIGINE=DEPOT, PR_NUMERO="7")
            r = subprocess.run(["bash", os.path.join(d, "flux.sh")], env=env, capture_output=True, text=True, timeout=120)
            etat = json.load(open(sc + ".etat")) if os.path.exists(sc + ".etat") else {"fusions": 0, "appels": [], "lectures": 0}
            pb = []
            if r.returncode != code: pb.append("code %d au lieu de %d" % (r.returncode, code))
            if etat["fusions"] != tentatives: pb.append("%d fusion(s) tentée(s) au lieu de %d" % (etat["fusions"], tentatives))
            if mot not in r.stdout: pb.append("« %s » absent de la sortie" % mot)
            if "lues" in plus and etat.get("lectures", 0) != plus["lues"]: pb.append("%d lecture(s) des contrôles au lieu de %d" % (etat.get("lectures", 0), plus["lues"]))
            if any(a[-2:] != ["--match-head-commit", SHA] for a in etat["appels"]): pb.append("fusion tentée sans le commit validé par la garde")
            if pb:
                echecs += 1
                print("✘ %s — %s\n    %s" % (nom, " ; ".join(pb), (r.stdout + r.stderr).strip().replace("\n", "\n    ")[-400:]))
    print("%d / %d" % (len(CAS) - echecs, len(CAS)))
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
