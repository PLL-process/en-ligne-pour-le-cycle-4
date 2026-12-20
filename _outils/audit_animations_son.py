# -*- coding: utf-8 -*-
"""Audit de la clé de voûte n°387 : une animation parle, et la voix suit chaque geste de l'élève.

    python3 _outils/audit_animations_son.py [racine] [--ecrire]

Pour chaque page du dépôt (hors archives) :
  · ses animations pas à pas (un bloc d'id « …-pas-a-pas ») ;
  · sa voix : chaque préfixe `Audio/…` déclaré, avec ses fichiers .ogg ET .mp3 (de 1 à N, sans trou) ;
  · le déclenchement : le lecteur de la page porte VOIX-AU-GESTE (la voix de l'étape montrée se joue au geste) ;
  · ses films : chaque fichier de `Films/` a-t-il une piste son (ffprobe) ?

Classement : muette (aucune voix), partielle (voix déclarée, fichiers manquants), parle (voix complète).
Un film sans piste son est « muet » : une boucle qui se regarde sans explication.

Sortie 0 : audit fait. Sortie 2 : aucune page lue (règle n°299 : un contrôle qui n'a rien vérifié est en panne).
`--ecrire` range le rapport dans docs/chantiers/AUDIT_ANIMATIONS_SON.md.

Ce qu'il NE juge PAS : la qualité de la voix (écoute de Pascal), la justesse des phrases, le sous-titrage d'un film.
Le navigateur interdit toute lecture avec le son avant un geste de l'élève : « se déclenche immédiatement » veut
dire « dès le premier geste, sans second clic ».
"""
import json
import pathlib
import re
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent
EXCLUS = ("_archive-anciennes-versions", "node_modules", ".git")
ID_ANIM = re.compile(r'id="([a-z0-9-]+-pas-a-pas)"')
VOIX = re.compile(r'["\']?voix["\']?\s*:\s*["\'](Audio/[^"\']+)["\']')
FILM = re.compile(r'Films/([\w.\-]+\.(?:mp4|webm))')
MARQUEUR = "VOIX-AU-GESTE"

# Un film sans piste son n'est pas toujours un défaut : certains sont un DOCUMENT D'OBSERVATION que l'élève regarde avant
# de répondre (une voix dirait la réponse : n°177, n°348), ou jouent sous une étape déjà parlée (deux voix se couvriraient),
# ou ne sont plus montrés. Chaque exception porte sa raison ; un film neuf n'y entre que par une décision écrite au journal
# (11/12/2026 + 18/12/2026, suite 8). Ce qui n'y figure pas reste compté comme film sans son.
MUETS_VOULUS = (
    ("5e_C1.1/Films/trois-principes_p1_lumiere.", "film source, plus montré : la page montre `trois-principes_p1_lumiere_narre` (20/12/2026)"),
    ("5e_C1.1/Films/trois-principes_p2_pesee.", "film source, plus montré : la page montre `trois-principes_p2_pesee_narre` (20/12/2026)"),
    ("5e_C1.1/Films/trois-principes_p3_rayonnement.", "film source, plus montré : la page montre `trois-principes_p3_rayonnement_narre` (20/12/2026)"),
    ("5e_C1.2/Films/trois-freins_patins.", "film source, plus montré : la page montre `trois-freins_patins_narre` (20/12/2026)"),
    ("5e_C1.2/Films/trois-freins_disque.", "film source, plus montré : la page montre `trois-freins_disque_narre` (20/12/2026)"),
    ("5e_C1.2/Films/trois-freins_tambour.", "film source, plus montré : la page montre `trois-freins_tambour_narre` (20/12/2026)"),
    ("5e_C4.1/Films/lampadaire_3d.", "film source du générateur et de son banc, plus montré : la page montre `lampadaire_3d_narre`"),
    ("3e_C4.3/Films/station-alerte_3d.", "film source du générateur et de son banc, plus montré : les pages montrent `station-alerte_3d_narre` (20/12/2026)"),
    ("5e_C4.1/Films/lampadaire_3d_sans_numeros.", "film source, plus montré : 5e_C5.1 et 5e_C6.1 montrent `lampadaire_3d_sans_numeros_narre` (20/12/2026)"),
    ("4e_C4.1/Films/jardin_3d.", "film source du générateur et de son banc, plus montré : la page montre `jardin_3d_narre` (20/12/2026)"),
)


def raison_muet_voulu(chemin):
    c = str(chemin).replace("\\", "/")
    for fragment, raison in MUETS_VOULUS:
        if fragment in c:
            return raison
    return None


