#!/usr/bin/env python3
"""Pose dans la page de Shenzhen (5e_C2.1, séance 5) l'essai « à quelle hauteur placer l'écran ? ».

Un curseur règle la hauteur d'un écran ; trois personnes (un adulte, un enfant, une personne en fauteuil)
disent si l'écran est à leur hauteur. Valeurs INVENTÉES pour l'essai, aucune norme.
Le bloc se trouve entre <!-- widget-ergonomie:debut --> et <!-- widget-ergonomie:fin --> : on le corrige ici
et on relance ce script, jamais dans la page (règle d'or n°283).
Usage : python3 construire.py [--verifier]
"""
import os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.normpath(os.path.join(ICI, "..", "..", "sequence_5e_C2_shenzhen_station_velos.html"))
DEBUT, FIN = "<!-- widget-ergonomie:debut -->", "<!-- widget-ergonomie:fin -->"

# profils : (clé, nom, x de la figure, hauteur des yeux en m, zone confortable (bas, haut) en m)
PROFILS = [("adulte", "adulte", 170, 1.60, (1.20, 1.50)),
           ("enfant", "enfant", 250, 1.15, (0.80, 1.10)),
           ("fauteuil", "fauteuil", 330, 1.20, (0.90, 1.20))]
SOL, ECH = 290, 130          # y du sol, pixels par mètre


def y(h):
    return round(SOL - h * ECH, 1)


def svg():
    s = []
    s.append('<line class="erg-trait" x1="20" y1="%d" x2="385" y2="%d"/>' % (SOL, SOL))
    # règle graduée
    s.append('<line class="erg-trait" x1="44" y1="%s" x2="44" y2="%d"/>' % (y(1.8), SOL))
    for h in (0.5, 1.0, 1.5):
        s.append('<line class="erg-trait" x1="38" y1="%s" x2="50" y2="%s"/>' % (y(h), y(h)))
        s.append('<text class="erg-sm erg-f" x="34" y="%s">%s m</text>' % (round(y(h) + 4, 1), str(h).replace(".", ",")))
    # figures et zones
    for cle, nom, x, yeux, (bas, haut) in PROFILS:
        s.append('<rect id="erg-zone-%s" class="erg-zone" x="%d" y="%s" width="12" height="%s" rx="3"/>' % (cle, x + 26, y(haut), round((haut - bas) * ECH, 1)))
        if cle == "fauteuil":
            s.append('<circle class="erg-fig" cx="%d" cy="%s" r="11"/>' % (x, y(yeux)))
            s.append('<path class="erg-fig" d="M%d %s L%d %s L%d %s L%d %d"/>' % (x, round(y(yeux) + 11, 1), x, y(0.44), x + 22, y(0.44), x + 22, SOL - 6))
            s.append('<circle class="erg-fig" cx="%d" cy="%d" r="30"/>' % (x + 4, SOL - 30))
        else:
            s.append('<circle class="erg-fig" cx="%d" cy="%s" r="11"/>' % (x, y(yeux)))
            s.append('<path class="erg-fig" d="M%d %s L%d %d M%d %s L%d %d M%d %s L%d %d"/>' % (
                x, round(y(yeux) + 11, 1), x, SOL - int(0.85 * ECH if cle == "adulte" else 0.6 * ECH),
                x, SOL - int(0.85 * ECH if cle == "adulte" else 0.6 * ECH), x - 9, SOL,
                x, SOL - int(0.85 * ECH if cle == "adulte" else 0.6 * ECH), x + 9, SOL))
        s.append('<text class="erg-c erg-gras" x="%d" y="%d">%s</text>' % (x + 12, SOL + 20, nom))
        s.append('<text class="erg-sm erg-c" id="erg-v-%s" x="%d" y="%d">…</text>' % (cle, x + 12, SOL + 38))
    # l'écran et sa ligne de niveau
    s.append('<line id="erg-niveau" class="erg-niveau" x1="86" y1="0" x2="385" y2="0"/>')
    s.append('<rect id="erg-ecran" class="erg-ecran" x="58" y="0" width="28" height="36" rx="4"/>')
    s.append('<text class="erg-sm erg-c" x="72" y="%d">écran</text>' % (SOL + 20))
    return "\n      ".join(s)


