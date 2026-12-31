/* sw.js — règle d'or n°384 : le site se garde.
 *
 * Une page ouverte une fois en ligne se rouvre sans réseau, avec ses images et ses voix ; une séquence se garde
 * entière, d'un geste ; en ligne, l'élève lit toujours la dernière version. Source et mode d'emploi :
 * `_outils/hors_ligne/` (LISEZMOI.md). Ce fichier est à la racine du site pour que sa portée couvre tout le site.
 *
 * Stratégies (une requête GET du site seulement ; tout le reste passe sans être touché) :
 *   - une PAGE (navigation, .html) : le réseau d'abord ; s'il ne répond pas en 8 s et qu'une copie existe, la copie ;
 *     sans réseau ni copie : `hors-ligne.html`, qui liste ce qui est gardé sur l'appareil ;
 *   - un FICHIER (image, son, modèle 3D, script) : la copie tout de suite si elle existe, mise à jour en arrière-plan ;
 *     sinon le réseau, puis la copie ;
 *   - un SON lu par morceaux (en-tête Range) : découpé dans la copie entière si elle existe, sinon le réseau.
 *
 * Les copies sont dans un seul cache, `cycle4-pages`, qui ne change JAMAIS de nom : changer de version du service
 * worker ne doit pas effacer les séquences qu'un élève a gardées. L'index des pages gardées (titre, date) est une
 * entrée de ce cache : `__hors-ligne/index.json`.
 */
'use strict';

var VERSION = '2026-12-31.4';
var PAGES = 'cycle4-pages';
var COQUILLE = 'cycle4-coquille-1';
var RACINE = new URL('./', self.location).href;
var INDEX = RACINE + '__hors-ligne/index.json';
var SECOURS = RACINE + 'hors-ligne.html';
var LISTE = RACINE + '_ressources-communes/hors-ligne/fichiers.json';
var DELAI_PAGE = 8000;
var DEPUIS_COPIE = new Map();       // client ouvert sur une copie → date de la copie

var COQUILLE_FICHIERS = [
  'hors-ligne.html',
  'manifeste.webmanifest',
  '_ressources-communes/hors-ligne/icone-192.png',
  '_ressources-communes/hors-ligne/icone-512.png'
];

/* Les fichiers qu'une page fait venir, lus dans son HTML : images, sons, modèles, scripts, feuilles. */
var EXTENSIONS = /\.(?:png|jpe?g|gif|webp|avif|svg|ico|mp3|ogg|oga|opus|wav|m4a|mp4|webm|vtt|glb|gltf|js|css|json|woff2?|ttf|otf|pdf|pkt)$/i;
var ATTRIBUTS = /\b(?:src|href|poster|data-[a-z0-9-]+)\s*=\s*(?:"([^"]+)"|'([^']+)')/gi;
var SRCSET = /\bsrcset\s*=\s*(?:"([^"]+)"|'([^']+)')/gi;
var LIMITE_SEQUENCE = 250 * 1024 * 1024;   // une séquence qui pèserait plus (aucune aujourd'hui) s'arrête et le dit

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(COQUILLE)
      .then(function (c) {
        var requis = COQUILLE_FICHIERS.map(function (f) { return new Request(RACINE + f, { cache: 'reload' }); });
        return c.addAll(requis).catch(function (err) {
          // Un appareil déjà équipé ne doit pas rester bloqué sur l'ancien worker si le quota
          // refuse la mise à jour de la coquille. Ne jamais effacer les copies existantes ;
          // si la coquille était incomplète (première installation), l'échec reste un échec.
          return Promise.all(requis.map(function (r) { return c.match(r.url); })).then(function (copies) {
            if (!copies.every(function (r) { return r && r.ok; })) throw err;
          });
        });
      })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys()
      .then(function (noms) {
        return Promise.all(noms.filter(function (n) { return n.indexOf('cycle4-coquille-') === 0 && n !== COQUILLE; })
          .map(function (n) { return caches.delete(n); }));
      })
      .then(function () { return self.clients.claim(); })
  );
});

function duSite(url) { return url.indexOf(RACINE) === 0 && url.indexOf(RACINE + '__hors-ligne/') !== 0; }
function sansAncre(url) { var u = new URL(url); u.hash = ''; return u.href; }
function estPage(req, url) {
  return req.mode === 'navigate' || /\.html?$/i.test(new URL(url).pathname) || /\/$/.test(new URL(url).pathname);
}

