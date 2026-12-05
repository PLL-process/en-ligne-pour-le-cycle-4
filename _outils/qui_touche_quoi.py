# -*- coding: utf-8 -*-
"""qui_touche_quoi.py — ce que les autres sessions ont en cours, et ce qui chevauche ta branche (règle d'or n°383).

    python3 _outils/qui_touche_quoi.py [--heures 24] [--sans-fetch]

POURQUOI
--------
Plusieurs sessions travaillent sur le dépôt en même temps, chacune dans son conteneur : elles ne se voient pas. Pascal,
le 05/12/2026 : « Il y a d'autres sessions actives en parallèle. Attention aux conflits. Ce serait bien si chacune
sache ce qui se passe afin d'être efficace. » Le même jour, deux lots avaient pris le même numéro de règle d'or
(n°378, PR #1115 et #1116), et une séquence (4e_C9.1) recevait deux lots en quelques heures (#1113, #1119).

Ce que les autres font n'est visible que sur GitHub : leurs PR ouvertes, et leurs branches poussées. Cet outil les lit.

CE QU'IL LIT (GitHub, par `gh api`, en lecture seule)
------------------------------------------------------
  · les PR ouvertes vers main, brouillons compris, et leurs fichiers ;
  · les branches poussées depuis --heures (24 par défaut) qui ne sont pas encore dans main, et leurs fichiers ;
  · dans le journal de chacun de ces lots, les lignes ajoutées au registre (« | 383 | … ») : les numéros déjà pris.
Et, en local : ta branche, ses commits absents de main, et ce qui n'est pas encore commité.

CE QU'IL DIT
------------
  · chaque lot en cours : sa PR (ou « sans PR »), son âge, ses dossiers (une séquence = un dossier) ;
  · ⚠ un FICHIER de ta branche que touche aussi un autre lot (hors fichiers communs) — sortie 1 ;
  · · un DOSSIER partagé, sans fichier commun : à surveiller, pas un refus ;
  · les fichiers communs (journal, nouveautés, audit, index, registre, accès rapide) ne comptent pas : chaque lot y
    écrit, et `resoudre_conflits_communs.py` les fusionne ;
  · les numéros de règle d'or : le dernier de main, ceux que des lots en cours ont pris, le prochain libre ; un numéro
    de ta branche déjà pris ailleurs — sortie 1.

Sortie : 0 rien ne chevauche · 1 un chevauchement de fichier ou de numéro · 2 GitHub illisible (pas de `gh`, pas de
réseau) : l'outil n'a rien vu, ce n'est pas un feu vert (règle n°299).
Banc : python3 _outils/tests_qui_touche_quoi.py (les fonctions pures, sans réseau).
"""
import datetime as dt
import json
import pathlib
import re
import subprocess
import sys

DEPOT = "PLL-process/en-ligne-pour-le-cycle-4"
RACINE = pathlib.Path(__file__).resolve().parent.parent
#: les fichiers où chaque lot écrit : fusionnés par resoudre_conflits_communs.py, ou régénérés
COMMUNS = re.compile(r"^(index\.html|README\.md|audit_couverture\.(csv|json)|nouveautes\.json|JOURNAL_DES_DECISIONS\.md"
                     r"|docs/REGISTRE_DES_REGLES_OR\.md|_outils/index_complements\.json|SKILLS_AUDIT\.md)$")
REGISTRE = re.compile(r"^\+\| (\d{2,4}) \|", re.M)


# ── fonctions pures (banc : tests_qui_touche_quoi.py) ─────────────────────────────────────────────────────────────

def commun(chemin):
    return bool(COMMUNS.match(chemin))


def zone(chemin):
    """le dossier qui fait l'unité de travail : une séquence (theme-…/Cx/niveau/lot), un outil, un skill"""
    p = chemin.split("/")
    if p[0].startswith("theme-"):
        return "/".join(p[:4]) if len(p) > 4 else "/".join(p[:-1]) or chemin
    if p[0] in ("_outils", "docs"):
        return "/".join(p[:2])                           # un outil, ou un dossier d'outils
    if p[0] == ".claude" and len(p) > 3:
        return "/".join(p[:3])
    return chemin if len(p) == 1 else "/".join(p[:-1])


def court(z):
    """une zone lisible : le dernier dossier d'une séquence, sinon la zone"""
    p = z.split("/")
    return p[-1] if p[0].startswith("theme-") and len(p) >= 4 else z


def numeros_ajoutes(patch):
    """les numéros que des lignes AJOUTÉES au tableau du registre réservent"""
    return sorted({int(n) for n in REGISTRE.findall(patch or "")})


def dernier_numero(journal):
    """le plus grand numéro du tableau du registre, en tête du journal"""
    ns = [int(n) for n in re.findall(r"^\| (\d{2,4}) \|", journal, re.M)]
    return max(ns) if ns else 0


