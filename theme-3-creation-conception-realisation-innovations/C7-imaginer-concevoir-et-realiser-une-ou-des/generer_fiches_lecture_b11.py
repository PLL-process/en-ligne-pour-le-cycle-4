#!/usr/bin/env python3
"""Fiches de lecture B11 : alternative imprimable aux images QCM générées.
Les JSON des documents originaux font foi ; aucun nombre n'est recopié.
Exécution à la racine C7 : python3 generer_fiches_lecture_b11.py [--verifier]
Les images originales et leur propre générateur ne sont pas modifiés.
"""
import json, sys, re, unicodedata, html, pathlib
ROOT=pathlib.Path(__file__).parent
CHOIX={
'3e_C7.1':'doc_protocole_seuil','3e_C7.3':'doc_criteres_boitier','3e_C7.4':'doc_conso_station',
'3e_C7.5':'doc_catalogue_station','3e_C7.7':'doc_dessin_boitier','3e_C7.8':'doc_essais_station',
'4e_C7.3':'doc_criteres_bac','4e_C7.4':'doc_conso_jardin','4e_C7.5':'doc_cas_jardin',
'4e_C7.7':'doc_moyens_support','4e_C7.8':'doc_champs_message',
'5e_C7.1':'doc_planning_equipe','5e_C7.3':'doc_prix_banc','5e_C7.4':'doc_conso_hall','5e_C7.5':'doc_montage_preau',
}
W=440; M=17; IW=W-2*M; FONT='DejaVu Sans, Arial, sans-serif'; NAVY='#153451'; INK='#142638'; TEAL='#0d5963'; BG='#f9fbfd'; LINE='#9bb3c3'; BLUE='#e7f2f6'; PALE='#f1f5f8'; AMBER='#fff5df'
def esc(s): return html.escape(str(s),quote=True)
def nsp(s): return re.sub(r'\s+',' ',s).strip()
def glyphwidth(c):
    if unicodedata.category(c)=='Mn':return 0
    if c in 'ilI.,;:\'!|':return 0.30
    if c in 'mwMW@%':return 0.92
    if c.isspace():return 0.34
    if c.isdigit():return 0.65
    if c.isupper():return 0.78
    return 0.63
def measure(s,sz,bold=False): return sum(glyphwidth(c) for c in unicodedata.normalize('NFD',s))*sz*(1.09 if bold else 1)
def tokens(s):
    # Keep one technical quantity together, including decimal and unit, not an isolated unit on a second line.
    s=nsp(s)
    s=re.sub(r'(?<=\d) (?=(?:°C|MPa|mA|Wh|mm|kg|ans?|min|h|€|%)(?: |$|[.,;]))', '\u00a0', s)
    return [v.replace('\u00a0',' ') for v in s.split(' ')]
def wrap(s,width,sz,bold=False):
    # conservative width estimator ; actual raster and bounding box tested separately.
    s=nsp(s)
    if not s:return ['']
    lines=[]; cur=''
    for w in tokens(s):
        if measure(w,sz,bold)>width:
            raise ValueError(f'Unbreakable token {w} width {width}')
        test=f'{cur} {w}'.strip()
        if cur and measure(test,sz,bold)>width:lines.append(cur);cur=w
        else:cur=test
    if cur:lines.append(cur)
    return lines