/* Une copie porte sa date dans un en-tête, pour que la page dise « gardée le … ». */
function dater(rep) {
  return rep.clone().blob().then(function (corps) {
    var h = new Headers(rep.headers);
    h.set('x-garde-le', new Date().toISOString());
    return new Response(corps, { status: rep.status, statusText: rep.statusText, headers: h });
  });
}

function lireIndex(cache) {
  return cache.match(INDEX).then(function (r) { return r ? r.json() : {}; }).catch(function () { return {}; });
}
function ecrireIndex(cache, idx) {
  return cache.put(INDEX, new Response(JSON.stringify(idx), { headers: { 'content-type': 'application/json' } }));
}
var fileIndex = Promise.resolve();
function noterPage(url, html, extra) {
  var m = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(html || '');
  var titre = m ? m[1].replace(/\s+/g, ' ').replace(/&amp;/g, '&').replace(/&#39;|&rsquo;/g, '’').trim() : url;
  fileIndex = fileIndex.then(function () {
    return caches.open(PAGES).then(function (cache) {
      return lireIndex(cache).then(function (idx) {
        var ancien = idx[url] || {};
        idx[url] = Object.assign({}, ancien, { titre: titre, vue: new Date().toISOString() }, extra || {});
        return ecrireIndex(cache, idx);
      });
    });
  }).catch(function () {});
  return fileIndex;
}

function garderReponse(req, rep) {
  if (!rep || rep.status !== 200 || rep.type !== 'basic') return Promise.resolve();
  return dater(rep).then(function (datee) {
    return caches.open(PAGES).then(function (c) { return c.put(sansAncre(req.url || req), datee); });
  }).catch(function () {});
}

function avecDelai(promesse, ms) {
  return new Promise(function (ok, ko) {
    var t = setTimeout(function () { ko(new Error('délai')); }, ms);
    promesse.then(function (v) { clearTimeout(t); ok(v); }, function (err) { clearTimeout(t); ko(err); });
  });
}

function servirPage(e) {
  var req = e.request, url = sansAncre(req.url);
  var reseau = fetch(req).then(function (rep) {
    if (rep && rep.status === 200 && rep.type === 'basic') {
      var copie = rep.clone();
      e.waitUntil(garderReponse(req, rep.clone()).then(function () {
        return copie.text().then(function (html) { return noterPage(url, html); });
      }));
    }
    return rep;
  });
  return caches.match(url, { cacheName: PAGES }).then(function (copie) {
    var essai = copie ? avecDelai(reseau, DELAI_PAGE) : reseau;
    return essai.catch(function () {
      if (copie) {
        if (e.resultingClientId) DEPUIS_COPIE.set(e.resultingClientId, copie.headers.get('x-garde-le') || '');
        return copie;
      }
      return caches.match(SECOURS, { cacheName: COQUILLE }).then(function (s) {
        return s || new Response('<!doctype html><meta charset="utf-8"><title>Sans réseau</title><p>Pas de réseau, et cette page n’a pas été gardée sur cet appareil.</p>',
          { status: 503, headers: { 'content-type': 'text/html; charset=utf-8' } });
      });
    });
  });
}

/* Un son, une vidéo : le navigateur demande un morceau (Range). On le découpe dans la copie entière. */
function servirMorceau(req) {
  return caches.match(sansAncre(req.url), { cacheName: PAGES }).then(function (copie) {
    if (!copie) return fetch(req);
    return copie.arrayBuffer().then(function (buf) {
      var m = /bytes=(\d*)-(\d*)/.exec(req.headers.get('range') || '');
      var total = buf.byteLength;
      var debut = m && m[1] ? parseInt(m[1], 10) : 0;
      var fin = m && m[2] ? Math.min(parseInt(m[2], 10), total - 1) : total - 1;
      if (m && !m[1] && m[2]) { debut = Math.max(0, total - parseInt(m[2], 10)); fin = total - 1; }
      if (debut >= total || debut > fin) {
        return new Response(null, { status: 416, headers: { 'content-range': 'bytes */' + total } });
      }
      var h = new Headers(copie.headers);
      h.set('content-range', 'bytes ' + debut + '-' + fin + '/' + total);
      h.set('content-length', String(fin - debut + 1));
      h.set('accept-ranges', 'bytes');
      return new Response(buf.slice(debut, fin + 1), { status: 206, statusText: 'Partial Content', headers: h });
    });
  });
}

function servirFichier(e) {
  var req = e.request;
  return caches.match(sansAncre(req.url)).then(function (copie) {
    var reseau = fetch(req).then(function (rep) {
      e.waitUntil(garderReponse(req, rep.clone()));
      return rep;
    });
    if (copie) { e.waitUntil(reseau.catch(function () {})); return copie; }
    return reseau;
  });
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET' || !duSite(req.url)) return;
  if (req.headers.has('range')) { e.respondWith(servirMorceau(req)); return; }
  if (estPage(req, req.url)) { e.respondWith(servirPage(e)); return; }
  e.respondWith(servirFichier(e));
});

