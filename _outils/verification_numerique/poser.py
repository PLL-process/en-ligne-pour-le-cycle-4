"""Vérification locale, réservée aux questions numériques à attendu explicite."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
B=re.compile(r'<!-- verification-numerique : debut -->.*?<!-- verification-numerique : fin -->\n?',re.S)

def poser(texte):
    t=B.sub('',texte)
    if ' data-nombre-attendu=' not in t:return t
    borne='</head>' if '</head>' in t else '<body>'
    if t.count(borne)!=1: raise ValueError('Vérification numérique : en-tête unique requis')
    css=(D/'retour_numerique.css').read_text(encoding='utf-8')
    js=(D/'retour_numerique.js').read_text(encoding='utf-8')
    return t.replace(borne,f'<!-- verification-numerique : debut -->\n<style>\n{css}</style>\n<script>\n{js}</script>\n<!-- verification-numerique : fin -->\n'+borne,1)
if __name__=='__main__':
    import sys
    for fichier in sys.argv[1:]:
        p=Path(fichier);p.write_text(poser(p.read_text(encoding='utf-8')),encoding='utf-8')
