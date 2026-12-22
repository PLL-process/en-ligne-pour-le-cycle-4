#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""controle_symboles_algorigramme.py — règle d'or n°393 (22/12/2026) : un algorigramme suit la norme ISO 5807, de la 5e à la 3e.

Décision de Pascal (22/12/2026) : « on harmonise tout sur la norme ».
  · ovale (rectangle aux bouts ronds) : début ou fin ;
  · parallélogramme : ce qui ENTRE dans le programme (lire un capteur, recevoir une saisie) ou ce qui en SORT (allumer,
    éteindre, ouvrir, sonner, afficher, envoyer) ;
  · rectangle : ce que la carte fait EN ELLE-MÊME (calculer, compter, donner une valeur à une variable, attendre), et, dans une
    procédure qui n'est pas un programme, le geste d'une personne (remplacer un fusible, déposer un livre) ;
  · losange : une question à deux sorties.

Le contrôle dessine chaque SVG du site (fichier, ou incrusté dans une page) dans Chromium et cherche, dans un dessin qui porte un
losange ou le mot « algorigramme », la plus petite forme fermée autour de chaque texte :
  D1  une entrée ou une sortie (« Allumer… », « Lire… », « Afficher… ») dans un rectangle ;
  D2  un traitement interne (« Attendre… », « Calculer… », « Compter… ») dans un parallélogramme ;
