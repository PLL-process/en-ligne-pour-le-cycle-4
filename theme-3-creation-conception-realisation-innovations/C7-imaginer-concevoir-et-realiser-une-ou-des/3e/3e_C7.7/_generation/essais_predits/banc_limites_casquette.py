"""Contrôle du n°334 : la limite d'un profil n'est pas une loi physique.
Usage : python chemin/vers/banc_limites_casquette.py (sans dépendance).
"""
from pathlib import Path
from html.parser import HTMLParser
from math import tan, radians, atan, degrees

base = Path(__file__).resolve().parents[2]
seq = (base / "sequence_3e_C7.7_produire-le-boitier.html").read_text()
ep = (base / "_generation/essais_predits/ep-casquette.ep").read_text()
eleve = (base / "synthese_eleve_3e_C7.7.html").read_text()
prof = (base / "synthese_professeur_3e_C7.7.html").read_text()
lexique = (base / "lexique_3e_C7.7.html").read_text()
moyens = (base / "moyens.py").read_text()
atelier = (base / "atelier.py").read_text()
tests = []
def check(name, cond):
    tests.append((name, bool(cond)))
for name, txt in (("source", ep), ("page", seq)):
    check(name + " : la conclusion ne généralise pas", "dans notre modèle" in txt and "45° n'est pas une limite universelle" in txt and "au-delà de 45°, la buse imprime dans le vide" not in txt)
    check(name + " : données et deux appuis", "56&nbsp;%" in txt and "0,55&nbsp;mm" in txt and "0,45&nbsp;mm" in txt)
    check(name + " : trois essais conservés", all(x in txt for x in ('titre: "Essai 1"', 'titre: "Essai 2"', 'titre: "Essai 3"')))
check("réponse A contextualisée", "<b>A</b>pour le profil étudié" in seq)
check("titres accessibles contextualisés", seq.count('aria-label="A — pour le profil étudié') == 3 and seq.count('title="pour le profil étudié') == 3)
check("valeurs sauvegardées et correction identiques", seq.count('value="au-delà de 45° la buse a besoin d\'un support, et le support laisse une surface rugueuse"') == 3 and seq.count('sv("a1r0", "au-delà de 45° la buse a besoin d\'un support, et le support laisse une surface rugueuse")') == 2)
check("synthèse élève contextualisée", "profil étudié" in eleve and "Au-delà de 45°, la buse a besoin" not in eleve)
check("synthèse professeur contextualisée", "profil retenu" in prof and "45° n'est pas une limite universelle" in prof)
check("lexique contextualisé", "profil étudié" in lexique and "Au-delà de 45°, une couche ne repose plus assez" not in lexique)
check("source atelier contextualisée", "avec ce profil" in atelier and "avec ce profil" in seq)
check("source des moyens contextualisée", "profil retenu" in moyens)
check("45° : 55,56 %", abs((.45-.2*tan(radians(45)))/.45 - 5/9) < 1e-10)
check("70° : appui nul", max(0, .45-.2*tan(radians(70))) == 0)
check("demi-appui géométrique : 48,366...°", 48.3 < degrees(atan(.225/.2)) < 48.5)
for name, result in tests:
    print("OK" if result else "ECHEC", name)
print(f"{sum(result for _, result in tests)}/{len(tests)}")
raise SystemExit(0 if all(result for _, result in tests) else 1)