def pages_de(racine):
    for p in sorted(racine.rglob("*.html")):
        if any(x in p.parts for x in EXCLUS):
            continue
        yield p


def indices(dossier, base, ext):
    """Les numéros N des fichiers `<base>N.<ext>` présents."""
    pat = re.compile(r"^%s(\d+)\.%s$" % (re.escape(base), ext))
    return sorted(int(m.group(1)) for f in dossier.glob(base + "*." + ext) for m in [pat.match(f.name)] if m)


def voix_complete(dossier, prefixe):
    """(complète, nombre d'étapes avec fichier, raison) pour un préfixe `Audio/…`."""
    sous, base = prefixe.rsplit("/", 1)
    d = dossier / sous
    ogg, mp3 = indices(d, base, "ogg"), indices(d, base, "mp3")
    n = max(ogg + mp3) if (ogg or mp3) else 0
    attendu = list(range(1, n + 1))
    if n == 0:
        return False, 0, "aucun fichier"
    if ogg != attendu or mp3 != attendu:
        return False, len(set(ogg) & set(mp3)), ".ogg %s / .mp3 %s au lieu de 1…%d" % (ogg, mp3, n)
    return True, n, ""


def a_piste_son(fichier):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                            "stream=codec_name", "-of", "csv=p=0", str(fichier)],
                           capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None                       # ffprobe absent : on ne dit rien (jamais « muet » à tort)
    if r.returncode != 0:
        return None
    return bool(r.stdout.strip())


def analyser(racine):
    racine = pathlib.Path(racine).resolve()
    source_js = ICI / "lecteur_pas_a_pas" / "lecteur.js"
    source_geste = source_js.exists() and MARQUEUR in source_js.read_text(encoding="utf-8")
    pages, films = [], {}
    lues = 0
    for p in pages_de(racine):
        t = p.read_text(encoding="utf-8", errors="replace")
        lues += 1
        ids = sorted(set(ID_ANIM.findall(t)))
        prefixes = sorted(set(VOIX.findall(t)))
        refs = sorted(set(FILM.findall(t)))
        if not (ids or prefixes or refs):
            continue
        voix = []
        for pre in prefixes:
            ok, n, raison = voix_complete(p.parent, pre)
            voix.append({"prefixe": pre, "complete": ok, "etapes": n, "raison": raison})
        bons = sum(1 for v in voix if v["complete"])
        if ids and bons == 0:
            etat = "muette" if not voix else "partielle"
        elif ids and (bons < len(ids) or len(voix) > bons):
            etat = "partielle"
        else:
            etat = "parle" if ids else "-"
        pages.append({
            "page": str(p.relative_to(racine)), "animations": ids, "voix": voix, "etat": etat,
            "geste": bool(ids and bons and MARQUEUR in t), "films_cites": refs,
        })
        for f in refs:
            for cand in (p.parent / "Films" / f,):
                if cand.exists() and cand not in films:
                    films[cand] = a_piste_son(cand)
    for f in sorted(racine.rglob("Films/*.mp4")):
        if not any(x in f.parts for x in EXCLUS) and f not in films:
            films[f] = a_piste_son(f)
    return {"racine": racine, "lues": lues, "pages": pages, "films": films, "source_geste": source_geste}


def resume(a):
    anim = sum(len(p["animations"]) for p in a["pages"])
    pa = [p for p in a["pages"] if p["animations"]]
    return {
        "pages_lues": a["lues"],
        "pages_avec_animation": len(pa),
        "animations": anim,
        "animations_sur_pages_qui_parlent": sum(len(p["animations"]) for p in pa if p["etat"] == "parle"),
        "pages_muettes": [p["page"] for p in pa if p["etat"] == "muette"],
        "pages_partielles": [p["page"] for p in pa if p["etat"] == "partielle"],
        "films": len(a["films"]),
        "films_muets": sorted(str(f.relative_to(a["racine"])) for f, s in a["films"].items()
                              if s is False and not raison_muet_voulu(f)),
        "films_muets_voulus": sorted(str(f.relative_to(a["racine"])) for f, s in a["films"].items()
                                     if s is False and raison_muet_voulu(f)),
        "films_inconnus": sorted(str(f.relative_to(a["racine"])) for f, s in a["films"].items() if s is None),
        "voix_au_geste_dans_la_source": a["source_geste"],
        "pages_sans_geste": [p["page"] for p in pa if p["etat"] == "parle" and not p["geste"]],
    }