def chevauchements(mes_fichiers, lots, moi=None):
    """[(lot, fichiers communs aux deux, zones partagées sans fichier commun)] — fichiers communs exclus"""
    mes = {f for f in mes_fichiers if not commun(f)}
    mes_zones = {zone(f) for f in mes}
    out = []
    for lot in lots:
        if moi and lot["branche"] == moi:
            continue
        leurs = {f for f in lot["fichiers"] if not commun(f)}
        memes = sorted(mes & leurs)
        zones = sorted(({zone(f) for f in leurs} & mes_zones) - {zone(f) for f in memes})
        if memes or zones:
            out.append((lot, memes, zones))
    return out


def conflits_de_numeros(mes_numeros, lots, dernier_main, moi=None):
    """[(numéro, qui l'a déjà)] — pris par un autre lot en cours, ou déjà dans main"""
    pris = {}
    for lot in lots:
        if moi and lot["branche"] == moi:
            continue
        for n in lot.get("numeros", []):
            pris.setdefault(n, lot["nom"])
    out = []
    for n in mes_numeros:
        if n in pris:
            out.append((n, pris[n]))
        elif n <= dernier_main:
            out.append((n, "main"))
    return out


def age(iso, maintenant=None):
    t = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    m = (maintenant or dt.datetime.now(dt.timezone.utc)) - t
    minutes = int(m.total_seconds() // 60)
    return "il y a %d min" % minutes if minutes < 120 else "il y a %d h" % (minutes // 60)


# ── GitHub et git ─────────────────────────────────────────────────────────────────────────────────────────────────

def gh(chemin):
    r = subprocess.run(["gh", "api", chemin], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).strip()[:300])
    return json.loads(r.stdout)


def git(*args):
    r = subprocess.run(["git", "-C", str(RACINE)] + list(args), capture_output=True, text=True, encoding="utf-8",
                       errors="replace")       # un en-tête de diff peut couper un caractère accentué en deux
    return r.stdout if r.returncode == 0 else None


def lots_en_cours(heures):
    lots, vus = [], set()
    for pr in gh("repos/%s/pulls?state=open&base=main&per_page=100" % DEPOT):
        b = pr["head"]["ref"]
        fichiers, numeros = [], []
        for page in (1, 2, 3):
            fs = gh("repos/%s/pulls/%d/files?per_page=100&page=%d" % (DEPOT, pr["number"], page))
            for f in fs:
                fichiers.append(f["filename"])
                if f["filename"] == "JOURNAL_DES_DECISIONS.md":
                    numeros = numeros_ajoutes(f.get("patch"))
            if len(fs) < 100:
                break
        lots.append({"nom": "#%d" % pr["number"], "branche": b, "brouillon": pr.get("draft"), "titre": pr["title"],
                     "quand": pr["updated_at"], "fichiers": fichiers, "numeros": numeros})
        vus.add(b)
    limite = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=heures)
    poussees = {}
    for page in (1, 2, 3):
        evs = gh("repos/%s/events?per_page=100&page=%d" % (DEPOT, page))
        for e in evs:
            if e["type"] != "PushEvent":
                continue
            ref = e["payload"].get("ref", "")
            quand = e["created_at"]
            if not ref.startswith("refs/heads/") or dt.datetime.fromisoformat(quand.replace("Z", "+00:00")) < limite:
                continue
            b = ref[len("refs/heads/"):]
            if b != "main" and b not in vus and b not in poussees:
                poussees[b] = quand
        if len(evs) < 100:
            break
    for b, quand in poussees.items():
        try:
            c = gh("repos/%s/compare/main...%s" % (DEPOT, b))
        except RuntimeError:
            continue                                     # branche supprimée depuis
        if not c.get("ahead_by"):
            continue                                     # déjà dans main
        fichiers = [f["filename"] for f in c.get("files", [])]
        numeros = []
        for f in c.get("files", []):
            if f["filename"] == "JOURNAL_DES_DECISIONS.md":
                numeros = numeros_ajoutes(f.get("patch"))
        lots.append({"nom": "sans PR", "branche": b, "brouillon": None, "titre": "", "quand": quand,
                     "fichiers": fichiers, "numeros": numeros})
    return lots