et, dans le texte des pages et des figures :
  T1  une phrase qui enseigne « rectangle = action » (l'ancienne convention).
Les cas lus et jugés justes sont dans JUGES, chacun avec sa raison.

NON VU : les algorigrammes dessinés par un script (TP de domotique, atelier Toulouse, moteur « schéma à compléter ») : les bancs
de ces pages les jouent. Les archives, exports et captures ne sont pas lus.

Usage : python3 _outils/controle_symboles_algorigramme.py [fichier…] [--texte]   (--texte : sans navigateur, T1 seulement)
Sortie : 0 rien · 1 au moins un écart · 2 rien lu, ou Chromium absent (n°299).
"""
import html
import os
import re
import subprocess
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HORS = ("_archive", "captures", "_exports/", "docs/", "recherche/", "catalogue_res", "JOURNAL", "parcours/banque", "node_modules")
ES = (r"(?:allumer|[ée]teindre|ouvrir|fermer|sonner|faire sonner|d[ée]clencher|activer|d[ée]sactiver|d[ée]marrer|arr[êe]ter|mettre en marche"
      r"|commander|afficher|envoyer|transmettre|lire|mesurer|acqu[ée]rir|demander|pompe (?:on|off|en marche|[àa] l.arr[êe]t)|sir[èe]ne|"
      r"monter|descendre|d[ée]verrouiller|verrouiller|souffler|ventiler|arroser|avancer|reculer|tourner|veille|clignoter)\b")
INT = r"(?:attendre|calculer|compter|incr[ée]menter|convertir|ajouter|remettre .{0,20}[àa] z[ée]ro|\w+ (?:=|←) )"
#: (fin du chemin, début du texte) → raison. Un geste humain, une procédure sans programme.
JUGES = {
    ("3e_C6.1/Images/algorigramme_alerte_graduee.svg", "sirène active"):
        "des variables (sirene_active, gyrophare_actif) ; la commande est plus bas, dans le parallélogramme",
    **{("5e_C6.1/sequence_5e_C6.1-C6.3_programmer_lampadaire.html", x):
       "cadres « toutes formes effacées » du dessin à compléter : la forme est la question"
       for x in ("Mesurer la luminosité", "Éteindre la lampe", "Veille à 30")},
}
T1 = re.compile(r"rectangles?\b[^.;<]{0,40}?\b(?:actions?|commandes?|commande)\b|\bactions?\b[^.;<]{0,30}\brectangles?\b", re.I)

JS = r"""
(svgs)=>{const out=[];const ho=document.createElement('div');document.body.append(ho);
for(const [cle,src] of svgs){ho.innerHTML=src;const s=ho.querySelector('svg');if(!s){continue}
 if(!s.getAttribute('width')){s.setAttribute('width','1000')}
 const R=e=>e.getBoundingClientRect();
 const forme=e=>{const n=e.tagName.toLowerCase();
  if(n==='rect'){const r=R(e),rx=+e.getAttribute('rx')||0,k=r.height/(+e.getAttribute('height')||1);return rx*k>=r.height*0.42?'ovale':'rect'}
  if(n==='ellipse'||n==='circle')return 'ovale';
  let p=null;
  if(n==='polygon')p=(e.getAttribute('points')||'').trim().split(/[\s,]+/).map(Number);
  if(n==='path'){const d=e.getAttribute('d')||'';if(!/z\s*$/i.test(d)||/[csqa]/i.test(d))return null;
    try{const L=e.getTotalLength();let q=[];const m=d.match(/[a-z][^a-z]*/ig)||[];let x=0,y=0;for(const c of m){const o=c[0],v=(c.slice(1).match(/-?\d*\.?\d+/g)||[]).map(Number);
      const rel=o===o.toLowerCase();const O=o.toUpperCase();if(O==='Z')continue;
      if(O==='H'){for(const a of v){x=rel?x+a:a;q.push(x,y)}}else if(O==='V'){for(const a of v){y=rel?y+a:a;q.push(x,y)}}
      else for(let i=0;i+1<v.length;i+=2){x=rel?x+v[i]:v[i];y=rel?y+v[i+1]:v[i+1];q.push(x,y)}}p=q}catch(_){return null}}
  if(!p)return null;const P=[];for(let i=0;i+1<p.length;i+=2)P.push([p[i],p[i+1]]);
  if(P.length>4&&Math.hypot(P[0][0]-P[P.length-1][0],P[0][1]-P[P.length-1][1])<1)P.pop();
  if(P.length!==4)return null;const ys=P.map(a=>a[1]).sort((a,b)=>a-b);
  const h=ys[3]-ys[0]||1;if(Math.abs(ys[0]-ys[1])<h*0.06&&Math.abs(ys[2]-ys[3])<h*0.06){const hb=P.filter(a=>a[1]<ys[0]+h/2),bb=P.filter(a=>a[1]>ys[0]+h/2);
    const dx=Math.min(...hb.map(a=>a[0]))-Math.min(...bb.map(a=>a[0]));return Math.abs(dx)<2?'rect':'para'}
  return 'losange'};
 const F=[...s.querySelectorAll('rect,ellipse,circle,polygon,path')].map(e=>({f:forme(e),r:R(e)})).filter(o=>o.f&&o.r.width>40&&o.r.height>14);
 const alg=/algorigramme/i.test(src)||F.some(o=>o.f==='losange');
 if(!alg){continue}
 const W=R(s);
 for(const t of s.querySelectorAll('text')){const r=R(t);if(!r.width)continue;const x=r.x+r.width/2,y=r.y+r.height/2;
  const c=F.filter(o=>x>o.r.x&&x<o.r.right&&y>o.r.y&&y<o.r.bottom).sort((a,b)=>a.r.width*a.r.height-b.r.width*b.r.height)[0];
  out.push([cle,t.textContent.replace(/\s+/g,' ').trim(),c?(c.r.width*c.r.height>W.width*W.height*0.5?'fond':c.f):'aucune'])}
}ho.remove();return out}
"""


def fichiers(args):
    if args:
        vus = []
        for a in args:                                   # un fichier, ou un dossier entier
            a = os.path.abspath(a)
            vus += ([a] if os.path.isfile(a) else [os.path.join(d, n) for d, _s, ns in os.walk(a) for n in sorted(ns)
                                                   if n.endswith((".html", ".svg", ".json", ".py", ".js"))])
        return [f for f in (os.path.relpath(a, RACINE) for a in vus) if not any(h in f for h in HORS)]
    r = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "-co", "--exclude-standard", "*.html", "*.svg", "*.json", "*.py", "*.js"],
                       cwd=RACINE, capture_output=True, text=True)
    return [f for f in r.stdout.splitlines() if not any(h in f for h in HORS) and os.path.basename(f) != os.path.basename(__file__)
            and os.path.isfile(os.path.join(RACINE, f))]


def juge(f, texte):
    return next((r for (fin, deb), r in JUGES.items() if f.endswith(fin) and texte.lower().startswith(deb.lower())), None)


def main(argv):
    seul = "--texte" in argv
    fs = fichiers([a for a in argv if not a.startswith("--")])
    ecarts, svgs, lus = [], [], 0
    for f in fs:
        t = open(os.path.join(RACINE, f), encoding="utf-8", errors="replace").read()
        lus += 1
        nu = re.sub(r"\s+", " ", html.unescape(re.sub(r"</?(?:b|i|em|strong|span|abbr|code)\b[^>]*>", "", t))).replace("\u00a0", " ")
        if re.search(r"algorigramme|losange", nu, re.I):
            for m in T1.finditer(nu):
                bout = nu[max(0, m.start() - 60):m.end() + 60]
                if not juge(f, m.group(0)) and not re.search(r"Rectangle [àa] partir du centre|geste|personne|d[ée]panneur", bout):
                    ecarts.append(("T1", f, bout))
        if f.endswith(".svg"):
            svgs.append(((f, 0), re.sub(r"<\?xml.*?\?>|<!DOCTYPE.*?>", "", t, flags=re.S)))
        elif f.endswith(".html"):
            corps = re.sub(r"<script\b.*?</script>", "", t, flags=re.S)
            svgs += [((f, i), s) for i, s in enumerate(re.findall(r"<svg\b.*?</svg>", corps, re.S)) if "<text" in s]
    if not lus:
        print("Rien n'a été lu.")
        return 2
    if not seul:
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                b = p.chromium.launch()
                page = b.new_page(viewport={"width": 1400, "height": 1000})
                page.set_content("<body></body>")
                res = []
                for k in range(0, len(svgs), 40):
                    res += page.evaluate(JS, [[list(c), s] for c, s in svgs[k:k + 40]])
                b.close()
        except Exception as e:  # noqa: BLE001 — le contrôle dit qu'il n'a pas tourné (n°299)
            print("EN PANNE : Chromium n'a pas dessiné les figures —", str(e).split("\n")[0])
            return 2
        vus = set()
        for (f, _i), texte, forme in res:
            d = ("D1" if forme == "rect" and re.match(r"[\W\d]*" + ES, texte, re.I) else
                 "D2" if forme == "para" and re.match(r"[\W\d]*" + INT, texte, re.I) else None)
            if texte == "TRANSMETTRE":                    # le nom d'une fonction de la chaîne d'énergie, pas un ordre
                continue
            if d and not juge(f, texte) and (f, texte, d) not in vus:
                vus.add((f, texte, d))
                ecarts.append((d, f, texte))
    for d, f, x in ecarts:
        print(f"✘ {d}  {f}\n      « {x} »")
    n = {k: sum(1 for e in ecarts if e[0] == k) for k in ("D1", "D2", "T1")}
    print(f"{lus} fichier(s) lus · {len(svgs)} dessin(s) · D1 entrée/sortie dans un rectangle {n['D1']} · D2 traitement dans un "
          f"parallélogramme {n['D2']} · T1 « rectangle = action » {n['T1']} · {len(JUGES)} cas jugé(s) juste(s)")
    print("✅ chaque algorigramme suit la norme (n°393)" if not ecarts else "✘ à harmoniser (règle d'or n°393)")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