def svg(d):
    code=[]; y=0
    def rect(x,y,w,h,fill,stroke=None,r=0):
        code.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="1"' if stroke else '')+'/>')
    def line(x1,y1,x2,y2):
        code.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{LINE}" stroke-width="1"/>')
    def text(x,y,s,w,sz=17,bold=False,fill=INK,anchor='start'):
        a=wrap(s,w,sz,bold); lh=sz*1.35
        # The source string remains available for semantic checks, with explicit accessible title + desc.
        code.append(f'<text x="{x:.2f}" y="{y+sz:.2f}" font-size="{sz}" font-weight="{700 if bold else 400}" fill="{fill}" text-anchor="{anchor}" data-valeur="{esc(s)}">'+''.join(f'<tspan x="{x:.2f}" dy="{0 if i==0 else lh:.2f}">{esc(v)}</tspan>' for i,v in enumerate(a))+'</text>')
        return lh*len(a)
    def titleblock():
        nonlocal y
        th=len(wrap(d['titre'],IW-26,21,True))*28.35
        rect(M,14,IW,th+30,NAVY,None,13);text(M+13,26,d['titre'],IW-26,21,True,'#ffffff');y=14+th+42
        if d.get('sous_titre'):y+=text(M+4,y,d['sous_titre'],IW-8,16,False,TEAL)+14
    def table(t):
        nonlocal y
        headers=t['colonnes']; rows=t['lignes']; n=len(headers); original=t['largeurs']
        # A table keeps its semantic dimensions and order. Explicit grid borders prevent ambiguous column reading.
        ws=[IW*x/sum(original) for x in original]
        fs=16
        # Redistribute width if an individual token won't fit a column: minimum width per column.
        mins=[max(measure(w,fs,i==0 or ri==0) for ri,z in enumerate([headers[i]]+[r[i] for r in rows]) for w in tokens(str(z)))+17 for i in range(n)]
        # conservative text measures can overestimate wide tokens; maintain a safe lower cap at 14.5 px if necessary.
        while sum(mins)>IW and fs>14.5:
            fs-=0.5
            mins=[max(measure(w,fs,i==0 or ri==0) for ri,z in enumerate([headers[i]]+[r[i] for r in rows]) for w in tokens(str(z)))+17 for i in range(n)]
        if sum(mins)>IW: raise ValueError((headers,mins))
        remaining=IW-sum(mins); gaps=[max(0,a-b) for a,b in zip(ws,mins)]; total=sum(gaps)
        ws=[a+remaining*(g/total if total else 1/n) for a,g in zip(mins,gaps)]
        xs=[M]
        for w in ws:xs.append(xs[-1]+w)
        matrix=[headers]+rows
        for ri,row in enumerate(matrix):
            assert len(row)==n
            heights=[len(wrap(str(v),ws[j]-16,fs,ri==0 or j==0))*fs*1.35 for j,v in enumerate(row)]
            h=max(heights)+18; bold=ri==0
            fill=TEAL if bold else (BLUE if str(row[0]).lower()=='total' else (BG if ri%2 else PALE))
            rect(M,y,IW,h,fill,LINE)
            for j,v in enumerate(row):
                if j:line(xs[j],y,xs[j],y+h)
                text(xs[j]+8,y+8,str(v),ws[j]-16,fs,bold or j==0,'#ffffff' if bold else INK)
            y+=h
        y+=15
    def fiche(f):
        nonlocal y
        accent=f.get('accent',False); title=f['titre']; sz=17.5; lh=sz*1.35
        tH=len(wrap(title,IW-28,18,True))*24.3
        lines=f.get('lignes',[]); pairs=f.get('paires',[])
        # Inline observation / assembled component headings already exist in source; preserve content as exact strings.
        hs=[len(wrap(str(v),IW-28,sz))*lh+8 for v in lines]
        pH=0; pairwidth=IW/2
        for a,b in pairs:pH+=max(len(wrap(a,pairwidth-20,16,True)),len(wrap(b,pairwidth-20,16)))*21.6+16
        height=15+tH+10+sum(hs)+pH+12
        rect(M,y,IW,height,AMBER if accent else BG,LINE,10)
        text(M+14,y+12,title,IW-28,18,True,TEAL); cy=y+15+tH+7
        for i,v in enumerate(lines):
            if i:line(M+14,cy-4,W-M-14,cy-4)
            text(M+14,cy,str(v),IW-28,sz,False,INK);cy+=hs[i]
        for i,(a,b) in enumerate(pairs):
            h=max(len(wrap(a,pairwidth-20,16,True)),len(wrap(b,pairwidth-20,16)))*21.6+16
            line(M+12,cy-2,W-M-12,cy-2)
            text(M+14,cy+4,a,pairwidth-20,16,True,INK)
            text(M+pairwidth+10,cy+4,b,pairwidth-20,16,False,INK)
            cy+=h
        y+=height+11
    titleblock()
    for b in d['blocs']:
        if 'intertitre' in b:y+=text(M+4,y,b['intertitre'],IW-8,18,True,TEAL)+8
        elif 'tableau' in b:table(b['tableau'])
        elif 'fiches' in b:
            for f in b['fiches']:fiche(f)
        else:raise ValueError(b)
    if d.get('note'):
        note=d['note']; h=len(wrap(note,IW-26,14.5))*19.575+22
        rect(M,y,IW,h,BLUE,LINE,9);text(M+13,y+10,note,IW-26,14.5,False,INK);y+=h+10
    H=int(y+12.99)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img" aria-labelledby="titre description">\n<title id="titre">{esc(d["titre"])}</title>\n<desc id="description">{esc(d["desc"])}</desc>\n<rect width="{W}" height="{H}" rx="15" fill="#ffffff"/>\n'+'\n'.join(code)+'\n</svg>\n'
def main(root=ROOT,verify=False):
    for competence,docid in CHOIX.items():
        path=root/competence[:2]/competence
        d=json.loads((path/('documents_qcm_'+competence+'.json')).read_text())['documents'][docid]
        result=svg(d); output=path/'Images'/f'{docid}_lecture_b11.svg'
        if verify: assert output.read_text()==result,output
        else:output.write_text(result)
if __name__=='__main__':main(verify='--verifier' in sys.argv)
