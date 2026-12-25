#!/usr/bin/env python3
"""rapport_audit.py — l'état des lieux des trois thèmes, en un fichier, rejouable.

POURQUOI (07/11/2026)
---------------------
Pascal : « il faudrait un audit des trois thèmes ainsi qu'une boucle d'améliorations
possible sur tous les plans ». Le dépôt a déjà les outils qui mesurent (matrice de
couverture, `verif_regles_audit.py`, les contrôles de `_outils/`, les bancs, les
générateurs) ; il n'avait pas la page qui les lit tous ensemble et dit, par priorité, ce
qui reste à faire. Ce script l'écrit. Il ne corrige rien : il mesure, classe, et laisse
les décisions à Pascal (liste à cocher en fin de rapport).

CE QU'IL LIT
------------
  1. Couverture : `audit_couverture.csv` (statut par code et par thème, anomalies notées,
     preuves manquantes).
  2. Règles d'or : `verif_regles_audit.py`, relancé ; les ✘ sont comptés par règle et par
     page. Un ✘ n'est pas forcément un défaut de la page : quand une règle tombe sur toute
     une famille de pages faites au même gabarit, c'est souvent le CONTRÔLE qui est en
     retard sur une règle plus récente (vu le 07/11 : la n°300 refuse les menus déroulants
     que la n°317 impose dans un cahier des charges). Le rapport le signale ; le crible
     « vrai défaut / contrôle périmé » reste un jugement, écrit à la main dans la section
     « Crible » quand quelqu'un l'a fait.
  3. Contrôles du site : les `controle_*.py` (rapides) et, avec `--complet`, les `.mjs`
     (Playwright, longs). Chaque contrôle : code de sortie, dernière ligne, non exécuté
     si absent ou en panne (règle n°299 : on ne déclare que ce qui a tourné).
  4. Preuves des codes COUVERT : chaque code « couvert par une séquence mutualisée »
     doit avoir, dans le QCM du lot principal, au moins deux questions marquées de son code
     (`c:"C2.2"`). Zéro question = couvert sans preuve.
  5. Dérive des générateurs (avec `--generateurs`) : le dépôt est copié hors de git, les
     générateurs sûrs y sont relancés, et les fichiers qui diffèrent du dépôt sont listés
     — une page engendrée corrigée à la main sera écrasée à la prochaine régénération
     (vu le 07/11 sur les panneaux de la bête à cornes). `build_qcms.py` n'est jamais
     relancé (skill `qcm-html-accessible`).

PRIORITÉS
---------
  P1  ce qui empêche un élève ou Pascal d'utiliser une page : lien mort, page qui ne se
      lit pas hors ligne, fabrique visible, champ qui fait zoomer, squelette cassé ;
      un code À VÉRIFIER ou ABSENT ; un COUVERT sans preuve.
  P2  un ✘ de règle d'or non criblé, un code EXISTANT À AMÉLIORER, une dérive de
      générateur, un autre contrôle rouge.
  P3  les anomalies notées dans la matrice (poids d'images, provenance, différenciation…).

    python3 _outils/rapport_audit.py                      # rapide (≈ 5 min)
    python3 _outils/rapport_audit.py --complet            # + contrôles Playwright
    python3 _outils/rapport_audit.py --generateurs        # + dérive des générateurs
    python3 _outils/rapport_audit.py --sortie <fichier.md>
Sortie par défaut : docs/audits/RAPPORT_AUDIT_<AAAA-MM-JJ>.md
"""
import collections
import csv
import datetime as dt
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

RACINE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
THEMES = {"1": "theme-1-objets-systemes-usages-interactions",
          "2": "theme-2-structure-fonctionnement-comportement",
          "3": "theme-3-creation-conception-realisation-innovations"}

