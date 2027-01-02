#!/usr/bin/env python3
"""Pose explicite du cadre chromatique n°381 sans substitution globale de couleurs.
La palette officielle est la seule source des valeurs ; la feuille ne contient
aucun coloris littéral. Les pages non demandées ne changent pas.
"""
from pathlib import Path
import argparse, json, re
ICI=Path(__file__).resolve().parent
DEBUT='<!-- harmonie-381 : début — source _outils/jetons/poser_harmonie.py -->'
FIN='<!-- harmonie-381 : fin -->'
BLOC=re.compile(re.escape(DEBUT)+r'.*?'+re.escape(FIN),re.S)
def generer(chemin=ICI):
    palette=json.loads((chemin/'palette.json').read_text())
    theme=palette['identite_thematique_2027']['couleurs']
    css=(chemin/'harmonie.css').read_text()
    assert not re.search(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?\b',css), 'Couleur littérale interdite'
    # Les valeurs historiques sont conservées et servent de repli aux composants communs.
    tokens='@media screen {\n:root {\n'+''.join(f'  {k}:{v["valeur"]};\n' for k,v in palette['jetons'].items())+'}\n'
    for k,vals in theme.items():
        tokens+=f'html[data-fraicheur-theme="{k}"] {{\n'+''.join(f'  {n}:{v};\n' for n,v in vals.items())+'}\n'
    tokens+='}\n'
    return DEBUT+'\n<style id="harmonie-381">\n'+tokens+css+'</style>\n'+FIN
def poser(html,bloc):
    if len(BLOC.findall(html))>1:raise ValueError('Deux blocs harmonie-381')
    if BLOC.search(html):return BLOC.sub(lambda _:bloc,html)
    if not re.search(r'<html\b[^>]*data-fraicheur-theme="t[123]"',html):raise ValueError('Thème non identifié')
    # Les anciennes déclarations F27 sont retirées uniquement des deux blocs
    # historiques et uniquement lorsqu'elles sont un sous-ensemble exact du
    # référentiel. Ne jamais effacer d'autres règles CSS de la page.
    ref=json.loads((ICI/'palette.json').read_text())['identite_thematique_2027']['couleurs']
    def harmoniser(m):
        def retire(n):
            vals=dict(re.findall(r'(--f27-[\w-]+):\s*(#[0-9A-Fa-f]{6})',n[2]))
            reste=re.sub(r'(--f27-[\w-]+):\s*#[0-9A-Fa-f]{6}\s*;?', '', n[2]).strip()
            if vals and not reste and all(ref[n[1]].get(k)==v for k,v in vals.items()):
                return ''
            return n[0]
        return re.sub(r'html\[data-fraicheur-theme="(t[123])"\]\s*\{([^}]+)\}',retire,m[0])
    html=re.sub(r'<style id="fraicheur-2027-(?:c1|harmonie)">.*?</style>',harmoniser,html,flags=re.S)
    pos=html.lower().rfind('</body>')
    if pos<0:raise ValueError('Fermeture de body absente')
    return html[:pos]+bloc+'\n'+html[pos:]
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--verifier',action='store_true');a.add_argument('pages',nargs='+',type=Path);args=a.parse_args()
    bloc=generer();n=0
    for p in args.pages:
        original=p.read_bytes().decode('utf-8');new=poser(original,bloc)
        if args.verifier:
            if original!=new:print('Périmé',p);n+=1
        else:p.write_bytes(new.encode('utf-8'))
    return int(bool(n))
if __name__=='__main__':raise SystemExit(main())
