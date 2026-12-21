# -*- coding: utf-8 -*-
"""Pose l'activité « À toi de mesurer » dans la séance 1 de 3e_C4.7 (après l'animation « Pourquoi ça lague ? »).

    python3 generer.py              # écrit le bloc dans la page, entre ses deux marqueurs (ou à la place du repère)
    python3 generer.py --verifier   # sortie 1 si le bloc de la page n'est plus celui qu'engendrent ce script et ses mesures

L'élève clique sur « Mesurer » : sa page chronomètre l'aller-retour d'une requête vers six serveurs dont le lieu est
publié (les points d'entrée régionaux d'Amazon Web Services), et pose ses mesures à côté de deux références :
  · le minimum calculé (distance à vol d'oiseau, aller et retour, à 200 000 kilomètres par seconde) ;
  · les mesures prises à Fort-de-France le 05/12/2026 (`mesures_fort-de-france_2026-12-05.json`).
Sans connexion, ou si le réseau bloque la mesure, l'activité se fait avec les mesures de Fort-de-France : la page le dit.

Règle n°305 : rien n'est chargé à l'ouverture ; la requête ne part qu'au clic, et l'activité porte la mention
`activite-en-ligne`. Ce que le script ne juge pas : la justesse des phrases ; le temps réel mesuré par un élève.
"""
import html
import json
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
PAGE = ICI.parents[1] / "sequence_3e_C4.7-C4.8_internet_sainte_luce.html"
DEBUT = "<!-- mesure-latence : début — activité « À toi de mesurer » ; source : _generation/mesure_latence/ (generer.py). Ne pas modifier dans la page. -->"
FIN = "<!-- mesure-latence : fin -->"
REPERE = "<!-- mesure-latence : ici -->"
X0, ECHELLE, MAXI = 8, 0.95, 400            # début des barres, pixels par milliseconde, échelle bornée à 400 ms
HAUT = 74                                   # une ville : sa ligne de nom, puis trois barres de 12


def barre(classe, y, ms, ident=None, cache=False):
    w = max(2.0, min(ms, MAXI) * ECHELLE)
    att = ' id="%s"' % ident if ident else ""
    vis = ' style="opacity:0"' if cache else ""
    return ('<rect class="asc-barre %s"%s x="%d" y="%d" width="%.1f" height="12" rx="3"%s/>'
            % (classe, att, X0, y, w, vis))


def valeur(classe, y, ms, ident=None, cache=False):
    w = max(2.0, min(ms, MAXI) * ECHELLE)
    att = ' id="%s"' % ident if ident else ""
    vis = ' style="opacity:0"' if cache else ""
    return '<text class="asc-sm %s"%s x="%.1f" y="%d"%s>%s</text>' % (classe, att, X0 + w + 6, y + 11, vis, ms)