CONTROLES_PY = ["controle_liens.py", "controle_regles_visibles.py", "controle_tactile.py",
                "controle_hierarchie.py", "controle_mode_essentiel.py", "controle_debordement.py",
                "controle_competences.py", "controle_formulations.py", "controle_impression_papier.py",
                "controle_boutons_vivants.py", "controle_longueurs.py", "controle_regle4.py",
                "controle_medias.py", "controle_sigles.py", "controle_unites.py",
                "controle_fichiers_telechargeables.py", "controle_atteignabilite.py",
                "controle_rapports_tests.py", "controle_blocs_dessines.py", "controle_schemas.mjs",
                "controle_sauvegarde_locale.py", "controle_gestes_outil.py", "controle_licence.py",
                "controle_ordre_propositions.py", "controle_mode_mission.py",
                "controle_schema_sous_les_yeux.py", "controle_flux_animes.py",
                "controle_correction_complete.py", "controle_correction_illustree.py", "controle_chaine_a_completer.py",
                "registre_regles.py", "controle_consigne_question.py", "controle_mouvement.py",
                "controle_consignes_a_la_ligne.py",
                # 05/12/2026 — clé de voûte n°378 (en essai) : mesures, sortie 0 ; la dernière ligne est le bilan
                "audit_densite_lecture.py", "controle_voix_consignes.py", "controle_jetons_couleurs.py",
                # 05/12/2026 (soir) — règle d'or n°384 : le site se garde hors ligne (bloc « réseau », page de secours)
                "controle_site_garde.py",
                # 09/12/2026 — veille : la clé des réponses ne dessine pas de motif (mesure en essai, sortie 0)
                "controle_cle_reponses.py",
                # 10/12/2026 — veille : une définition n'emploie pas le mot qu'elle définit ; un focus effacé a un
                # remplaçant visible (mesures en essai, sortie 0)
                "controle_definition_circulaire.py", "controle_focus_visible.py",
                # 19/12/2026 — un labo ajouté à une séquence vient après les activités, dit « facultatif » et sa durée
                # (lecture des pages ; `--navigateur` joue aussi les boutons des volets : skill `labo-a-hauteur-d-eleve`)
                "controle_labos.py",
                # 20/12/2026 — veille : deux propositions d'une même question ne disent pas la même chose (mesure en essai, sortie 0)
                "controle_propositions_jumelles.py", "controle_image_qui_souffle.py"]
#: `controle_indices_qcm.mjs` et `controle_axe.mjs` inscrits le 15/11/2026 (audit #721). Le second dit « en panne »
#: (sortie 2) tant qu'`axe-core` manque à la session : c'est la vérité (règle n°299), pas un rouge à cribler.
CONTROLES_MJS = ["controle_squelette.mjs", "controle_hors_ligne.mjs", "controle_impression.mjs",
                 "controle_verrous.mjs", "controle_contraste_liens.mjs", "controle_code_colore.mjs",
                 "controle_indices_qcm.mjs", "controle_axe.mjs",
                 # 18/12/2026 — veille : la forme du texte ne gêne pas l'élève dyslexique (mesure en essai, sortie 0)
                 "controle_lisibilite_dys.mjs",
                 # 21/12/2026 — neuf regards de designers : corps, lignes, tailles, cibles de 44 px, premier écran (mesure, sortie 0)
                 "audit_design.mjs",
                 # 23/12/2026 — clé de voûte n°331, à chaque question : le schéma se voit sur chaque écran de mission
                 "controle_schema_chaque_question.mjs"]
#: les fichiers `controle_*` et `verif*` qui ne sont pas des contrôles à lancer seuls, avec la raison
HORS_AUDIT = {
    "verif_regles_audit.py": "c'est la section 2 du rapport",
    "verif_qcm_coherence.mjs": "se lance sur un QCM donné ; sans argument, il ne lit rien",
    "controle_statut.py": "le module qui lit le statut des codes, appelé par d'autres",
}


def tous_les_controles():
    """(rapides, au navigateur) : les deux listes d'en haut, puis TOUT contrôle de `_outils/` qu'on n'a pas pensé à y inscrire.
    Le 24/12/2026, 38 contrôles sur 98 n'étaient dans aucune liste : six étaient rouges sans que l'audit le dise."""
    connus = set(CONTROLES_PY) | set(CONTROLES_MJS) | set(HORS_AUDIT)
    autres = [f for f in sorted(os.listdir(os.path.join(RACINE, "_outils")))
              if re.fullmatch(r"(?:controle|verif(?:ier)?)_\w+\.(?:py|mjs)", f) and f not in connus]
    return CONTROLES_PY + [f for f in autres if f.endswith(".py")], CONTROLES_MJS + [f for f in autres if f.endswith(".mjs")]


