#!/usr/bin/env python3
"""Pose dans la page de Shenzhen (5e_C2.1, séance 1) deux petits essais, sans note et sans enregistrement :
  · « Après avoir écrit : touche ce que tu avais cité » (hypothèse de départ) : l'élève touche les éléments qu'il avait
    cités ; le bilan compte les personnes et les autres, pour montrer le réflexe « que des personnes » ;
  · « Objet technique ou pas ? » (billet d'entrée) : six objets, deux boutons par objet, un retour qui dit pourquoi.
Les blocs sont entre <!-- widget-seance1-hypothese:debut/fin --> et <!-- widget-seance1-billet:debut/fin --> : on les
corrige ici, jamais dans la page (n°283). Usage : python3 construire.py [--verifier]
"""
import os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.normpath(os.path.join(ICI, "..", "..", "sequence_5e_C2_shenzhen_station_velos.html"))

# (texte, est une personne)
ELEMENTS = [("le cycliste abonné", True), ("l'agent de maintenance", True), ("le vélo", False), ("le smartphone", False),
            ("le serveur de la ville", False), ("l'identifiant de l'abonné", False), ("la pluie", False), ("le trottoir", False)]
# (objet, est un objet technique, pourquoi)
OBJETS = [("une chaise", True, "Elle est fabriquée pour répondre à un besoin : s'asseoir."),
          ("une pierre ramassée", False, "Personne ne l'a fabriquée : ce n'est pas un objet technique."),
          ("un stylo", True, "Il est fabriqué pour répondre à un besoin : écrire."),
          ("un nuage", False, "C'est un phénomène naturel : personne ne l'a fabriqué."),
          ("un parapluie", True, "Il est fabriqué pour répondre à un besoin : se protéger de la pluie."),
          ("un coquillage", False, "Il se trouve sur la plage : il n'a pas été fabriqué pour un besoin.")]

STYLE = """<style>
    .s1w{background:#071633;border-radius:10px;padding:10px 8px 12px;max-width:540px;margin:6px auto;color:#e4eaf5}
    .s1w p{margin:4px 6px;line-height:1.5}
    .s1w .s1w-consigne{font-weight:700;color:#ffd66b}
    .s1w .s1w-liste{display:flex;flex-wrap:wrap;gap:8px;margin:8px 6px}
    .s1w button{min-height:44px;padding:8px 14px;border-radius:10px;border:2px solid #3f6bb5;background:#0d2347;color:#e4eaf5;font:inherit;cursor:pointer}
    .s1w button:focus-visible{outline:3px solid #61dafb;outline-offset:2px}
    .s1w button[aria-pressed=true]{border-color:#ffd66b;background:#1a3566;font-weight:700}
    .s1w .s1w-ligne{display:grid;gap:6px;margin:10px 6px;padding-bottom:8px;border-bottom:1px solid #1d3a6b}
    .s1w .s1w-ligne .s1w-nom{font-weight:700}
    .s1w .s1w-duo{display:flex;flex-wrap:wrap;gap:8px}
    .s1w .s1w-retour{min-height:1.5em;margin:0}
    .s1w .s1w-bilan{font-weight:700}
    .s1w .s1w-note{font-size:.9em;color:#9bbefc}
  </style>"""


