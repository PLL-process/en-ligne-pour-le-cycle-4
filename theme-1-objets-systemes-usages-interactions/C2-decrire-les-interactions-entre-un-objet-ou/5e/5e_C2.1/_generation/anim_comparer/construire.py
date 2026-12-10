#!/usr/bin/env python3
"""Pose dans la page de Shenzhen (5e_C2.1, séance 5) le comparateur « un choix n'est jamais gratuit ».

Deux listes de choix : l'élève prend deux solutions parmi les quatre de `solutions_station_shenzhen_simulees.csv`
(valeurs SIMULÉES, lues dans le fichier) ; les barres montrent les six critères et le bilan dit ce que la
deuxième solution gagne et perd face à la première. Le coût se lit à l'envers : plus bas = mieux.
Le bloc est entre <!-- widget-comparer:debut --> et <!-- widget-comparer:fin --> : on corrige ici, jamais dans la page (n°283).
Usage : python3 construire.py [--verifier]
"""
import csv, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, "..", ".."))
PAGE = os.path.join(RACINE, "sequence_5e_C2_shenzhen_station_velos.html")
CSV = os.path.join(RACINE, "solutions_station_shenzhen_simulees.csv")
DEBUT, FIN = "<!-- widget-comparer:debut -->", "<!-- widget-comparer:fin -->"
NOMS = {"A": "écran standard", "B": "écran incliné, zone libre", "C": "borne compacte solaire", "D": "station modulaire accessible"}
CRITERES = [("accessibilite_sur_5", "accessibilité", False), ("securite_sur_5", "sécurité", False),
            ("lisibilite_sur_5", "lisibilité", False), ("durabilite_sur_5", "durabilité", False),
            ("reparabilite_sur_5", "réparabilité", False), ("cout_estime_indice", "coût estimé (plus bas = mieux)", True)]
LARGEUR, PAS_LIGNE = 54, 62      # unités par point, hauteur d'une ligne


def lire():
    lignes = list(csv.DictReader(open(CSV, encoding="utf-8"), delimiter=";"))
    sol = {}
    for l in lignes:
        lettre = l["solution"].split("_")[0]
        assert lettre in NOMS, "solution inconnue : " + l["solution"]
        sol[lettre] = [int(l[c]) for c, _n, _i in CRITERES]
    assert sorted(sol) == sorted(NOMS), "les quatre solutions du fichier ne sont plus A à D"
    return sol


def svg():
    s = []
    for i, (_c, nom, _inv) in enumerate(CRITERES):
        y = 8 + i * PAS_LIGNE
        s.append('<text class="cmp-sm" x="8" y="%d">%s</text>' % (y + 12, nom))
        for k, (couleur, hy) in enumerate((("cmp-b1", y + 20), ("cmp-b2", y + 38))):
            s.append('<text class="cmp-sm cmp-l" id="cmp-l%d-%d" x="8" y="%d">·</text>' % (k + 1, i, hy + 11))
            s.append('<rect class="%s" id="cmp-r%d-%d" x="28" y="%d" width="0" height="14" rx="3"/>' % (couleur, k + 1, i, hy))
            s.append('<text class="cmp-v" id="cmp-n%d-%d" x="34" y="%d">0</text>' % (k + 1, i, hy + 12))
    return "\n      ".join(s)