#: un rouge ici empêche d'utiliser la page : P1
BLOQUANTS = {"controle_liens.py", "controle_regles_visibles.py", "controle_tactile.py",
             "controle_squelette.mjs", "controle_hors_ligne.mjs", "controle_medias.py"}

#: générateurs relancés sans danger dans une COPIE (jamais build_qcms.py)
GENERATEURS = [
    ("theme-1-objets-systemes-usages-interactions/ateliers-representations/_generation", "build.py"),
    ("theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-planification/_generation", "build_atelier.py"),
    ("theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/_generation", "build_tp.py ../scenarios/tp_5e_de_onshape.json"),
    ("theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/_generation", "build_tp.py ../scenarios/tp_5e_de_calottes.json"),
    ("theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/_generation", "build_tp.py ../scenarios/tp_4e_socle_assemblage.json"),
    ("theme-3-creation-conception-realisation-innovations/C7-imaginer-concevoir-et-realiser-une-ou-des/atelier-cao/_generation", "build_tp.py ../scenarios/tp_3e_boitier_etanche.json"),
    ("theme-3-creation-conception-realisation-innovations/C9-concevoir-ecrire-tester-et-mettre-au-point/3e/3e_C9.2", "generer_les_quatre_pages.py"),
    (".", "_outils/generer_lexique.py --tous theme-1-objets-systemes-usages-interactions theme-2-structure-fonctionnement-comportement theme-3-creation-conception-realisation-innovations"),
]


#: poseurs rejoués dans la copie après les générateurs et le bloc n°384 (20/12/2026) : (dossier, commande, libellé)
POSEURS_APRES = [
    (".", "_outils/voix_consignes/poser.py", "les voix des consignes reposées, n°379"),
    ("theme-1-objets-systemes-usages-interactions", "_transfert/poser.py", "les contre-épreuves du thème 1 reposées"),
]


def lancer(cmd, cwd=RACINE, timeout=1800):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout,
                           env={**os.environ, "PLAYWRIGHT_BROWSERS_PATH": os.environ.get("PLAYWRIGHT_BROWSERS_PATH", "/opt/pw-browsers")})
        return p.returncode, (p.stdout + p.stderr)
    except subprocess.TimeoutExpired:
        return -1, "délai dépassé (%d s)" % timeout
    except FileNotFoundError as e:
        return -2, str(e)


# ── 1. couverture ───────────────────────────────────────────────────────────
def couverture():
    rows = list(csv.DictReader(open(os.path.join(RACINE, "audit_couverture.csv"), encoding="utf-8-sig"), delimiter=";"))
    par_theme = collections.defaultdict(collections.Counter)
    for r in rows:
        par_theme[r["theme"]][r["statut"]] += 1
    non_complets = [r for r in rows if not r["statut"].startswith("COMPLET")]
    anomalies = [r for r in rows if r.get("anomalies", "").strip()]
    return rows, par_theme, non_complets, anomalies


# ── 2. règles d'or ──────────────────────────────────────────────────────────
def regles_or():
    code, out = lancer([sys.executable, "_outils/verif_regles_audit.py"], timeout=1800)
    page = None
    par_regle = collections.defaultdict(list)       # règle -> [(page, message)]
    par_page = collections.defaultdict(set)
    for l in out.split("\n"):
        if ".html" in l and not l.strip().startswith(("✔", "✘", "·")):
            m = re.search(r"(theme-\S+?\.html)", l)
            if m:
                page = m.group(1)
        m = re.search(r"✘\s*(n°\d+)\s*([^ ].*?)\s{2,}(.*)$", l) or re.search(r"✘\s*(n°\d+)\s*(\S.*)$", l)
        if m and page:
            regle = m.group(1)
            msg = (m.group(3) if m.lastindex == 3 else m.group(2)).strip()
            par_regle[regle].append((page, msg))
            par_page[page].add(regle)
    return code, par_regle, par_page


