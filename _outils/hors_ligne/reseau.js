/* Règle d'or n°384 — le site se garde. Bloc posé dans chaque page par `_outils/hors_ligne/poser.py` ; ne pas le
   modifier dans la page. Il fait trois choses, et rien d'autre :
   1. en ligne (https), il inscrit le service worker du site (`sw.js`, à la racine) : la page ouverte une fois se
      rouvrira sans réseau ;
   2. sans réseau, il le dit en haut de la page, avec la date de la copie, et marque les activités qui demandent un
      outil en ligne (`.activite-en-ligne`, n°305) ; quand le réseau revient, il propose la dernière version ;
   3. dans le pied de page, un bouton garde la séquence entière (la page, les pages de son dossier qu'elle relie,
      leurs images et leurs voix).
   Ouverte depuis un fichier (le kit sur clé USB), la page est déjà sans réseau : ni service worker, ni bouton. */
(function () {
  'use strict';
  var moi = document.currentScript;
  var RACINE = (moi && moi.getAttribute('data-racine')) || './';
  try { if (window.top !== window.self) return; } catch (e) { return; }   // figure montrée dans le cadre de sa séquence
  if (window.__horsLigne384) return; window.__horsLigne384 = true;

  var servi = location.protocol === 'https:' || /^(?:localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname);
  var swOk = servi && 'serviceWorker' in navigator && 'caches' in window;
  var ICI = location.href.split('#')[0].split('?')[0];
  var DOSSIER = ICI.replace(/[^/]*$/, '');
  var etat = { depuisCopie: false, copieDu: null, gardee: null };

  function el(nom, attrs, texte) {
    var n = document.createElement(nom);
    for (var k in attrs || {}) n.setAttribute(k, attrs[k]);
    if (texte) n.textContent = texte;
    return n;
  }
  function date(iso) {
    if (!iso) return '';
    var d = new Date(iso); if (isNaN(d)) return '';
    var z = function (x) { return (x < 10 ? '0' : '') + x; };
    return 'le ' + z(d.getDate()) + '/' + z(d.getMonth() + 1) + ' à ' + d.getHours() + ' h ' + z(d.getMinutes());
  }
  function mo(octets) {
    if (!octets) return '';
    return octets < 1048576 ? Math.max(1, Math.round(octets / 1024)) + ' Ko' : (octets / 1048576).toFixed(1).replace('.', ',') + ' Mo';
  }

  /* ── 1. Le bandeau ─────────────────────────────────────────────────────────────────────────────────────────── */
  var bandeau = el('div', { 'class': 'hl-bandeau', role: 'status', 'aria-live': 'polite' });
  bandeau.hidden = true;
  var phrase = el('p');
  bandeau.appendChild(phrase);
  function poserBandeau() {
    // dans le contenu principal s'il y en a un (tout texte se range dans un repère : axe-core `region`)
    var hote = document.querySelector('main') || document.body;
    var saut = hote === document.body ? document.querySelector('body > a.skip, body > .skip') : null;
    if (saut) hote.insertBefore(bandeau, saut.nextSibling);
    else hote.insertBefore(bandeau, hote.firstChild);
  }

  function lienGardees() {
    if (!swOk) return null;
    var a = el('a', { href: RACINE + 'hors-ligne.html' }, 'Voir ce qui est gardé sur cet appareil');
    return a;
  }

  function direSansReseau() {
    marquerActivites(true);
    majGarder();
    if (!servi) return;              // le kit, ouvert depuis un fichier : sans réseau par nature, pas de bandeau sur chaque page
    bandeau.classList.remove('hl-revenu');
    phrase.textContent = etat.depuisCopie
      ? '📴 Pas de réseau. Tu lis la copie gardée sur cet appareil' + (etat.copieDu ? ' ' + date(etat.copieDu) : '') + '. Tes réponses s’enregistrent quand même.'
      : '📴 Pas de réseau en ce moment. Tu peux continuer : tes réponses s’enregistrent sur cet appareil.';
    var a = lienGardees();
    if (a) { phrase.appendChild(document.createTextNode(' ')); phrase.appendChild(a); phrase.appendChild(document.createTextNode('.')); }
    bandeau.hidden = false;
  }

  /* Le réseau est là mais n'a pas répondu à temps (8 s) : la page vient de la copie. */
  function direCopieLente() {
    bandeau.classList.remove('hl-revenu');
    phrase.textContent = '🐢 Le réseau ne répond pas assez vite : tu lis la copie gardée sur cet appareil' + (etat.copieDu ? ' ' + date(etat.copieDu) : '') + '. ';
    var b = el('button', { type: 'button', 'class': 'hl-bouton' }, '🔄 Charger la dernière version');
    b.addEventListener('click', function () { location.reload(); });
    phrase.appendChild(b);
    bandeau.hidden = false;
  }

  function direRevenu() {
    marquerActivites(false);
    majGarder();
    if (!etat.depuisCopie) { bandeau.hidden = true; return; }
    bandeau.classList.add('hl-revenu');
    phrase.textContent = '📶 Le réseau est revenu. ';
    var b = el('button', { type: 'button', 'class': 'hl-bouton' }, '🔄 Charger la dernière version');
    b.addEventListener('click', function () { location.reload(); });
    phrase.appendChild(b);
    bandeau.hidden = false;
  }

  /* ── 2. Les activités qui demandent un outil en ligne (n°305) ───────────────────────────────────────────────── */
  function marquerActivites(sans) {
    // La mention 🌐 dit déjà ce que l'activité demande et son repli : on ne la double pas d'une phrase, on lui pose
    // seulement, en tête, l'état du moment (n°378 : pas un mot de plus que nécessaire).
    var mentions = document.querySelectorAll('.activite-en-ligne');
    for (var i = 0; i < mentions.length; i++) {
      var m = mentions[i], marque = m.querySelector(':scope > .hl-sans-reseau');
      if (sans && !marque) m.insertBefore(el('strong', { 'class': 'hl-sans-reseau' }, '📴 Pas de réseau en ce moment'), m.firstChild);
      else if (!sans && marque) m.removeChild(marque);
    }
  }

  /* ── 3. Garder la séquence ───────────────────────────────────────────────────────────────────────────────── */
  var garder = null, bouton = null, etiquette = null;

  function pagesLiees() {
    var vues = {}, out = [];
    var liens = document.querySelectorAll('a[href]');
    for (var i = 0; i < liens.length; i++) {
      var h = liens[i].getAttribute('href');
      if (!h || /^(?:[a-z]+:|\/\/|#)/i.test(h)) continue;
      var u;
      try { u = new URL(h, ICI); } catch (e) { continue; }
      u.hash = ''; u.search = '';
      var s = u.href;
      if (s === ICI || !/\.html?$/i.test(u.pathname) || s.indexOf(DOSSIER) !== 0 || vues[s]) continue;
      vues[s] = 1; out.push(s);
    }
    return out.length > 40 ? [] : out;          // une page d'accueil relie tout le site : elle se garde seule
  }

  function poserGarder() {
    if (!swOk) return;
    var liees = pagesLiees();
    garder = el('div', { 'class': 'hl-garder' });
    bouton = el('button', { type: 'button', 'class': 'hl-bouton' },
      liees.length ? '📥 Garder cette séquence pour la lire sans réseau' : '📥 Garder cette page pour la lire sans réseau');
    etiquette = el('span', { 'class': 'hl-etat', role: 'status', 'aria-live': 'polite' });
    bouton.addEventListener('click', function () { lancerGarde(liees); });
    garder.appendChild(bouton);
    garder.appendChild(etiquette);
    var lic = document.querySelector('.licence-cc');
    var pied = (lic && lic.closest('footer')) || document.querySelector('body > footer:last-of-type') || null;
    if (pied) pied.appendChild(garder);
    else document.body.appendChild(garder);
    majGarder();
  }

  function majGarder() {
    if (!garder) return;
    var sans = navigator.onLine === false;
    bouton.hidden = sans;
    if (etat.gardee) {
      etiquette.textContent = '✅ Gardée sur cet appareil ' + date(etat.gardee) + '.' + (sans ? '' : ' Le bouton met la copie à jour.');
      if (!sans) bouton.textContent = '🔄 Mettre à jour la copie gardée';
    } else if (sans) {
      etiquette.textContent = '';
    }
  }

  function lancerGarde(liees) {
    var sw = navigator.serviceWorker.controller;
    if (!sw) { etiquette.textContent = '⏳ Un instant : la page se prépare. Réessaie dans quelques secondes.'; return; }
    if (navigator.storage && navigator.storage.persist) { try { navigator.storage.persist(); } catch (e) { /* refus : la copie reste, mais le navigateur pourra la vider */ } }
    bouton.disabled = true;
    etiquette.textContent = '⏳ Je garde la séquence…';
    var canal = new MessageChannel();
    canal.port1.onmessage = function (ev) {
      var d = ev.data || {};
      if (d.type === 'progres') {
        etiquette.textContent = '⏳ ' + d.faits + ' fichier' + (d.faits > 1 ? 's' : '') + ' sur ' + d.total + (d.poids ? ' (' + mo(d.poids) + ')' : '') + '…';
      } else if (d.type === 'fini') {
        bouton.disabled = false;
        etat.gardee = d.le;
        majGarder();
        var n = (d.rates || []).length;
        etiquette.textContent = (n
          ? '⚠️ Copie incomplète : ' + n + ' fichier' + (n > 1 ? 's' : '') + ' sur ' + d.total + ' n’' + (n > 1 ? 'ont' : 'a') + ' pas pu être gardé' + (n > 1 ? 's' : '') + '. Réessaie avec le réseau.'
          : '✅ Gardée sur cet appareil ' + date(d.le) + ' : ' + d.total + ' fichiers' + (d.poids ? ', ' + mo(d.poids) : '') + '.');
      } else if (d.type === 'erreur') {
        bouton.disabled = false;
        etiquette.textContent = '⚠️ La copie n’a pas pu se faire (' + d.message + '). Réessaie avec le réseau.';
      }
    };
    sw.postMessage({ type: 'garder', url: ICI, pages: liees }, [canal.port2]);
  }

  /* ── Le service worker : l'inscrire, puis lui demander d'où vient la page ─────────────────────────────────── */
  function demanderEtat() {
    var sw = navigator.serviceWorker && navigator.serviceWorker.controller;
    if (!sw) return Promise.resolve();
    return new Promise(function (ok) {
      var canal = new MessageChannel(), fini = false;
      canal.port1.onmessage = function (ev) {
        fini = true;
        var d = ev.data || {};
        etat.depuisCopie = !!d.depuisCopie; etat.copieDu = d.copieDu || null; etat.gardee = d.gardee || null;
        ok();
      };
      sw.postMessage({ type: 'etat', url: ICI }, [canal.port2]);
      setTimeout(function () { if (!fini) ok(); }, 1500);
    });
  }

  function demarrer() {
    poserBandeau();
    poserGarder();
    var suite = Promise.resolve();
    if (swOk) {
      navigator.serviceWorker.register(RACINE + 'sw.js').catch(function () { /* refusé (navigation privée…) : la page marche comme avant */ });
      suite = demanderEtat();
    }
    suite.then(function () {
      if (navigator.onLine === false) direSansReseau();
      else if (etat.depuisCopie) direCopieLente();
      majGarder();
    });
    window.addEventListener('offline', direSansReseau);
    window.addEventListener('online', direRevenu);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer);
  else demarrer();
})();