def bloc():
    sol = lire()
    donnees = "{" + ",".join('%s:[%s]' % (k, ",".join(map(str, v))) for k, v in sorted(sol.items())) + "}"
    noms = "{" + ",".join('%s:"%s"' % (k, v) for k, v in NOMS.items()) + "}"
    crit = "[" + ",".join('{n:"%s",i:%s}' % (n.split(" (")[0], "true" if inv else "false") for _c, n, inv in CRITERES) + "]"
    options = lambda defaut: "".join('<option value="%s"%s>%s · %s</option>' % (k, " selected" if k == defaut else "", k, v) for k, v in NOMS.items())
    haut = 8 + len(CRITERES) * PAS_LIGNE
    return f'''{DEBUT}
<div class="cmp" id="comparer-solutions">
  <style>
    .cmp{{background:#071633;border-radius:10px;padding:10px 8px 12px;max-width:540px;margin:6px auto;color:#e4eaf5}}
    .cmp p{{margin:4px 6px;line-height:1.5}}
    .cmp .cmp-consigne{{font-weight:700;color:#ffd66b}}
    .cmp svg{{width:100%;height:auto;display:block;margin-top:6px}}
    .cmp text{{fill:#e4eaf5;font-size:16px}}
    .cmp .cmp-sm{{fill:#9bbefc;font-size:13.5px}}
    .cmp .cmp-l{{fill:#e4eaf5;font-weight:700}}
    .cmp .cmp-v{{font-weight:700;font-size:14px}}
    .cmp .cmp-b1{{fill:#3f6bb5}} .cmp .cmp-b2{{fill:#61dafb}}
    .cmp .cmp-choix{{display:grid;gap:8px;margin:6px 6px 0}}
    .cmp label{{display:block;font-size:.95em;color:#9bbefc}}
    .cmp select{{width:100%;min-height:44px;font:inherit;color:#e4eaf5;background:#0d2347;border:2px solid #3f6bb5;border-radius:10px;padding:6px 10px}}
    .cmp select:focus-visible{{outline:3px solid #61dafb;outline-offset:2px}}
    .cmp .cmp-bilan{{font-weight:700}}
    .cmp .cmp-note{{font-size:.9em;color:#9bbefc}}
    .cmp code{{overflow-wrap:anywhere;font-size:.85em}}
  </style>
  <p class="cmp-consigne">Choisis deux solutions. Cherche ce que la seconde gagne, et ce qu'elle perd.</p>
  <div class="cmp-choix">
    <div><label for="cmp-s1">Solution 1 (en bleu)</label><select id="cmp-s1">{options("A")}</select></div>
    <div><label for="cmp-s2">Solution 2 (en cyan)</label><select id="cmp-s2">{options("C")}</select></div>
  </div>
  <svg viewBox="0 0 400 {haut}" role="img" aria-label="Pour chacun des six critères, deux barres : la première pour la solution 1, la seconde pour la solution 2. Chaque barre porte la lettre de sa solution et sa valeur sur 5. Le détail est écrit sous le dessin.">
      {svg()}
  </svg>
  <p class="cmp-bilan" id="cmp-bilan" role="status"></p>
  <p class="cmp-note">Valeurs <b>simulées</b> (fichier <code>solutions_station_shenzhen_simulees.csv</code>)&nbsp;: elles ne viennent d'aucune mesure.</p>
  <script>
  (function(){{
    var D={donnees}, N={noms}, C={crit}, L={LARGEUR};
    var s1=document.getElementById("cmp-s1"), s2=document.getElementById("cmp-s2"), bil=document.getElementById("cmp-bilan");
    function liste(t){{return t.length?t.join(", "):"rien";}}
    function maj(){{
      var a=s1.value, b=s2.value, gagne=[], perd=[];
      C.forEach(function(c,i){{
        [[1,a],[2,b]].forEach(function(p){{
          var v=D[p[1]][i];
          document.getElementById("cmp-r"+p[0]+"-"+i).setAttribute("width",v*L);
          document.getElementById("cmp-l"+p[0]+"-"+i).textContent=p[1];
          var n=document.getElementById("cmp-n"+p[0]+"-"+i); n.textContent=v+(c.i?"":" / 5"); n.setAttribute("x",34+v*L);
        }});
        var x=D[a][i], y=D[b][i], mieux=c.i?y<x:y>x, pire=c.i?y>x:y<x;
        if(mieux) gagne.push(c.n); else if(pire) perd.push(c.n);
      }});
      if(a===b) bil.textContent="Même solution des deux côtés : choisis-en deux différentes.";
      else if(!perd.length && gagne.length) bil.textContent=b+" fait mieux que "+a+" sur tout ce qui diffère : "+liste(gagne)+". Rien n'est perdu ici.";
      else if(!gagne.length && perd.length) bil.textContent=b+" fait moins bien que "+a+" sur tout ce qui diffère : "+liste(perd)+".";
      else if(!gagne.length && !perd.length) bil.textContent=a+" et "+b+" ont les mêmes valeurs.";
      else bil.textContent=b+" gagne sur : "+liste(gagne)+". Elle perd sur : "+liste(perd)+". Un choix n'est pas gratuit : il déplace le problème.";
    }}
    s1.addEventListener("change",maj); s2.addEventListener("change",maj); maj();
  }})();
  </script>
</div>
{FIN}'''


def main():
    t = open(PAGE, encoding="utf-8").read()
    i, j = t.find(DEBUT), t.find(FIN)
    if i < 0 or j < 0:
        sys.exit("repères du widget absents de la page : à poser à la main une fois")
    neuf = t[:i] + bloc() + t[j + len(FIN):]
    if "--verifier" in sys.argv:
        print("✔ bloc à jour" if neuf == t else "✘ bloc périmé : relancer construire.py")
        sys.exit(0 if neuf == t else 1)
    open(PAGE, "w", encoding="utf-8").write(neuf)
    print("✔ bloc posé")


if __name__ == "__main__":
    main()