# ── 3. contrôles du site ────────────────────────────────────────────────────
def controles(complet):
    res = []
    rapides, navigateur = tous_les_controles()
    liste = rapides + (navigateur if complet else [])
    for c in liste:
        chemin = os.path.join(RACINE, "_outils", c)
        if not os.path.exists(chemin):
            res.append((c, None, "absent"))
            continue
        cmd = ["node", chemin] if c.endswith(".mjs") else [sys.executable, chemin]
        code, out = lancer(cmd, timeout=3600 if c.endswith(".mjs") else 900)
        lignes = [l for l in out.strip().split("\n") if l.strip() and not l.strip().startswith("at ")]
        res.append((c, code, (lignes[-1] if lignes else "")[:220]))
    return res


# ── 4. preuves des COUVERT ──────────────────────────────────────────────────
def questions_de_la_matrice(dossier, code):
    """Les questions de QCM que la matrice de couverture du lot rattache à `code` (22/11/2026).

    Décision du 22/11/2026 (audit #867, carte blanche de Pascal) sur la convention `c:"Cx.y"` :
    on ne réétiquette pas les QCM marqués par famille (`EN`, `CON`, `ELA`…) — l'étiquette sert à
    l'élève — mais la preuve se lit alors dans la MATRICE du lot, qui relie déjà chaque notion à
    un code et à des numéros de questions. Rendu : le nombre de questions (0 si la matrice nomme
    le code sans question), ou None si aucune matrice lisible ne nomme ce code.
    Formats lus : séparateur « ; » ou « , », une colonne de code (« code », « competence »…) et
    une colonne de questions (« qcm_questions », « questions_qcm », « question du QCM »), les
    numéros écrits « 3-5;7 », « 1,2 », « q1 ».
    """
    import csv as _csv
    total, nomme = set(), False
    for m in sorted(os.listdir(dossier)) if os.path.isdir(dossier) else []:
        if not (re.match(r"matrice", m, re.I) and m.lower().endswith(".csv")):
            continue
        try:
            texte = open(os.path.join(dossier, m), encoding="utf-8-sig").read()
        except OSError:
            continue
        entete = texte.split("\n", 1)[0]
        sep = ";" if entete.count(";") > entete.count(",") else ","
        lignes = list(_csv.reader(texte.splitlines(), delimiter=sep))
        if not lignes:
            continue
        noms = [c.strip().lower() for c in lignes[0]]
        i_code = next((i for i, c in enumerate(noms) if c in ("code", "competence", "compétence", "codes")), None)
        i_q = next((i for i, c in enumerate(noms) if "qcm" in c and "question" in c or c == "qcm_questions"), None)
        if i_code is None or i_q is None:
            continue
        for l in lignes[1:]:
            if len(l) <= max(i_code, i_q):
                continue
            codes = re.findall(r"\d?[a-z]?_?C\d\.\d+", l[i_code])
            if not any(c == code or c == code.split("_", 1)[1] for c in codes):
                continue
            nomme = True
            # le séparateur de la matrice peut être « , » : alors « 3;4 » est une seule cellule
            for morceau in re.split(r"[;,\s]+", l[i_q]):
                morceau = morceau.strip().lstrip("qQ")
                r_ = re.fullmatch(r"(\d+)\s*[-–]\s*(\d+)", morceau)
                if r_:
                    total.update(range(int(r_.group(1)), int(r_.group(2)) + 1))
                elif morceau.isdigit():
                    total.add(int(morceau))
    return len(total) if nomme else None