def ma_branche(sans_fetch):
    # une référence nommée, jamais FETCH_HEAD : toute autre récupération (la branche relais de chantiers_en_cours.py)
    # le remplace, et la branche se comparait alors à relais (05/12/2026 : 659 commits « à soi »)
    if not sans_fetch:
        git("fetch", "-q", "origin", "+refs/heads/main:refs/remotes/origin/main")
    base = "refs/remotes/origin/main" if git("rev-parse", "-q", "--verify", "refs/remotes/origin/main") else "FETCH_HEAD"
    branche = (git("rev-parse", "--abbrev-ref", "HEAD") or "?").strip()
    commits = git("log", "--name-only", "--format=", "%s..HEAD" % base) or ""
    fichiers = {l for l in commits.splitlines() if l.strip()}
    fusion = git("rev-parse", "-q", "--verify", "MERGE_HEAD")
    if fusion:
        # pendant la fusion de main dans la branche, l'index porte aussi tout ce que main apporte : on compare l'arbre de
        # travail à ce qui est fusionné, pour ne garder que le travail de la branche (05/12/2026 : 4 068 fichiers « à soi »)
        fichiers |= {l for l in (git("diff", "--name-only", fusion.strip()) or "").splitlines() if l.strip()}
        statut = [l for l in (git("status", "--porcelain") or "").splitlines() if l.startswith("??")]
    else:
        statut = (git("status", "--porcelain") or "").splitlines()
    for l in statut:
        chemin = l[3:].split(" -> ")[-1].strip().strip('"')
        if chemin:
            fichiers.add(chemin)
    diff = git("diff", "%s...HEAD" % base, "--", "JOURNAL_DES_DECISIONS.md") or ""
    diff += git("diff", "--", "JOURNAL_DES_DECISIONS.md") or ""
    journal_main = git("show", "%s:JOURNAL_DES_DECISIONS.md" % base) or ""
    return branche, sorted(fichiers), numeros_ajoutes(diff), dernier_numero(journal_main)


def main(argv):
    heures = 24
    if "--heures" in argv:
        heures = int(argv[argv.index("--heures") + 1])
    try:
        lots = lots_en_cours(heures)
    except (RuntimeError, FileNotFoundError, json.JSONDecodeError) as e:
        print("⛔ EN PANNE — GitHub illisible (%s). Rien n'a été vu : ce n'est pas un feu vert (règle n°299)." % e)
        print("   Sans `gh` : regarder à la main https://github.com/%s/pulls et /branches." % DEPOT)
        return 2
    branche, mes, mes_numeros, dernier = ma_branche("--sans-fetch" in argv)
    autres = [l for l in lots if l["branche"] != branche]
    print("Lots en cours sur GitHub (PR ouvertes, branches poussées depuis %d h et pas encore dans main) : %d" % (heures, len(autres)))
    for l in sorted(autres, key=lambda x: x["quand"], reverse=True):
        zs = sorted({court(zone(f)) for f in l["fichiers"] if not commun(f)})
        etiquette = l["nom"] + (" (brouillon)" if l["brouillon"] else "")
        print("  %-14s %s · %s · %s" % (etiquette, l["branche"], age(l["quand"]), ", ".join(zs[:6]) + (" …" if len(zs) > 6 else "") or "fichiers communs seulement"))
        if l["numeros"]:
            print("  %-14s numéro(s) pris : %s" % ("", ", ".join("n°%d" % n for n in l["numeros"])))
    print()
    pris = sorted({n for l in autres for n in l["numeros"]})
    prochain = max([dernier] + pris + mes_numeros) + 1
    print("Règles d'or : main va jusqu'à n°%d%s ; prochain numéro libre : n°%d."
          % (dernier, " ; pris par des lots en cours : " + ", ".join("n°%d" % n for n in pris) if pris else "", prochain))
    if branche == "main" and not mes:
        print("\nTu es sur main, sans changement : choisis un lot qui ne figure pas ci-dessus, et pousse ta branche dès"
              " ton premier commit (c'est ainsi que les autres sessions te voient).")
        return 0
    print("\nTa branche : %s — %d fichier(s) changé(s)%s" % (branche, len(mes), (", numéro(s) " + ", ".join("n°%d" % n for n in mes_numeros)) if mes_numeros else ""))
    ch = chevauchements(mes, autres)
    num = conflits_de_numeros(mes_numeros, autres, dernier)
    dur = False
    for lot, memes, zones in ch:
        if memes:
            dur = True
            print("⚠ %s (%s) touche aussi : %s" % (lot["nom"], lot["branche"], ", ".join(memes[:8]) + (" …" if len(memes) > 8 else "")))
        else:
            print("· %s (%s) travaille dans le même dossier : %s — à surveiller" % (lot["nom"], lot["branche"], ", ".join(court(z) for z in zones)))
    for n, qui in num:
        dur = True
        print("⚠ le numéro n°%d de ta branche est déjà pris (%s) : prends le n°%d" % (n, qui, prochain))
    if dur:
        print("\nQue faire : attendre la fusion de l'autre lot puis repartir de main, ou te limiter à d'autres fichiers ;"
              " les fichiers communs, eux, se fusionnent par resoudre_conflits_communs.py.")
        return 1
    print("✅ aucun fichier de ta branche n'est touché par un autre lot en cours (fichiers communs mis à part)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