def rapport(a):
    r = resume(a)
    court = lambda s: s.split("/")[-1]
    L = ["# Audit de la clé de voûte n°387 — une animation parle, et la voix suit chaque geste", "",
         "Fichier engendré par `python3 _outils/audit_animations_son.py --ecrire` : ne pas éditer à la main.", "",
         "Demande de Pascal (10/12/2026) : toutes les animations doivent avoir une bande sonore explicative qui se "
         "déclenche immédiatement ; mieux, une vidéo premium, réaliste, avec bande sonore. Le navigateur interdit "
         "tout son avant un geste de l'élève : la règle dit donc « dès le premier geste, sans second clic ».", "",
         "## Mesure", "",
         "| Mesure | Valeur |", "|---|---|",
         "| Pages lues (hors archives) | %d |" % r["pages_lues"],
         "| Pages qui portent une animation pas à pas | %d |" % r["pages_avec_animation"],
         "| Animations pas à pas | %d |" % r["animations"],
         "| … sur une page dont la voix est complète | %d |" % r["animations_sur_pages_qui_parlent"],
         "| Pages muettes (aucune voix) | %d |" % len(r["pages_muettes"]),
         "| Pages à voix partielle | %d |" % len(r["pages_partielles"]),
         "| Films dans `Films/` | %d |" % r["films"],
         "| … sans piste son, à voiser | %d |" % len(r["films_muets"]),
         "| … sans piste son, muets voulus (raison au tableau) | %d |" % len(r["films_muets_voulus"]),
         "| La voix suit le geste (source du lecteur) | %s |" % ("oui" if r["voix_au_geste_dans_la_source"] else "non"),
         "| Pages qui parlent mais pas au geste | %d |" % len(r["pages_sans_geste"]), "",
         "## Pages avec animation", "",
         "| Page | Animations | Voix | État | Au geste |", "|---|---|---|---|---|"]
    ordre = {"muette": 0, "partielle": 1, "parle": 2}
    for p in sorted((x for x in a["pages"] if x["animations"]), key=lambda x: (ordre.get(x["etat"], 3), x["page"])):
        v = ", ".join("%s (%d%s)" % (court(x["prefixe"]), x["etapes"], "" if x["complete"] else " ✘") for x in p["voix"]) or "—"
        L.append("| `%s` | %d | %s | %s | %s |" % (court(p["page"]), len(p["animations"]), v, p["etat"],
                                                    "oui" if p["geste"] else "non"))
    L += ["", "## Films", "", "| Film | Piste son |", "|---|---|"]
    for f, s in sorted(a["films"].items(), key=lambda kv: str(kv[0])):
        etat = {True: "oui", False: "**aucune**", None: "inconnue (ffprobe absent)"}[s]
        if s is False and raison_muet_voulu(f):
            etat = "muet voulu : " + raison_muet_voulu(f)
        L.append("| `%s` | %s |" % (f.name, etat))
    L += ["", "## À compléter ou à remplacer", "",
          "1. **P0, animation muette** : les pages ci-dessus classées « muette » : écrire la voix (`voix.py`, Piper, "
          "PC de Pascal), poser `voix` dans l'appel du lecteur, écoute de Pascal.",
          "2. **P1, film sans piste son** : un film de `Films/` est une boucle de quelques secondes ; une vidéo qui "
          "explique porte une voix, des sous-titres et un bouton « Lancer avec le son » (pas d'autolecture : le "
          "navigateur la refuse).",
          "3. **P2, voix partielle** : fichiers manquants, à régénérer.", ""]
    return "\n".join(L) + "\n"


def main(argv):
    ecrire = "--ecrire" in argv
    args = [x for x in argv if not x.startswith("--")]
    racine = pathlib.Path(args[0]) if args else ICI.parent
    a = analyser(racine)
    if a["lues"] == 0:
        print("✘ aucune page lue : rien n'a été vérifié (règle n°299)")
        return 2
    r = resume(a)
    print("%d page(s) lue(s) · %d animation(s) pas à pas sur %d page(s)" %
          (r["pages_lues"], r["animations"], r["pages_avec_animation"]))
    print("voix complète : %d animation(s) ; pages muettes : %d ; partielles : %d" %
          (r["animations_sur_pages_qui_parlent"], len(r["pages_muettes"]), len(r["pages_partielles"])))
    print("films : %d, sans piste son à voiser : %d (muets voulus : %d) ; la voix suit le geste (source) : %s" %
          (r["films"], len(r["films_muets"]), len(r["films_muets_voulus"]), "oui" if r["voix_au_geste_dans_la_source"] else "non"))
    if ecrire:
        cible = racine / "docs" / "chantiers" / "AUDIT_ANIMATIONS_SON.md"
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(rapport(a), encoding="utf-8")
        print("rapport écrit :", cible.relative_to(racine))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