def preuves_couverts(rows):
    """Pour chaque code COUVERT, les questions de QCM qui le marquent (`c:"C2.2"`).

    22/11/2026 (audit #867) : la mesure lit CHAQUE QCM pour lui-même, dans TOUS les lots
    vers lesquels le README du code renvoie — et non plus le seul premier lien, ni un
    marquage « par code » déduit d'un seul QCM du lot. Avant, le QCM hérité
    `qcm_automatisation_premium.html` (marqué par code) faisait croire que le lot 4e_C4.1
    entier marquait par code : le QCM du jardin, marqué par thème (`EN`, `ID`, `PRO`,
    `RES`), comptait alors pour zéro, et 4e_C4.8/C4.9, prouvés dix fois chacun dans le
    QCM de 4e_C4.7, n'étaient pas vus. Un zéro n'est écrit que si tous les QCM lus
    marquent par code ; sinon la preuve est dite non mesurable — sauf si la matrice du lot
    rattache des questions à ce code (`questions_de_la_matrice`, même jour).
    """
    sortie = []
    for r in rows:
        if not r["statut"].startswith("COUVERT"):
            continue
        code = r["code"]                     # 5e_C2.2
        suffixe = code.split("_", 1)[1]      # C2.2
        dossier = os.path.join(RACINE, r["chemin"])
        readme = os.path.join(dossier, "README.md")
        cibles = []
        if os.path.exists(readme):
            t = open(readme, encoding="utf-8").read()
            for g in re.findall(r"\]\((\.\./[^)]+?/)[^)/]*\.html(?:#[^)]*)?\)", t):
                c = os.path.normpath(os.path.join(dossier, g))
                if c not in cibles:
                    cibles.append(c)
            if not cibles:
                m = re.search(r"\*\*(\d[a-z]_C\d\.\d+)\*\*", t)
                if m:
                    cibles.append(os.path.join(os.path.dirname(dossier), m.group(1)))
        # La mesure n'a de sens que pour un QCM qui marque ses questions par code (`c:"C2.2"`,
        # convention des lots du thème 1). Un QCM qui marque autrement (`c:"EN"`, `c:"ID"`) ou pas du
        # tout, ou un lot sans QCM à sa racine, ne dit rien : le rapport l'écrit, il n'invente pas un zéro.
        n_q, trouve, non_marques, ou = 0, False, 0, []
        for cible in cibles:
            if not os.path.isdir(cible):
                continue
            for f in sorted(os.listdir(cible)):
                if f.startswith("qcm") and f.endswith(".html"):
                    trouve = True
                    src = open(os.path.join(cible, f), encoding="utf-8").read()
                    if not re.search(r'\bc:"C\d\.\d+"', src):
                        non_marques += 1
                        continue
                    n = len(re.findall(r'\bc:"%s"' % re.escape(suffixe), src))
                    if n:
                        n_q += n
                        if cible not in ou:
                            ou.append(cible)
        if n_q == 0:
            # Le QCM ne marque pas par code : la matrice du lot peut le dire (22/11/2026).
            for cible in cibles:
                nm = questions_de_la_matrice(cible, code)
                if nm:
                    n_q = nm
                    if cible not in ou:
                        ou.append(cible)
                    break
        if n_q:
            pass
        elif not trouve:
            n_q = "pas de QCM à la racine du lot"
        elif non_marques:
            n_q = "QCM non marqué par code"
        montre = ou or [c for c in cibles if os.path.isdir(c)][:1]
        sortie.append((code, r["theme"], " + ".join(os.path.relpath(c, RACINE) for c in montre) if montre else "—",
                       n_q, r["croisement"][:80]))
    return sortie


