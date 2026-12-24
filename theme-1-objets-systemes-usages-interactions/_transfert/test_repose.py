"""Non-régression : les 37 transferts se reposent sans changer un seul octet.

Exécution : python3 theme-1-objets-systemes-usages-interactions/_transfert/test_repose.py
Les pages réelles ne sont jamais modifiées ; la repose se fait dans une copie temporaire.
"""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent.parent
CAS = json.loads((ICI / 'cas.json').read_text(encoding='utf-8'))

with tempfile.TemporaryDirectory() as dossier:
    copie = Path(dossier)
    sources = [ICI / n for n in ('cas.json', 'poser.py', 'mission.html.in', 'voix.py')]
    sources += [ICI.parent / nom for nom in CAS]
    sources += [RACINE / '_outils' / 'voix_consignes' / n for n in ('dire.py', 'relire_dit.py', 'commun.py')]
    sources.append(RACINE / '_outils' / 'controle_voix_consignes.py')
    for source in sources:
        cible = copie / source.relative_to(RACINE)
        cible.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, cible)
    subprocess.run([sys.executable, str(copie / ICI.relative_to(RACINE) / 'poser.py')], check=True)
    for nom in CAS:
        source = ICI.parent / nom
        assert (copie / source.relative_to(RACINE)).read_bytes() == source.read_bytes(), nom
        assert source.read_bytes().count('Relis ta justification seul ou discute-la avec un camarade.'.encode()) == 1, nom
print(f'{len(CAS)}/{len(CAS)} transferts rejoués à l’identique, consigne autonome incluse.')