def bloc():
    profils_js = ",".join('{c:"%s",n:"%s",b:%s,h:%s}' % (c, n, bas, haut) for c, n, _x, _y, (bas, haut) in PROFILS)
    boutons = "".join('<button type="button" class="erg-bt" data-pour="%s">Pour l\'%s</button>' % (c, c) if c != "fauteuil" else
                      '<button type="button" class="erg-bt" data-pour="%s">Pour le %s</button>' % (c, c) for c, *_ in PROFILS)
    return f'''{DEBUT}
<div class="erg" id="ergonomie-ecran">
  <style>
    .erg{{background:#071633;border-radius:10px;padding:10px 8px 12px;max-width:540px;margin:6px auto;color:#e4eaf5}}
    .erg p{{margin:4px 6px;line-height:1.5}}
    .erg .erg-consigne{{font-weight:700;color:#ffd66b}}
    .erg svg{{width:100%;height:auto;display:block}}
    .erg text{{fill:#e4eaf5;font-size:16px}}
    .erg .erg-sm{{fill:#9bbefc;font-size:13.5px}}
    .erg .erg-gras{{font-weight:700}} .erg .erg-c{{text-anchor:middle}} .erg .erg-f{{text-anchor:end}}
    .erg .erg-trait{{stroke:#7d9bd6;stroke-width:2;fill:none;stroke-linecap:round}}
    .erg .erg-fig{{stroke:#e4eaf5;stroke-width:3;fill:none;stroke-linecap:round;stroke-linejoin:round}}
    .erg .erg-zone{{fill:rgba(129,251,161,.22);stroke:#81fba1;stroke-width:2;stroke-dasharray:5 3}}
    .erg .erg-ecran{{fill:#0d2347;stroke:#ffd66b;stroke-width:3}}
    .erg .erg-niveau{{stroke:#ffd66b;stroke-width:2;stroke-dasharray:3 6}}
    .erg .erg-reglage{{display:flex;flex-wrap:wrap;align-items:center;gap:2px 10px;margin:8px 6px 2px}}
    .erg .erg-reglage label{{flex:1 0 100%}}
    .erg input[type=range]{{flex:1;min-height:44px;accent-color:#ffd66b}}
    .erg output{{min-width:4.2em;text-align:right;font-weight:700;color:#ffd66b}}
    .erg .erg-boutons{{display:flex;flex-wrap:wrap;gap:8px;margin:6px 6px 0}}
    .erg .erg-bt{{min-height:44px;padding:8px 14px;border-radius:10px;border:2px solid #3f6bb5;background:#0d2347;color:#e4eaf5;font:inherit;cursor:pointer}}
    .erg .erg-bt:hover,.erg .erg-bt:focus-visible{{border-color:#61dafb;outline:none}}
    .erg .erg-bt:focus-visible,.erg input[type=range]:focus-visible{{outline:3px solid #61dafb;outline-offset:2px}}
    .erg .erg-bilan{{font-weight:700}}
    .erg .erg-note{{font-size:.9em;color:#9bbefc}}
  </style>
  <p class="erg-consigne">Déplace l'écran. Trouve une hauteur où les trois personnes lisent bien.</p>
  <p>Teste plusieurs hauteurs. Si tu penses qu’aucune ne convient à tous les profils, vérifie aussi cette hypothèse.</p>
  <svg viewBox="0 0 400 330" role="img" aria-label="Une règle graduée de 0 à 1,8 mètre, un écran réglable à gauche et trois personnes : un adulte, un enfant et une personne en fauteuil. À côté de chaque personne, une zone verte pointillée montre sa hauteur de lecture confortable. Une ligne jaune pointillée part de l'écran vers les personnes.">
      {svg()}
  </svg>
  <div class="erg-reglage">
    <label for="erg-curseur">Hauteur de l'écran</label>
    <input type="range" id="erg-curseur" min="50" max="180" step="5" value="150" aria-describedby="erg-bilan">
    <output id="erg-sortie" for="erg-curseur">1,50 m</output>
  </div>
  <div class="erg-boutons" role="group" aria-label="Aller directement à la hauteur d'une personne">{boutons}</div>
  <p class="erg-bilan" id="erg-bilan" role="status"></p>
  <button type="button" class="erg-bt" id="erg-verifier" aria-controls="erg-conclusion" aria-expanded="false">Vérifier mon hypothèse</button>
  <p class="erg-bilan" id="erg-conclusion" role="status" hidden></p>
  <p class="erg-note">Valeurs <b>inventées</b> pour cet essai&nbsp;: ce ne sont pas des normes.</p>
  <script>
  (function(){{
    var P=[{profils_js}], cur=document.getElementById("erg-curseur"), sor=document.getElementById("erg-sortie"),
        ec=document.getElementById("erg-ecran"), ni=document.getElementById("erg-niveau"), bil=document.getElementById("erg-bilan"),
        SOL={SOL}, ECH={ECH};
    function m(h){{return h.toFixed(2).replace(".",",")+" m";}}
    function convient(h,p){{return h>=p.b-0.001 && h<=p.h+0.001;}}
    function bilanCommun(){{
      var min=Math.max.apply(null,P.map(function(p){{return p.b;}}));
      var max=Math.min.apply(null,P.map(function(p){{return p.h;}}));
      var debut=Number(cur.min), fin=Number(cur.max), pas=Number(cur.step), maximum=0, commun=[];
      for(var cm=debut;cm<=fin;cm+=pas){{
        var n=P.filter(function(p){{return convient(cm/100,p);}}).length;
        maximum=Math.max(maximum,n);
        if(n===P.length) commun.push(cm/100);
      }}
      if(commun.length) return "Dans cet essai, une hauteur commune existe : de "+m(commun[0])+" à "+m(commun[commun.length-1])+", aux pas du curseur.";
      if(min>max) return "Aucune hauteur fixe commune dans cet essai. La plus haute des limites basses est "+m(min)+" ; la plus basse des limites hautes est "+m(max)+". Les zones ne se recouvrent pas. Le meilleur compromis convient à "+maximum+" personnes sur "+P.length+". Il faudrait envisager un écran réglable.";
      return "Les plages se recouvrent, mais aucun pas de ce curseur ne tombe dans la zone commune. Un réglage plus fin serait nécessaire.";
    }}
    function maj(){{
      var h=cur.value/100, y=SOL-h*ECH, bien=0, mots=[];
      sor.textContent=m(h); ec.setAttribute("y",(y-18).toFixed(1)); ni.setAttribute("y1",y.toFixed(1)); ni.setAttribute("y2",y.toFixed(1));
      P.forEach(function(p){{
        var v=convient(h,p)?"✔ bien":(h<p.b?"✘ trop bas":"✘ trop haut");
        if(v.charAt(0)==="✔") bien++;
        document.getElementById("erg-v-"+p.c).textContent=v;
        document.getElementById("erg-zone-"+p.c).style.strokeDasharray=v.charAt(0)==="✔"?"none":"5 3";
        mots.push(p.n+" "+(v.charAt(0)==="✔"?"lit bien":v.slice(2)));
      }});
      bil.textContent="À "+m(h)+" : personnes lisant bien : "+bien+" sur "+P.length+" — "+mots.join(", ")+".";
    }}
    cur.addEventListener("input",maj);
    Array.prototype.forEach.call(document.querySelectorAll("#ergonomie-ecran .erg-bt[data-pour]"),function(b){{
      b.addEventListener("click",function(){{
        var p=P.filter(function(q){{return q.c===b.getAttribute("data-pour");}})[0];
        cur.value=Math.round((p.b+p.h)/2*100/5)*5; maj();
      }});
    }});
    var hypothese=document.getElementById("erg-verifier"), conclusion=document.getElementById("erg-conclusion");
    hypothese.addEventListener("click",function(){{
      var ouvrir=conclusion.hidden;
      conclusion.hidden=!ouvrir;
      hypothese.setAttribute("aria-expanded",String(ouvrir));
      if(ouvrir) conclusion.textContent=bilanCommun();
      hypothese.textContent=ouvrir?"Masquer la vérification":"Vérifier mon hypothèse";
    }});
    maj();
  }})();
  </script>
</div>
{FIN}'''


def main():
    t = open(PAGE, encoding="utf-8").read()
    i, j = t.find(DEBUT), t.find(FIN)
    if i < 0 or j < 0:
        sys.exit("repères du widget absents de la page : à poser à la main une fois")
    ancien_bloc = t[i:j + len(FIN)]
    nouveau_bloc = bloc()
    voix = re.search(r'(<p class="erg-consigne">)(<button\b[^>]*class="voix-consigne"[^>]*>.*?</button>)', ancien_bloc, re.S)
    if voix:
        nouveau_bloc = nouveau_bloc.replace(voix.group(1), voix.group(1) + voix.group(2), 1)
    neuf = t[:i] + nouveau_bloc + t[j + len(FIN):]
    if "--verifier" in sys.argv:
        print("✔ bloc à jour" if neuf == t else "✘ bloc périmé : relancer construire.py")
        sys.exit(0 if neuf == t else 1)
    open(PAGE, "w", encoding="utf-8").write(neuf)
    print("✔ bloc posé")


if __name__ == "__main__":
    main()