# ── 5. dérive des générateurs ───────────────────────────────────────────────
def empreintes(racine):
    e = {}
    for d, _, fs in os.walk(racine):
        if "/.git" in d or "/_archive" in d or "node_modules" in d:
            continue
        for f in fs:
            if f.endswith((".html", ".json", ".csv", ".svg", ".md")):
                p = os.path.join(d, f)
                e[os.path.relpath(p, racine)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return e


def derive_generateurs():
    tmp = tempfile.mkdtemp(prefix="audit_copie_")
    copie = os.path.join(tmp, "depot")
    shutil.copytree(RACINE, copie, ignore=shutil.ignore_patterns(".git", "node_modules", "_archive-anciennes-versions", "__pycache__"))
    avant = empreintes(copie)
    rapports = []
    for dossier, cmd in GENERATEURS:
        parties = cmd.split()
        code, out = lancer([sys.executable] + parties, cwd=os.path.join(copie, dossier), timeout=900)
        rapports.append((dossier, cmd, code, out.strip().split("\n")[-1][:160] if out.strip() else ""))
    # 10/12/2026 (audit du jour, carte blanche) : un générateur réécrit la page SANS le bloc « réseau » de la n°384 ;
    # le skill `site-hors-ligne` dit de le reposer après toute régénération (`poser.py --tout`), et `make_index.py` et
    # `build_tp.py` le font d'eux-mêmes. Sans cette ligne, 116 pages (lexiques, ateliers, cahiers, planifications)
    # passaient pour une dérive qu'elles n'avaient pas. Le bloc est reposé dans la copie, jamais dans le dépôt.
    code, out = lancer([sys.executable, os.path.join(copie, "_outils", "hors_ligne", "poser.py"), "--tout"],
                       cwd=copie, timeout=900)
    rapports.append(("_outils/hors_ligne", "poser.py --tout (le bloc n°384 reposé après les générateurs)", code,
                     out.strip().split("\n")[-1][:160] if out.strip() else ""))
    # 20/12/2026 (audit du jour, carte blanche) : même règle pour tout bloc commun qu'un poseur pose dans toutes les
    # pages. Le bloc des voix (n°379, #1373) et les contre-épreuves du thème 1 (`_transfert/poser.py`, #1376 : « après
    # régénération, relancer ») faisaient passer 28 pages pour une dérive qu'elles n'avaient pas. Les générateurs du
    # thème 3 posent les voix eux-mêmes depuis ce jour ; `build.py` du thème 1 le fera après la fin de la session qui le
    # tient. Reposés dans la copie, jamais dans le dépôt : ce qui reste après eux est une vraie dérive.
    for dossier, cmd, libelle in POSEURS_APRES:
        chemin = os.path.join(copie, dossier)
        if not os.path.isfile(os.path.join(chemin, cmd.split()[0])):
            rapports.append((dossier, cmd, 2, "poseur introuvable : non rejoué"))
            continue
        code, out = lancer([sys.executable] + cmd.split(), cwd=chemin, timeout=900)
        rapports.append((dossier, "%s (%s)" % (cmd, libelle), code, out.strip().split("\n")[-1][:160] if out.strip() else ""))
    apres = empreintes(copie)
    changes = sorted(p for p in apres if avant.get(p) != apres[p])
    shutil.rmtree(tmp, ignore_errors=True)
    return rapports, changes


# ── le rapport ──────────────────────────────────────────────────────────────
def theme_de(chemin):
    for n, d in THEMES.items():
        if chemin.startswith(d):
            return n
    return "?"


def ecrire(sortie, complet, generateurs):
    jour = dt.date.today().isoformat()
    rows, par_theme, non_complets, anomalies = couverture()
    code_vra, par_regle, par_page = regles_or()
    ctrl = controles(complet)
    preuves = preuves_couverts(rows)
    gen = derive_generateurs() if generateurs else None

    L = []
    L.append("# Rapport d'audit des trois thèmes — %s" % jour)
    L.append("")
    L.append("*Écrit par `_outils/rapport_audit.py` (%s). Il mesure et classe ; il ne corrige rien. Les décisions sont à la fin.*" %
             ("complet" if complet else "rapide" + (", avec générateurs" if generateurs else "")))
    L.append("")
    # Résumé
    p1 = [c for c, code, _ in ctrl if c in BLOQUANTS and code not in (0, None)]
    sans_preuve = [p for p in preuves if p[3] == 0]
    non_mesurables = [p for p in preuves if isinstance(p[3], str)]
    a_verifier = [r for r in non_complets if not r["statut"].startswith("COUVERT") and not r["statut"].startswith("EXISTANT")]
    n_x = sum(len(v) for v in par_regle.values())
    L.append("## Résumé")
    L.append("")
    L.append("| | Compte | Priorité |")
    L.append("|---|---|---|")
    L.append("| Contrôles bloquants rouges | %d (%s) | P1 |" % (len(p1), ", ".join(p1) or "aucun"))
    L.append("| Codes À VÉRIFIER / ABSENT | %d | P1 |" % len(a_verifier))
    L.append("| Codes COUVERT sans preuve au QCM (0 question marquée, QCM marqué par code) | %d sur %d | P1 |" % (len(sans_preuve), len(preuves)))
    L.append("| Codes COUVERT dont la preuve n'est pas mesurable (QCM non marqué par code, ou absent de la racine) | %d sur %d | décision |" % (len(non_mesurables), len(preuves)))
    L.append("| ✘ de règles d'or (à cribler) | %d sur %d pages | P2 |" % (n_x, len(par_page)))
    L.append("| Codes EXISTANT À AMÉLIORER | %d | P2 |" % sum(1 for r in non_complets if r["statut"].startswith("EXISTANT")))
    if gen:
        L.append("| Fichiers qu'une régénération changerait | %d | P2 |" % len(gen[1]))
    L.append("| Anomalies notées dans la matrice | %d codes | P3 |" % len(anomalies))
    L.append("")

    # Couverture
    L.append("## 1. Couverture (pédagogie) — 114 codes")
    L.append("")
    L.append("| Thème | " + " | ".join(sorted({s for c in par_theme.values() for s in c})) + " |")
    statuts = sorted({s for c in par_theme.values() for s in c})
    L.append("|---|" + "---|" * len(statuts))
    for t in ("1", "2", "3"):
        L.append("| %s | " % t + " | ".join(str(par_theme[t].get(s, 0)) for s in statuts) + " |")
    L.append("")
    L.append("### Codes non complets")
    L.append("")
    L.append("| Code | Statut | Priorité | Ce que dit la matrice |")
    L.append("|---|---|---|---|")
    for r in non_complets:
        if r["statut"].startswith("COUVERT"):
            continue
        prio = "P2" if r["statut"].startswith("EXISTANT") else "P1"
        L.append("| %s | %s | %s | %s |" % (r["code"], r["statut"], prio, (r.get("anomalies") or r.get("preuves_manquantes") or "").replace("|", "/")[:160]))
    L.append("")
    L.append("### Codes COUVERT par mutualisation : la preuve au QCM")
    L.append("")
    L.append("Preuve retenue : au moins deux questions du QCM du lot principal marquées du code (`c:\"Cx.y\"`). Zéro = couvert sans preuve (P1). "
             "La mesure ne vaut que pour les QCM qui marquent leurs questions par code (convention des lots du thème 1) ; "
             "ailleurs elle dit « non marqué » — ce qui est une décision à prendre, pas un défaut.")
    L.append("")
    L.append("| Code | Thème | Lot principal | Questions marquées | Note de la matrice |")
    L.append("|---|---|---|---|---|")
    for code, t, cible, n, note in sorted(preuves, key=lambda x: ((0 if x[3] == 0 else 1 if isinstance(x[3], str) else 2), x[0])):
        libelle = ("**0 — sans preuve**" if n == 0 else ("1 — faible" if n == 1 else (("*%s*" % n) if isinstance(n, str) else str(n))))
        L.append("| %s | %s | %s | %s | %s |" % (code, t, cible.split("/")[-1] if cible != "—" else "—", libelle, note.replace("|", "/")))
    L.append("")

    # Règles d'or
    L.append("## 2. Règles d'or (`verif_regles_audit.py`, sortie %s)" % code_vra)
    L.append("")
    L.append("| Règle | ✘ | Pages | Thèmes | Exemple de message | Lecture |")
    L.append("|---|---|---|---|---|---|")
    for regle, items in sorted(par_regle.items(), key=lambda kv: -len(kv[1])):
        pages = sorted({p for p, _ in items})
        themes = collections.Counter(theme_de(p) for p in pages)
        lecture = ("toute une famille de pages : vérifier le CONTRÔLE avant les pages" if len(pages) >= 10 else "à lire page par page")
        L.append("| %s | %d | %d | %s | %s | %s |" % (regle, len(items), len(pages),
                 " ".join("T%s:%d" % kv for kv in sorted(themes.items())), items[0][1].replace("|", "/")[:120], lecture))
    L.append("")
    L.append("### Par page")
    L.append("")
    L.append("| Page | Thème | Règles en ✘ |")
    L.append("|---|---|---|")
    for p, rs in sorted(par_page.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        L.append("| %s | %s | %s |" % (p.split("/")[-2] + "/" + p.split("/")[-1], theme_de(p), " ".join(sorted(rs, key=lambda s: int(s[2:])))))
    L.append("")
    L.append("### Crible (à remplir à la main : vrai défaut / contrôle périmé)")
    L.append("")
    L.append("*Vide tant que personne ne l'a fait. Un contrôle périmé se corrige dans `verif_regles_audit.py` (une PR) ; un vrai défaut se corrige par vague.*")
    L.append("")

    # Contrôles
    L.append("## 3. Contrôles du site (technique)")
    L.append("")
    L.append("| Contrôle | Sortie | Dernière ligne | Priorité si rouge |")
    L.append("|---|---|---|---|")
    for c, code, ligne in ctrl:
        etat = "non exécuté" if code is None else ("✅ 0" if code == 0 else "✘ %s" % code)
        L.append("| `%s` | %s | %s | %s |" % (c, etat, ligne.replace("|", "/"), "P1" if c in BLOQUANTS else "P2"))
    if not complet:
        L.append("| %s | non exécutés (lancer `--complet`) | | |" % ", ".join("`%s`" % c for c in tous_les_controles()[1]))
    L.append("")

    # Générateurs
    L.append("## 4. Dérive des générateurs")
    L.append("")
    if gen:
        rapports, changes = gen
        L.append("| Générateur | Sortie | Dernière ligne |")
        L.append("|---|---|---|")
        for d, cmd, code, ligne in rapports:
            L.append("| `%s` | %s | %s |" % (cmd.replace("../scenarios/", ""), ("✅ 0" if code == 0 else "✘ %s" % code), ligne.replace("|", "/")))
        L.append("")
        L.append("Fichiers qu'une régénération changerait (%d) — une retouche faite à la main sur ces pages sera écrasée :" % len(changes))
        L.append("")
        for p in changes[:200]:
            L.append("- `%s`" % p)
        if len(changes) > 200:
            L.append("- … et %d autres" % (len(changes) - 200))
    else:
        L.append("*Non mesurée (lancer `--generateurs`).*")
    L.append("")

    # Anomalies de la matrice
    L.append("## 5. Anomalies notées dans la matrice (pratique de classe, médias, différenciation) — P3")
    L.append("")
    mots = collections.Counter()
    for r in anomalies:
        a = r["anomalies"].lower()
        for k, lib in (("compress", "images lourdes"), ("sources_medias", "provenance des médias"), ("différenciation", "différenciation"),
                       ("n°58", "manipulation réelle (n°58)"), ("alternatif", "textes alternatifs"), ("qcm", "QCM"), ("licence", "licence")):
            if k in a:
                mots[lib] += 1
    L.append("| Famille | Codes concernés |")
    L.append("|---|---|")
    for k, v in mots.most_common():
        L.append("| %s | %d |" % (k, v))
    L.append("")
    L.append("<details><summary>Le détail, code par code (%d)</summary>" % len(anomalies))
    L.append("")
    L.append("| Code | Statut | Anomalie |")
    L.append("|---|---|---|")
    for r in anomalies:
        L.append("| %s | %s | %s |" % (r["code"], r["statut"], r["anomalies"].replace("|", "/").replace("\n", " ")[:260]))
    L.append("")
    L.append("</details>")
    L.append("")

    # Décisions
    L.append("## 6. Décisions pour Pascal")
    L.append("")
    L.append("- [ ] Ordre des vagues : P1 d'abord, puis une règle d'or par vague (la plus nombreuse en premier), puis les P3 ?")
    L.append("- [ ] Pour chaque règle qui tombe sur toute une famille : corriger le contrôle, ou les pages ?")
    L.append("- [ ] Les codes COUVERT sans preuve : ajouter deux questions au QCM du lot principal, ou retirer la mutualisation ?")
    L.append("- [ ] Les QCM non marqués par code : adopter la convention `c:\"Cx.y\"` partout (règle d'or candidate), pour que la preuve se mesure ?")
    L.append("- [ ] Les codes À VÉRIFIER (thème 3) : qui regarde, et quand ?")
    L.append("")
    os.makedirs(os.path.dirname(sortie), exist_ok=True)
    open(sortie, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return sortie


if __name__ == "__main__":
    complet = "--complet" in sys.argv
    generateurs = "--generateurs" in sys.argv
    sortie = None
    if "--sortie" in sys.argv:
        sortie = sys.argv[sys.argv.index("--sortie") + 1]
    sortie = sortie or os.path.join(RACINE, "docs", "audits", "RAPPORT_AUDIT_%s.md" % dt.date.today().isoformat())
    print("écrit :", os.path.relpath(ecrire(sortie, complet, generateurs), RACINE))