/* ── Garder une séquence entière : la page, les pages de son dossier qu'elle relie, et tout ce qu'elles font venir ── */

function fichiersDe(html, base) {
  var out = new Set(), m;
  function ajouter(brut) {
    if (!brut || /^(?:data:|blob:|javascript:|mailto:|tel:|#)/i.test(brut)) return;
    var u;
    try { u = new URL(brut.trim(), base); } catch (err) { return; }
    u.hash = ''; u.search = '';
    if (!duSite(u.href)) return;
    if (EXTENSIONS.test(u.pathname)) out.add(u.href);
  }
  ATTRIBUTS.lastIndex = 0;
  while ((m = ATTRIBUTS.exec(html))) ajouter(m[1] || m[2]);
  SRCSET.lastIndex = 0;
  while ((m = SRCSET.exec(html))) (m[1] || m[2]).split(',').forEach(function (p) { ajouter(p.trim().split(/\s+/)[0]); });
  return Array.from(out);
}

function prendre(url, cache) {
  return fetch(url, { cache: 'no-cache' }).then(function (rep) {
    if (!rep || rep.status !== 200) throw new Error(url + ' : ' + (rep ? rep.status : 'pas de réponse'));
    return dater(rep).then(function (datee) {
      var taille = Number(rep.headers.get('content-length')) || 0;
      return cache.put(url, datee.clone()).then(function () { return { rep: datee, taille: taille }; });
    });
  });
}

/* Une tentative incomplète ne devient jamais une nouvelle copie certifiée.
 * L'ancienne date est conservée à titre informatif ; aucun fichier du cache n'est supprimé ici. */
function noterGarde(urls, racine, etat, manquants, total) {
  fileIndex = fileIndex.catch(function () {}).then(function () {
    return caches.open(PAGES).then(function (cache) {
      return lireIndex(cache).then(function (idx) {
        var date = new Date().toISOString();
        var fiche = idx[racine] || {};
        var avant = fiche.gardee || fiche.gardePrecedente || null;
        if (etat === 'complete') {
          urls.forEach(function (u) {
            var f = idx[u] || {};
            idx[u] = Object.assign({}, f, { gardee: date, gardeEtat: 'complete',
              gardePrecedente: f.gardee || f.gardePrecedente || null,
              manquants: [], gardeTotal: total, sequence: racine });
          });
        } else {
          idx[racine] = Object.assign({}, fiche, { gardee: null, gardePrecedente: avant,
            gardeEtat: etat, manquants: manquants || [], gardeTotal: total || 0,
            gardeTentative: date, vue: fiche.vue || date, sequence: racine });
        }
        return ecrireIndex(cache, idx).then(function () { return date; });
      });
    });
  });
  return fileIndex;
}
function garderSequence(page, pagesLiees, port) {
  var parler = function (msg) { try { port.postMessage(msg); } catch (err) { /* page fermée */ } };
  var pages = [sansAncre(page)].concat((pagesLiees || []).map(sansAncre))
    .filter(function (u, i, t) { return duSite(u) && t.indexOf(u) === i; });
  var fichiers = new Set(), poids = 0, faits = 0, rates = [], manifesteRate = false;
  return noterGarde([], sansAncre(page), 'en-cours', [], 0).then(function () { return caches.open(PAGES); }).then(function (cache) {
    // 1. les pages, pour lire ce qu'elles font venir
    return pages.reduce(function (p, url) {
      return p.then(function () {
        return prendre(url, cache).then(function (r) {
          poids += r.taille; faits++;
          parler({ type: 'progres', faits: faits, total: pages.length, poids: poids });
          return r.rep.clone().text().then(function (html) {
            fichiersDe(html, url).forEach(function (f) { fichiers.add(f); });
            return noterPage(url, html, {});
          });
        }).catch(function () { rates.push(url); });
      });
    }, Promise.resolve()).then(function () {
      // 1 bis. les fichiers que le dossier de chaque page porte (`fichiers.json`, écrit par poser.py) : y compris ceux
      // dont la page construit le nom en JavaScript, qu'une lecture du HTML ne voit pas
      return fetch(LISTE, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error('inventaire indisponible'); return r.json(); }).catch(function () { manifesteRate = true; rates.push(LISTE); return {}; })
        .then(function (liste) {
          pages.forEach(function (u) {
            var dossier = decodeURI(u.slice(RACINE.length)).replace(/[^/]*$/, '');
            (liste[dossier] || []).forEach(function (f) { fichiers.add(RACINE + f.split('/').map(encodeURIComponent).join('/')); });
          });
        });
    }).then(function () {
      // 2. les fichiers, quatre à la fois
      var liste = Array.from(fichiers), total = pages.length + liste.length + (manifesteRate ? 1 : 0), i = 0;
      function suivant() {
        if (i >= liste.length) return Promise.resolve();
        if (poids > LIMITE_SEQUENCE) { while (i < liste.length) rates.push(liste[i++]); return Promise.resolve(); }
        var url = liste[i++];
        return prendre(url, cache).then(function (r) { poids += r.taille; }, function () { rates.push(url); })
          .then(function () { faits++; parler({ type: 'progres', faits: faits, total: total, poids: poids }); return suivant(); });
      }
      return Promise.all([suivant(), suivant(), suivant(), suivant()]).then(function () {
        return noterGarde(pages, sansAncre(page), rates.length ? 'incomplete' : 'complete', rates, total).then(function (date) {
          parler({ type: 'fini', faits: faits, total: total, poids: poids, rates: rates, le: rates.length ? null : date });
        });
      });
    });
  }).catch(function (err) {
    parler({ type: 'erreur', message: String(err && err.message || err) });
  });
}

self.addEventListener('message', function (e) {
  var d = e.data || {}, port = e.ports && e.ports[0];
  if (d.type === 'etat' && port) {
    var id = e.source && e.source.id;
    var le = id && DEPUIS_COPIE.has(id) ? DEPUIS_COPIE.get(id) : null;
    if (id) DEPUIS_COPIE.delete(id);
    caches.open(PAGES).then(lireIndex).then(function (idx) {
      var fiche = idx[sansAncre(d.url || '')] || {};
      port.postMessage({ type: 'etat', version: VERSION, depuisCopie: le !== null, copieDu: le, gardee: fiche.gardeEtat === 'complete' ? fiche.gardee : null, gardeEtat: fiche.gardeEtat || (fiche.gardee ? 'ancienne' : null), manquants: fiche.manquants || [] });
    });
  } else if (d.type === 'garder' && port) {
    e.waitUntil(garderSequence(d.url, d.pages, port));
  }
});

/* Lot ciblé (rentrée 2027). Ne supprime aucune copie et ne change jamais gardeEtat de la séquence entière. */
var LOTS_SEANCES = RACINE + '_ressources-communes/hors-ligne/seances.json';
var INDEX_SEANCES = RACINE + '__hors-ligne/seances.json';
var fileSeances = Promise.resolve();
function cheminSeance(url) {
  var u = new URL(url); u.hash = ''; u.search = '';
  if (!duSite(u.href)) throw new Error('Page hors site');
  return decodeURI(u.href.slice(RACINE.length));
}
function urlLot(f) {
  if (!f || typeof f.path !== 'string' || !/^[a-f0-9]{40}$/.test(f.sha) || !Number.isSafeInteger(f.size) || f.size < 0 ||
      f.path.split('/').some(function (p) { return !p || p === '..' || p === '.'; })) throw new Error('Inventaire invalide');
  var u = RACINE + f.path.split('/').map(encodeURIComponent).join('/');
  if (!duSite(u)) throw new Error('Ressource hors site');
  return u;
}
async function verifierLot(rep, f) {
  if (!rep || rep.status !== 200) return false;
  var b = new Uint8Array(await rep.clone().arrayBuffer());
  if (b.length !== f.size) return false;
  var prefix = new TextEncoder().encode('blob ' + b.length + '\0');
  var full = new Uint8Array(prefix.length+b.length); full.set(prefix); full.set(b,prefix.length);
  var digest = new Uint8Array(await crypto.subtle.digest('SHA-1',full));
  return Array.from(digest).map(function (v) { return v.toString(16).padStart(2,'0'); }).join('') === f.sha;
}
async function lireLots(cache, fresh) {
  var rep;
  try {
    rep = await fetch(LOTS_SEANCES,{cache:'no-cache'});
    if (!rep.ok) throw new Error('Inventaire inaccessible');
  } catch(e) {
    if (fresh) throw e;
    rep = await cache.match(LOTS_SEANCES);
    if (!rep) throw new Error('Inventaire non gardé');
  }
  var data = await rep.clone().json();
  if (data.version !== 1 || !data.pages) throw new Error('Inventaire incompatible');
  return {data:data,rep:rep};
}
async function lireIndexSeances(cache) {
  var r = await cache.match(INDEX_SEANCES);
  return r ? r.json() : {};
}
function noterSeance(cache, chemin, id, fiche) {
  var task=fileSeances.catch(function(){}).then(async function() {
    var idx=await lireIndexSeances(cache);
    if (!idx[chemin]) idx[chemin]={};
    idx[chemin][id]=fiche;
    await cache.put(INDEX_SEANCES,new Response(JSON.stringify(idx),{headers:{'content-type':'application/json'}}));
  });
  fileSeances=task;
  return task;
}
async function etatSeances(page) {
  var chemin=cheminSeance(page),cache=await caches.open(PAGES),lot=await lireLots(cache,false);
  var lots=lot.data.pages[chemin] || {},idx=await lireIndexSeances(cache),old=idx[chemin]||{};
  var out=[];
  for (var id of Object.keys(lots)) {
    var s=lots[id],prev=old[id],manquants=[],etat='non gardée';
    if (prev) {
      // Un état vert précédemment écrit ne suffit pas : revérifier tous les octets à la demande.
      for (var f of s.files) {
        var url=urlLot(f);
        if (!await verifierLot(await cache.match(url),f)) manquants.push(url);
      }
      etat=manquants.length?'incomplete':'complete';
    }
    out.push({id:id,title:s.title,total:s.files.length,poids:s.files.reduce(function(n,f){return n+f.size;},0),etat:etat,manquants:manquants,prealables:s.prealables||[]});
  }
  return out;
}
async function garderSeance(page,id,port) {
  var parler=function(m){try{port.postMessage(m);}catch(e){}};
  try {
    var chemin=cheminSeance(page),cache=await caches.open(PAGES),lot=await lireLots(cache,true);
    var s=(lot.data.pages[chemin]||{})[id];
    if (!s || !Array.isArray(s.files) || !s.files.length) throw new Error('Séance non inventoriée');
    var liste=s.files.map(function(f){return {f:f,url:urlLot(f)};});
    if (new Set(liste.map(function(x){return x.url;})).size!==liste.length ||
        !liste.some(function(x){return x.f.path===chemin;}) ||
        s.files.reduce(function(n,f){return n+f.size;},0)>LIMITE_SEQUENCE) throw new Error('Lot invalide ou trop volumineux');
    var manquants=[],faits=0,poids=0,reutilises=0;
    await cache.put(LOTS_SEANCES,lot.rep.clone());
    await noterSeance(cache,chemin,id,{title:s.title,etat:'en-cours',manquants:[],date:Date.now()});
    // Séquentiel : un seul gros média en mémoire à la fois. Les fichiers exacts déjà enregistrés sont réutilisés.
    for (var item of liste) {
      try {
        var existing=await cache.match(item.url);
        if (await verifierLot(existing,item.f)) reutilises++;
        else {
          var rep=await fetch(item.url,{cache:'no-cache'});
          if (!await verifierLot(rep,item.f)) throw new Error('Fichier absent ou version différente');
          await cache.put(item.url,await dater(rep));
          if (!await verifierLot(await cache.match(item.url),item.f)) throw new Error('Copie non vérifiée');
          poids+=item.f.size;
        }
        faits++;
      } catch(e) {manquants.push(item.url);}
      parler({type:'seance-progres',faits:faits,total:liste.length,traites:faits+manquants.length,poids:poids});
    }
    // Vérification finale, y compris si le navigateur a évincé une ressource pendant l'opération.
    for (var item of liste) {
      if (!manquants.includes(item.url) && !await verifierLot(await cache.match(item.url),item.f)) manquants.push(item.url);
    }
    await noterSeance(cache,chemin,id,{title:s.title,etat:manquants.length?'incomplete':'complete',manquants:manquants,date:Date.now()});
    parler({type:'seance-fini',id:id,faits:liste.length-manquants.length,total:liste.length,manquants:manquants,poids:poids,reutilises:reutilises});
  } catch(e) {parler({type:'seance-erreur',message:String(e.message||e)});}
}
self.addEventListener('message',function(e){
  var d=e.data||{},port=e.ports&&e.ports[0];
  if (!port) return;
  if (d.type==='garder-seance') e.waitUntil(garderSeance(d.url,d.id,port));
  else if (d.type==='etat-seances') e.waitUntil(etatSeances(d.url).then(function(l){port.postMessage({type:'seance-etat',lots:l});}).catch(function(err){port.postMessage({type:'seance-erreur',message:String(err.message||err)});}));
});