def bloc_hypothese():
    chips = "".join('<button type="button" aria-pressed="false" data-p="%d">%s</button>' % (1 if p else 0, t) for t, p in ELEMENTS)
    return f'''<!-- widget-seance1-hypothese:debut -->
<div class="s1w" id="s1w-hypothese">
  {STYLE}
  <p class="s1w-consigne">Touche chaque élément que tu avais cité dans ton hypothèse.</p>
  <div class="s1w-liste" role="group" aria-label="Éléments que la station pourrait avoir autour d'elle">{chips}</div>
  <p class="s1w-bilan" id="s1w-h-bilan" role="status">Aucun élément touché pour l'instant.</p>
  <p class="s1w-note">Rien n'est enregistré&nbsp;: c'est pour voir ce que tu avais pensé.</p>
  <script>
  (function(){{
    var r=document.getElementById("s1w-hypothese"), b=document.getElementById("s1w-h-bilan");
    function maj(){{
      var on=r.querySelectorAll("button[aria-pressed=true]"), p=0, i;
      for(i=0;i<on.length;i++) if(on[i].getAttribute("data-p")==="1") p++;
      var q=on.length-p;
      if(!on.length){{b.textContent="Aucun élément touché pour l'instant.";return;}}
      b.textContent="Tu as touché "+on.length+" élément"+(on.length>1?"s":"")+" : "+p+" personne"+(p>1?"s":"")+" et "+q+" qui n'"+(q>1?"en sont":"est")+" pas"+(q>1?" des personnes":" une personne")+". "+(q===0?"Que des personnes : c'est le réflexe le plus fréquent, et il fait manquer la moitié de la liste.":"Les éléments qui ne sont pas des personnes font la moitié de la liste : c'est bien d'y avoir pensé.");
    }}
    Array.prototype.forEach.call(r.querySelectorAll("button"),function(x){{
      x.addEventListener("click",function(){{x.setAttribute("aria-pressed",x.getAttribute("aria-pressed")==="true"?"false":"true");maj();}});
    }});
  }})();
  </script>
</div>
<!-- widget-seance1-hypothese:fin -->'''


def bloc_billet():
    lignes = "".join(
        '<div class="s1w-ligne" data-ok="%d" data-pq="%s"><span class="s1w-nom">%s</span>'
        '<div class="s1w-duo" role="group" aria-label="%s : objet technique ou pas ?">'
        '<button type="button" data-v="1">Objet technique</button><button type="button" data-v="0">Pas un objet technique</button></div>'
        '<p class="s1w-retour" role="status"></p></div>' % (1 if ok else 0, pq.replace('"', "&quot;"), nom, nom)
        for nom, ok, pq in OBJETS)
    return f'''<!-- widget-seance1-billet:debut -->
<div class="s1w" id="s1w-billet">
  {STYLE}
  <p class="s1w-consigne">Pour chaque objet, choisis la case qui lui va.</p>
  {lignes}
  <p class="s1w-note">Ça ne compte pas dans ta note&nbsp;: c'est pour t'entraîner.</p>
  <script>
  (function(){{
    Array.prototype.forEach.call(document.querySelectorAll("#s1w-billet .s1w-ligne"),function(l){{
      Array.prototype.forEach.call(l.querySelectorAll("button"),function(b){{
        b.addEventListener("click",function(){{
          var ok=b.getAttribute("data-v")===l.getAttribute("data-ok");
          Array.prototype.forEach.call(l.querySelectorAll("button"),function(x){{x.setAttribute("aria-pressed",x===b?"true":"false");}});
          l.querySelector(".s1w-retour").textContent=(ok?"✔ Oui. ":"✘ Pas tout à fait. ")+l.getAttribute("data-pq");
        }});
      }});
    }});
  }})();
  </script>
</div>
<!-- widget-seance1-billet:fin -->'''


def remplacer(t, nom, bloc):
    d, f = "<!-- widget-%s:debut -->" % nom, "<!-- widget-%s:fin -->" % nom
    i, j = t.find(d), t.find(f)
    if i < 0 or j < 0:
        sys.exit("repères absents de la page : " + nom)
    return t[:i] + bloc + t[j + len(f):]


def main():
    t = open(PAGE, encoding="utf-8").read()
    neuf = remplacer(remplacer(t, "seance1-hypothese", bloc_hypothese()), "seance1-billet", bloc_billet())
    if "--verifier" in sys.argv:
        print("✔ blocs à jour" if neuf == t else "✘ blocs périmés : relancer construire.py")
        sys.exit(0 if neuf == t else 1)
    open(PAGE, "w", encoding="utf-8").write(neuf)
    print("✔ blocs posés")


if __name__ == "__main__":
    main()