def bloc():
    d = json.loads((ICI / "mesures_fort-de-france_2026-12-05.json").read_text(encoding="utf-8"))
    R = d["regions"]
    h = 8 + len(R) * HAUT + 62
    svg = ['<svg class="asc-dessin" id="ml-graphe" viewBox="0 0 400 %d" role="img" data-loupe="non" '
           'aria-label="%s" font-family="Segoe UI, system-ui, -apple-system, Helvetica Neue, Arial, sans-serif">' % (h, html.escape(
               "Temps d'aller-retour, en millisecondes, depuis la Martinique. " + " ".join(
                   "%s (%s) : %d kilomètres, minimum calculé %d, mesuré à Fort-de-France %d." % (r["ville"], r["pays"], r["km"], r["min_calcule_ms"], r["min_ms"]) for r in R), quote=True))]
    for i, r in enumerate(R):
        y = 8 + i * HAUT
        svg.append('<g>')
        svg.append('<text x="8" y="%d"><tspan class="asc-gras">%s</tspan><tspan class="asc-sm"> · %s · %s kilomètres</tspan></text>'
                   % (y + 14, r["ville"], r["pays"], format(r["km"], ",").replace(",", " ")))
        svg.append(barre("", y + 22, r["min_calcule_ms"]))
        svg.append(valeur("", y + 22, r["min_calcule_ms"]))
        svg.append(barre("ici", y + 37, r["min_ms"]))
        svg.append(valeur("asc-jaune", y + 37, r["min_ms"]))
        svg.append(barre("vert", y + 52, 0, "ml-b-%s" % r["region"], cache=True))
        svg.append(valeur("asc-vert", y + 52, 0, "ml-v-%s" % r["region"], cache=True))
        svg.append('</g>')
    yl = 8 + len(R) * HAUT + 4
    svg.append('<rect class="asc-barre" x="8" y="%d" width="18" height="12" rx="3"/><text class="asc-sm" x="34" y="%d">minimum calculé (la lumière en ligne droite)</text>' % (yl, yl + 11))
    svg.append('<rect class="asc-barre ici" x="8" y="%d" width="18" height="12" rx="3"/><text class="asc-sm asc-jaune" x="34" y="%d">mesuré à Fort-de-France, le 5 décembre 2026</text>' % (yl + 20, yl + 31))
    svg.append('<rect class="asc-barre vert" x="8" y="%d" width="18" height="12" rx="3"/><text class="asc-sm asc-vert" x="34" y="%d">mesuré depuis ton ordinateur</text>' % (yl + 40, yl + 51))
    svg.append('</svg>')

    cellules = ['<tr><th scope="row">%s</th><td>%d</td><td>%d</td><td id="ml-t-%s">Non mesuré</td></tr>' %
                (html.escape(r["ville"]), r["min_calcule_ms"], r["min_ms"], html.escape(r["region"], quote=True)) for r in R]
    tableau = ('<details><summary>Lire les valeurs en tableau</summary><div style="overflow-x:auto">'
               '<table><caption>Aller-retour en millisecondes</caption><thead><tr><th scope="col">Région</th>'
               '<th scope="col">Modèle</th><th scope="col">Fort-de-France</th><th scope="col">Mesure actuelle</th></tr></thead>'
               '<tbody>' + ''.join(cellules) + '</tbody></table></div></details>')
    regions = [{"r": r["region"], "v": r["ville"]} for r in R]
    js = """<script>
(function(){
  "use strict";
  var R = %s, X0 = %d, K = %s, MAXI = %d;
  var bouton = document.getElementById("ml-go"), etat = document.getElementById("ml-etat");
  if (!bouton || !window.fetch) return;
  function une(adresse){
    var c = new AbortController(), t = setTimeout(function(){ c.abort(); }, 6000), t0 = performance.now();
    return fetch(adresse, {mode: "no-cors", cache: "no-store", signal: c.signal})
      .then(function(){ clearTimeout(t); return performance.now() - t0; },
            function(e){ clearTimeout(t); throw e; });
  }
  function mesurer(region){
    var adresse = "https://dynamodb." + region + ".amazonaws.com/ping", best = Infinity, n = 0;
    function suite(){
      if (n === 4) return Math.round(best);
      n++;
      return une(adresse).then(function(ms){ if (ms < best) best = ms; return suite(); });
    }
    return une(adresse).then(suite);          // le premier essai ouvre la connexion : il est écarté
  }
  function poser(region, ms){
    var b = document.getElementById("ml-b-" + region), v = document.getElementById("ml-v-" + region);
    var w = Math.max(2, Math.min(ms, MAXI) * K);
    b.setAttribute("width", w.toFixed(1)); b.style.opacity = "";
    v.textContent = String(ms); v.style.opacity = "";
    document.getElementById("ml-t-" + region).textContent = String(ms);
    if (X0 + w + 6 > 352) { v.setAttribute("x", (X0 + w - 6).toFixed(1)); v.setAttribute("text-anchor", "end"); v.style.fill = "#05220f"; }
    else { v.setAttribute("x", (X0 + w + 6).toFixed(1)); v.removeAttribute("text-anchor"); v.style.fill = ""; }
  }
  bouton.addEventListener("click", function(){
    var i = 0, reussies = 0;
    bouton.disabled = true;
    R.forEach(function(r){
      document.getElementById("ml-b-" + r.r).style.opacity = "0";
      var v = document.getElementById("ml-v-" + r.r);
      v.style.opacity = "0"; v.textContent = "";
      document.getElementById("ml-t-" + r.r).textContent = "Non mesuré";
    });
    function suivante(){
      if (i === R.length) {
        bouton.disabled = false; bouton.textContent = "↺ Mesurer de nouveau";
        etat.textContent = reussies === R.length ? "Mesures terminées : compare tes barres vertes aux barres jaunes."
          : reussies ? "Mesures terminées, sauf " + (R.length - reussies) + " serveur(s) qui n'a (ont) pas répondu."
          : "La mesure n'a pas abouti : pas de connexion, ou le réseau la bloque. Travaille avec les mesures de Fort-de-France.";
        return;
      }
      var r = R[i++];
      etat.textContent = "Mesure vers " + r.v + "… (" + i + " sur " + R.length + ")";
      mesurer(r.r).then(function(ms){ reussies++; poser(r.r, ms); }, function(){}).then(suivante);
    }
    suivante();
  });
})();
</script>""" % (json.dumps(regions, ensure_ascii=False), X0, ECHELLE, MAXI)

    corr = """<details class="correction"><summary>✅ Correction complète (à ouvrir après tes réponses)</summary>
    <p><b>1. La mesure est toujours plus grande que le minimum calculé.</b> <br>À Fort-de-France, de 1,7 à 4 fois plus&nbsp;: Virginie 107 contre 32, Paris 151 contre 69, Sydney 276 contre 161. <br>Le minimum suppose une fibre tendue en ligne droite. <br>En vrai, le câble fait des détours, chaque routeur traversé fait attendre un peu, et le serveur met un peu de temps à répondre. <br>Les six mesures de référence dépassent le modèle. La comparaison ne révèle pas le chemin réel.</p>
    <p><b>2. São Paulo est plus près que Paris, mais il a répondu moins vite</b> (181 contre 151). <br>Le message ne suit pas la ligne droite de la carte&nbsp;: il suit les câbles qui existent et les accords entre opérateurs. <br>Un détour est une hypothèse, pas une preuve : le trajet, l’accès et le traitement peuvent expliquer les écarts.</p>
    <p><b>3. Sydney est plus loin que Tokyo, mais il a répondu plus vite</b> (276 contre 347). <br>Même leçon&nbsp;: ce qui compte, c'est la longueur du chemin réel et le nombre de routeurs, pas la distance sur la carte. <br>Ces mesures ne suffisent pas à dire quel trajet a été pris.</p>
    <p><b>Et tes mesures&nbsp;?</b> <br>Elles changent d'un jour à l'autre, d'un réseau à l'autre&nbsp;: c'est normal. <br>Une valeur manquante signifie « non mesuré », pas zéro.</p>
  </details>"""

    lignes = [DEBUT,
              '<section class="card" id="mesure-latence">',
              '  <style>#ml-graphe text{font-size:16.5px}#ml-graphe .asc-sm{font-size:15px}#ml-go{min-height:44px}</style>',
              "  <h3>🧪 À toi de mesurer&nbsp;: combien de temps pour un aller-retour&nbsp;?</h3>",
              '  <p class="activite-en-ligne">🌐 Cette activité demande une connexion Internet. <br>Sans connexion, travaille avec les mesures de Fort-de-France (barres jaunes).</p>',
              "  <p>🏠 En salle C1 ou à la maison (10&nbsp;minutes). <br>Clique sur «&nbsp;Mesurer&nbsp;»&nbsp;: ton navigateur chronomètre des requêtes HTTPS vers six régions : une requête de préparation, puis le plus court de quatre essais. Ce n’est pas un ping ICMP.</p>",
              '  <p><button type="button" class="btn" id="ml-go">▶ Mesurer depuis mon ordinateur</button></p>',
              '  <p class="asc-source" id="ml-etat" aria-live="polite">Les serveurs contactés sont ceux d\'Amazon&nbsp;: ils voient l\'adresse publique de ton réseau, comme n\'importe quel site.</p>',
              "  " + "\n  ".join(svg),
              "  " + tableau,
              '  <div class="exo">',
              '    <label for="ml_q1" style="display:block"><b>1.</b> Compare, pour chaque ville, la mesure de Fort-de-France et le minimum calculé (dans le graphique ou le tableau). Que remarques-tu&nbsp;? Explique.</label>',
              '    <textarea id="ml_q1" placeholder="La barre jaune est…"></textarea>',
              '    <label for="ml_q2" style="display:block;margin-top:10px"><b>2.</b> São Paulo, au Brésil, est plus près de la Martinique que Paris. <br>Pourtant, Paris a répondu plus vite. Propose une explication.</label>',
              '    <textarea id="ml_q2" placeholder="Le message ne va pas…"></textarea>',
              '    <label for="ml_q3" style="display:block;margin-top:10px"><b>3.</b> Sydney est plus loin que Tokyo, mais il a répondu plus vite. Que montre ce résultat&nbsp;?</label>',
              '    <textarea id="ml_q3" placeholder="Ce qui compte, c\'est…"></textarea>',
              "  " + corr,
              "  </div>",
              "</section>",
              js,
              FIN]
    return "\n".join(lignes)


def main():
    page = PAGE.read_text(encoding="utf-8")
    nouveau = bloc()
    if DEBUT in page:
        i = page.index(DEBUT); j = page.index(FIN, i) + len(FIN); actuel = page[i:j]
    else:
        actuel = None
    if "--verifier" in sys.argv:
        if actuel != nouveau:
            print("✘ le bloc « À toi de mesurer » de la page n'est plus celui qu'engendre generer.py"); return 1
        print("✅ bloc « À toi de mesurer » à jour"); return 0
    if actuel is not None:
        page = page.replace(actuel, nouveau, 1)
    elif REPERE in page:
        page = page.replace(REPERE, nouveau, 1)
    else:
        print("✘ ni bloc ni repère « %s » dans la page" % REPERE); return 1
    PAGE.write_text(page, encoding="utf-8"); print("✔ activité posée dans", PAGE.name); return 0


if __name__ == "__main__":
    raise SystemExit(main())
