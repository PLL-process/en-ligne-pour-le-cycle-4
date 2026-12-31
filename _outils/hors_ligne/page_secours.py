# -*- coding: utf-8 -*-
"""Écrit `hors-ligne.html` (racine du site) — la page de secours du service worker (règle d'or n°384).

    python3 _outils/hors_ligne/page_secours.py            # écrit la page
    python3 _outils/hors_ligne/page_secours.py --verifier # sortie 1 si la page diffère de ce que ce script écrirait

Le service worker la sert à la place d'une page qui n'est pas gardée, quand le réseau manque : elle vit donc à
n'importe quelle adresse du site, et ne contient AUCUN chemin relatif. Les adresses (accueil, pages gardées) se lisent
dans l'inscription du service worker et dans l'index des copies (`__hors-ligne/index.json`, cache `cycle4-pages`).
La mention de licence vient de `licence_cc.py` (n°321), comme partout.
"""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent))
from licence_cc import MENTION  # noqa: E402

DEPOT = ICI.parent.parent
CIBLE = DEPOT / "hors-ligne.html"

PAGE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sans réseau — ce qui est gardé sur cet appareil | Technologie cycle 4</title>
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0d2347">
<style>
:root{--bg:#050f24;--panel:#0d2347;--panel2:#0a1b3d;--border:#274a8a;--title:#81aaff;--sub:#9bbefc;--text:#e4eaf5;--warn:#ffd66b;--ok:#81fba1;--btn:#1d4e89;--btn-h:#2966b1}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--text);font-family:'Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif;margin:0;padding:0 16px 48px;line-height:1.55;font-size:1.05rem}
main{max-width:760px;margin:0 auto}
h1{color:var(--title);font-size:1.6em;margin:28px 0 8px}
h2{color:var(--sub);font-size:1.15em;margin:26px 0 8px}
.carte{background:var(--panel);border:1px solid var(--border);border-radius:14px;padding:14px 18px;margin:14px 0}
.attention{border:2px solid var(--warn)}
ul.liste{list-style:none;margin:0;padding:0}
ul.liste li{padding:10px 0;border-bottom:1px solid rgba(39,74,138,.55)}
ul.liste li:last-child{border-bottom:none}
ul.liste a,ul.liste a:visited{color:var(--text);font-weight:600;text-decoration:underline}
ul.liste .date a,ul.liste .date a:visited{color:var(--sub);font-weight:400}
.date{display:block;color:var(--sub);font-size:.9em}
.garde-alerte{color:var(--warn);font-weight:600}.garde-details{border:1px solid var(--border);border-radius:8px;padding:4px 10px;margin-top:8px}.garde-details summary{display:flex;align-items:center;min-height:44px;color:var(--warn);cursor:pointer}.garde-details summary:focus-visible{outline:3px solid var(--warn);outline-offset:2px}.garde-details ul{padding-left:20px;overflow-wrap:anywhere;font-size:.88em}
.bouton,a.bouton,a.bouton:visited{display:inline-flex;align-items:center;min-height:44px;padding:8px 16px;border-radius:10px;background:var(--btn);border:1px solid #2e5d9f;color:#fff;font-weight:600;text-decoration:none}
.bouton:hover{background:var(--btn-h)}
.bouton:focus-visible,a:focus-visible{outline:3px solid var(--warn);outline-offset:2px}
footer{max-width:760px;margin:30px auto 0;color:var(--sub)}
@media print{body{background:#fff;color:#000}.carte{border-color:#999;background:#fff}}
</style>
</head>
<body>
<main id="contenu">
<h1>📴 Sans réseau</h1>
<div class="carte attention" id="pasGardee">
<p><b>Cette page n’est pas gardée sur cet appareil.</b></p>
<p>Une séquence complète est signalée dans la première liste. Une page déjà ouverte ou une copie incomplète peut manquer de ressources. Tes réponses s’enregistrent sur cet appareil.</p>
</div>
<p id="accueil" hidden><a class="bouton" href="#">🏠 Revenir à l’accueil du site</a></p>

<h2>📥 Les séquences gardées en entier</h2>
<div class="carte"><ul class="liste" id="gardees"><li>Aucune pour l’instant.</li></ul></div>

<h2>📦 Les séances préparées séparément</h2>
<div class="carte"><p class="date">Dernier état enregistré. Ouvre la séance pour vérifier à nouveau ses ressources.</p><ul class="liste" id="lots-seances"><li>Aucune pour l’instant.</li></ul></div>

<h2>🕘 Les pages déjà ouvertes sur cet appareil</h2>
<div class="carte"><ul class="liste" id="vues"><li>Aucune pour l’instant.</li></ul></div>

<h2>💡 Pour garder une séquence</h2>
<div class="carte">
<ol>
<li>Ouvre la séquence quand tu as du réseau.</li>
<li>Pour une copie plus légère, utilise « Préparer une séance sans réseau » si ce bloc est disponible. Pour tout garder, descends en bas.</li>
<li>Appuie sur <b>« 📥 Garder cette séquence pour la lire sans réseau »</b> et attends le ✅.</li>
</ol>
<p id="place"></p>
</div>
</main>
<footer>__LICENCE__</footer>
<script>
(function () {
  'use strict';
  var z = function (x) { return (x < 10 ? '0' : '') + x; };
  function date(iso) { var d = new Date(iso); return isNaN(d) ? '' : 'le ' + z(d.getDate()) + '/' + z(d.getMonth() + 1) + ' à ' + d.getHours() + ' h ' + z(d.getMinutes()); }
  function ligne(url, f, quand) {
    var li = document.createElement('li'), a = document.createElement('a'), s = document.createElement('span');
    a.href = url; a.textContent = f.titre || url; s.className = 'date'; s.textContent = quand;
    li.appendChild(a); li.appendChild(s); return li;
  }
  function genre(u, titre) {
    var f = decodeURI(u).split('/').pop().toLowerCase();
    if (/^qcm/.test(f)) return 'QCM';
    if (/^lexique/.test(f)) return 'Lexique';
    if (/^synthese_eleve/.test(f)) return 'Synthèse';
    if (/^synthese_prof/.test(f)) return 'Synthèse du professeur';
    if (/^(tp|atelier)_/.test(f)) return 'TP';
    return titre || f;
  }
  function remplir(id, items) {
    var ul = document.getElementById(id);
    if (!items.length) return;
    ul.textContent = '';
    items.forEach(function (li) { ul.appendChild(li); });
  }
  if (!('serviceWorker' in navigator) || !('caches' in window)) return;
  if (navigator.onLine !== false && location.pathname.slice(-16) === '/hors-ligne.html') {
    document.getElementById('pasGardee').hidden = true;
    document.querySelector('h1').textContent = '📥 Ce qui est gardé sur cet appareil';
  }
  navigator.serviceWorker.getRegistration().then(function (reg) {
    var racine = reg ? reg.scope : location.href.replace(/[^/]*$/, '');
    var acc = document.getElementById('accueil');
    acc.querySelector('a').href = racine + 'index.html'; acc.hidden = false;
    return caches.open('cycle4-pages').then(function (c) { return c.match(racine + '__hors-ligne/index.json'); });
  }).then(function (rep) { return rep ? rep.json() : {}; }).then(function (idx) {
    var urls = Object.keys(idx);
    // une séquence gardée = la page d'où l'on a appuyé sur « garder » ; ses pages reliées (lexique, QCM…) se rangent dessous
    var tetes = urls.filter(function (u) { return idx[u].gardee && idx[u].gardeEtat === 'complete' && (!idx[u].sequence || idx[u].sequence === u); })
      .sort(function (a, b) { return (idx[b].gardee || '').localeCompare(idx[a].gardee || ''); });
    var vues = urls.filter(function (u) { return !idx[u].gardee || idx[u].gardeEtat !== 'complete'; })
      .sort(function (a, b) { return (idx[b].vue || '').localeCompare(idx[a].vue || ''); });
    remplir('gardees', tetes.map(function (s) {
      var li = ligne(s, idx[s], 'Gardée ' + date(idx[s].gardee));
      var avec = urls.filter(function (u) { return u !== s && idx[u].sequence === s; });
      if (avec.length) {
        var p = document.createElement('span'); p.className = 'date'; p.appendChild(document.createTextNode('Avec : '));
        avec.forEach(function (u, i) {
          if (i) p.appendChild(document.createTextNode(' · '));
          var a = document.createElement('a'); a.href = u; a.textContent = genre(u, idx[u].titre);
          p.appendChild(a);
        });
        li.appendChild(p);
      }
      return li;
    }));
    remplir('vues', vues.map(function (u) { var f = idx[u]; var statut = f.gardeEtat === 'incomplete' ? '⚠ Copie incomplète (' + (f.manquants || []).length + ' ressource(s) à récupérer)' : f.gardeEtat === 'en-cours' ? '⚠ Copie non terminée' : f.gardee ? 'Ancienne copie à revérifier' : 'Ouverte ' + date(f.vue);
      var li = ligne(u, f, statut);
      if (f.gardeEtat === 'incomplete' || f.gardeEtat === 'en-cours' || f.gardee) li.querySelector('.date').classList.add('garde-alerte');
      if (f.gardeEtat === 'incomplete' && (f.manquants || []).length) {
        var d = document.createElement('details'), sm = document.createElement('summary'), l = document.createElement('ul'), aide = document.createElement('p');
        d.className = 'garde-details'; sm.textContent = 'Voir les ressources à récupérer (' + f.manquants.length + ')';
        f.manquants.forEach(function (r) { var item = document.createElement('li'); try { item.textContent = decodeURI(new URL(r).pathname.replace('/en-ligne-pour-le-cycle-4/', '')); } catch (e) { item.textContent = String(r); } l.appendChild(item); });
        aide.className = 'date'; aide.textContent = 'Quand le réseau revient, ouvre la séquence et relance sa sauvegarde. Ne supprime pas tes fichiers déjà téléchargés.';
        d.appendChild(sm); d.appendChild(l); d.appendChild(aide); li.appendChild(d);
      }
      return li; }));
  }).catch(function () {});
  navigator.serviceWorker.getRegistration().then(async function(reg) {
    if (!reg) return;
    var c=await caches.open('cycle4-pages'),r=await c.match(reg.scope+'__hors-ligne/seances.json');
    if (!r) return;
    var idx=await r.json(),items=[];
    Object.keys(idx).forEach(function(p){
      Object.keys(idx[p]).forEach(function(id){
        var f=idx[p][id],url=reg.scope+p.split('/').map(encodeURIComponent).join('/')+'#'+encodeURIComponent(id);
        var statut=f.etat==='complete'?'Dernier téléchargement vérifié':f.etat==='en-cours'?'⚠ Téléchargement non terminé':'⚠ Téléchargement incomplet';
        items.push(ligne(url,{titre:p.split('/').pop().replace(/\\.html$/,'').replace(/_/g,' ')+' — '+f.title},statut+' ; revérifier dans la séance.'));
      });
    });
    remplir('lots-seances',items);
  }).catch(function(){});
  if (navigator.storage && navigator.storage.estimate) {
    navigator.storage.estimate().then(function (e) {
      if (!e || !e.usage) return;
      document.getElementById('place').textContent = 'Place utilisée sur cet appareil : ' + (e.usage / 1048576).toFixed(1).replace('.', ',') + ' Mo.';
    });
  }
})();
</script>
</body>
</html>
"""


def contenu():
    return PAGE.replace("__LICENCE__", MENTION)


def main(args):
    neuf = contenu()
    if "--verifier" in args:
        ok = CIBLE.exists() and CIBLE.read_text(encoding="utf-8") == neuf
        print("✅ hors-ligne.html à jour" if ok else "✘ hors-ligne.html diffère de page_secours.py (relancer le script)")
        return 0 if ok else 1
    CIBLE.write_text(neuf, encoding="utf-8")
    print("✎ hors-ligne.html écrit")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
