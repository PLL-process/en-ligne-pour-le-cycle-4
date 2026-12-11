/* recherche.js — la recherche de l'index (audit Copilot du 11/12/2026, EPIC-01 « Recherche pédagogique globale »).
 *
 * Pascal, le 11/12/2026, sur le backlog de Copilot : « tout devra être fait ». Le 08/11/2026 déjà : « j'ai toujours du
 * mal à les retrouver ». L'index porte plus de 1 400 liens ; ce champ les retrouve par un mot, une notion, un code.
 *
 * Données (engendrées par _outils/make_index.py → _outils/catalogue/construire.py, jamais écrites à la main) :
 *   catalogue.js    window.CATALOGUE_CYCLE4 — une entrée par ressource de l'index (titre, niveau, codes, type,
 *                   description, intertitres, mots du lexique) ; chargé avec la page (balise <script src>) ;
 *   plein_texte.js  window.PLEIN_TEXTE_CYCLE4 — mot → ressources qui le contiennent ; chargé à la première frappe ;
 *   lexique.js      window.LEXIQUE_CYCLE4 — les définitions des lexiques de séquence ; chargé à la première frappe.
 * Des <script src> et non des fetch : la page marche en file:// et hors ligne (règle d'or n°384).
 *
 * Ce que l'élève tape :
 *   un mot ou le début d'un mot (« photo » trouve « photorésistance ») — les accents ne comptent pas ;
 *   un code : « 4e_C6.2 », « C6.2 », « C6 » ; un niveau : « 5e » ; un type : « QCM », « synthèse », « TP » ;
 *   plusieurs mots : chaque mot doit se trouver dans la ressource (titre, intertitres, description, lexique, texte).
 * Les filtres (niveau, compétence, type) s'ajoutent aux mots ; sans mot, ils listent ce qu'ils retiennent.
 *
 * Critère d'acceptation du backlog : réponse en moins de 100 ms. La durée de la dernière recherche est posée sur la
 * section (data-ms) ; le banc la mesure (_outils/catalogue/banc_catalogue.py).
 *
 * Le moteur est pur (window.RechercheCycle4) : le banc le joue sans navigateur, dans node.
 */
(function () {
  'use strict';

  /* ───────────────────────────── le moteur ───────────────────────────── */
  function norm(s) {
    return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
      .replace(/œ/g, 'oe').replace(/æ/g, 'ae').replace(/[’`]/g, "'");
  }

  var MOTS_VIDES = {};
  ('a au aux de des du d l la le les un une en et ou on y je tu il elle ils nous vous ce cet cette ces se sa son ses ' +
   'mon ma mes ton ta tes leur leurs qui que quoi dont par pour sur sous avec sans dans est sont c qu n ne pas plus')
    .split(' ').forEach(function (m) { MOTS_VIDES[m] = 1; });

  var GROUPES_TYPE = {
    sequence: ['Séquence', 'Séquence mutualisée'],
    qcm: ['QCM'],
    synthese: ['Synthèse élève', 'Synthèse professeur'],
    activite: ['Activité', 'Travaux pratiques', 'EPI'],
    evaluation: ['Évaluation'],
    entrainement: ['Entraînement']
  };
  var MOTS_TYPE = {
    qcm: 'qcm', quiz: 'qcm', questionnaire: 'qcm', questionnaires: 'qcm',
    sequence: 'sequence', sequences: 'sequence', cours: 'sequence',
    synthese: 'synthese', syntheses: 'synthese', resume: 'synthese', fiche: 'synthese',
    tp: 'activite', tps: 'activite', activite: 'activite', activites: 'activite', atelier: 'activite', ateliers: 'activite',
    evaluation: 'evaluation', evaluations: 'evaluation', controle: 'evaluation', interro: 'evaluation',
    entrainement: 'entrainement', entrainements: 'entrainement', revision: 'entrainement', revisions: 'entrainement'
  };
  var MOTS_NIVEAU = { '5e': '5e', '5eme': '5e', cinquieme: '5e', '4e': '4e', '4eme': '4e', quatrieme: '4e',
                      '3e': '3e', '3eme': '3e', troisieme: '3e' };
  var ORDRE_NIVEAU = { '5e': 0, '4e': 1, '3e': 2, '': 3 };

  function groupeDuType(nomType) {
    for (var g in GROUPES_TYPE) { if (GROUPES_TYPE[g].indexOf(nomType) !== -1) return g; }
    return 'autre';
  }

  /* Prépare le catalogue une fois : textes normalisés, vocabulaire des suggestions. */
  function preparer(cat) {
    var codes = cat.codes || {};
    var vocab = {};   // mot normalisé → { forme, n }
    function noterMots(texte) {
      (String(texte).match(/[A-Za-zÀ-ÿœæ0-9'’-]{4,}/g) || []).forEach(function (w) {
        w = w.replace(/^['’-]+|['’-]+$/g, '');
        if (w.length < 4) return;
        var k = norm(w);
        if (MOTS_VIDES[k]) return;
        var e = vocab[k] || (vocab[k] = { forme: w, n: 0, formes: {} });
        e.n++; e.formes[w] = (e.formes[w] || 0) + 1;
      });
    }
    cat.r.forEach(function (r, i) {
      r.i = i;
      r.type = cat.types[r.y];
      r.groupe = groupeDuType(r.type);
      r._t = norm(r.t);
      r._tl = r.t.toLowerCase();
      r._d = norm(r.d || '');
      r._h = (r.h || []).map(function (h) { return typeof h === 'string' ? [h, ''] : h; });
      r._hn = r._h.map(function (h) { return norm(h[0]); });
      r._hl = r._h.map(function (h) { return h[0].toLowerCase(); });
      r._m = (r.m || []).map(norm);
      r._c = (r.c || []).map(function (c) { return c.toLowerCase(); });
      r._comp = {};
      (r.c || []).forEach(function (c) { r._comp[c.split('_')[1].split('.')[0]] = 1; });
      r._f = norm((r.c || []).map(function (c) { return codes[c] || ''; }).join(' | '));
      noterMots(r.t); r._h.forEach(function (h) { noterMots(h[0]); }); (r.m || []).forEach(noterMots);
    });
    (cat.r || []).forEach(function (r) { (r.m || []).forEach(function (m) {
      if (m.indexOf(' ') !== -1) { var k = norm(m); var e = vocab[k] || (vocab[k] = { forme: m, n: 0, formes: {} }); e.n += 2; e.formes[m] = 9; }
    }); });
    Object.keys(vocab).forEach(function (k) {
      var e = vocab[k], best = e.forme, nb = -1;
      // la forme la plus fréquente ; à égalité, celle qui porte des accents (« énergie » plutôt que « energie »)
      Object.keys(e.formes).forEach(function (f) {
        var n = e.formes[f] + (f !== norm(f) ? 0.5 : 0) - (f[0] !== f[0].toLowerCase() ? 0.25 : 0);
        if (n > nb) { nb = n; best = f; }
      });
      e.forme = best;
    });
    cat._vocab = vocab;
    cat._vocabCles = Object.keys(vocab).sort();
    cat._pret = true;
    return cat;
  }

  /* Le plein texte : mot → rangs, décodés à la demande ; recherche par début de mot. */
  function preparerPleinTexte(pt) {
    if (!pt || pt._pret) return pt;
    pt._cles = Object.keys(pt.mots).sort();
    pt._cache = {};
    pt._pret = true;
    return pt;
  }
  function rangsDuMot(pt, w) {
    if (pt._cache[w]) return pt._cache[w];
    var s = pt.mots[w], out = [], prec = 0;
    if (s) s.split(',').forEach(function (h) { prec += parseInt(h, 16); out.push(prec); });
    pt._cache[w] = out;
    return out;
  }
  function borneInf(liste, prefixe) {
    var lo = 0, hi = liste.length;
    while (lo < hi) { var mid = (lo + hi) >> 1; if (liste[mid] < prefixe) lo = mid + 1; else hi = mid; }
    return lo;
  }
  /* Les ressources dont le texte contient un mot qui commence par `terme` (ou égal, pour un terme court). */
  function rangsPleinTexte(pt, terme) {
    var cle = 'p:' + terme;
    if (pt._cache[cle]) return pt._cache[cle];
    var set = {};
    if (terme.length < 4) {
      rangsDuMot(pt, terme).forEach(function (i) { set[i] = 1; });
    } else {
      var k = borneInf(pt._cles, terme), n = 0;
      while (k < pt._cles.length && pt._cles[k].indexOf(terme) === 0 && n < 400) {
        rangsDuMot(pt, pt._cles[k]).forEach(function (i) { set[i] = 1; });
        k++; n++;
      }
    }
    pt._cache[cle] = set;
    return set;
  }

  /* Lit la requête : mots, codes, niveau, type. */
  function analyser(q) {
    var brut = String(q || '').toLowerCase().replace(/[’`]/g, "'").replace(/[«»"()\[\]{}!?;:,/\\]+/g, ' ');
    var jetons = brut.split(/\s+/).filter(Boolean);
    var res = { termes: [], exacts: {}, codes: [], niveau: '', type: '', phrase: '' };
    var restants = [];
    jetons.forEach(function (orig) {
      orig = orig.replace(/^['-]+|['-.]+$/g, '');
      var j = norm(orig);
      if (!j) return;
      var m = j.match(/^(?:([345]e)_?)?c([1-9])(?:\.(\d{1,2}))?$/);
      if (m) { res.codes.push({ niveau: m[1] || '', comp: 'C' + m[2], sous: m[3] || '' }); return; }
      if (MOTS_NIVEAU[j]) { res.niveau = MOTS_NIVEAU[j]; return; }
      if (MOTS_TYPE[j]) { res.type = MOTS_TYPE[j]; return; }
      restants.push(j);
      /* « dé » : un mot court qui porte un accent se cherche tel quel — sans son accent, ce serait « de », qui est
         partout. */
      var exact = orig !== j && j.length <= 3;
      if (MOTS_VIDES[j] && !exact) return;
      if (j.length < 2 && !/\d/.test(j)) return;
      if (exact) res.exacts[res.termes.length] = orig;
      res.termes.push(j);
    });
    res.phrase = restants.join(' ');
    return res;
  }

  function codeConvient(r, c) {
    for (var k = 0; k < r.c.length; k++) {
      var code = r.c[k], niv = code.slice(0, 2), reste = code.slice(3);   // « 4e », « C6.2 »
      if (c.niveau && niv !== c.niveau) continue;
      if (c.sous ? reste === c.comp + '.' + c.sous : reste.split('.')[0] === c.comp) return true;
    }
    return false;
  }

  function contientMot(hay, terme) {
    var i = hay.indexOf(terme);
    if (i === -1) return 0;
    // début de mot : 2 ; milieu de mot : 1
    do {
      if (i === 0 || /[^a-z0-9]/.test(hay[i - 1])) return 2;
      i = hay.indexOf(terme, i + 1);
    } while (i !== -1);
    return 1;
  }

  function motEntier(hay, mot) {
    var i = hay.indexOf(mot);
    while (i !== -1) {
      var avant = i === 0 ? ' ' : hay[i - 1], apres = hay[i + mot.length] || ' ';
      if (!/[a-z0-9à-ÿœæ]/.test(avant) && !/[a-z0-9à-ÿœæ]/.test(apres)) return true;
      i = hay.indexOf(mot, i + 1);
    }
    return false;
  }

  /* La recherche : [{r, score, intertitres:[indices], parTexte}] triés. */
  function chercher(cat, pt, requete, filtres) {
    filtres = filtres || {};
    var a = analyser(requete);
    var niveau = filtres.niveau || a.niveau, comp = filtres.comp || '', type = filtres.type || a.type;
    var ptOk = pt && pt._pret && pt.cle === cat.cle;
    var phrase = a.phrase.indexOf(' ') !== -1 ? a.phrase : '';   // « pont en h » : la phrase compte, même si « en » et « h » seuls ne comptent pas
    var vide = !a.termes.length && !a.codes.length;
    if (vide && !niveau && !comp && !type) return { analyse: a, resultats: [] };
    var setsTexte = ptOk ? a.termes.map(function (t, k) { return a.exacts[k] ? {} : rangsPleinTexte(pt, t); }) : null;
    var out = [];
    for (var i = 0; i < cat.r.length; i++) {
      var r = cat.r[i];
      if (niveau && r.n !== niveau) continue;
      if (comp && !r._comp[comp]) continue;
      if (type && r.groupe !== type) continue;
      var okCodes = true;
      for (var c = 0; c < a.codes.length; c++) { if (!codeConvient(r, a.codes[c])) { okCodes = false; break; } }
      if (!okCodes) continue;
      var score = a.codes.length ? 6 : 0, inter = {}, parTexte = false, tout = true;
      for (var t = 0; t < a.termes.length; t++) {
        var terme = a.termes[t], s = 0, x, exact = a.exacts[t];
        if (exact) {
          if (motEntier(r._tl, exact)) s += 14;
          for (var he = 0; he < r._hl.length; he++) { if (motEntier(r._hl[he], exact)) { s += 4; inter[he] = 1; } }
          if (!s) { tout = false; break; }
          score += s;
          continue;
        }
        if ((x = contientMot(r._t, terme))) s += 6 + 4 * x;
        // les intertitres comptent, mais pas au nombre : la meilleure prise, puis 1 par intertitre de plus (3 au plus)
        var meilleur = 0, autres = 0;
        for (var h = 0; h < r._hn.length; h++) {
          if ((x = contientMot(r._hn[h], terme))) { if (x + 3 > meilleur) { autres += meilleur ? 1 : 0; meilleur = x + 3; } else autres++; inter[h] = 1; }
        }
        s += meilleur + Math.min(autres, 3);
        for (var m = 0; m < r._m.length; m++) { if (contientMot(r._m[m], terme) === 2) { s += 4; break; } }
        if ((x = contientMot(r._d, terme))) s += 1 + x;
        if ((x = contientMot(r._f, terme))) s += x;
        if (!s && setsTexte && setsTexte[t][r.i]) { s = 1; parTexte = true; }
        if (!s) { tout = false; break; }
        score += s;
      }
      if (!tout) continue;
      if (phrase) {
        if (r._t.indexOf(phrase) !== -1) score += 15;
        else if (r._hn.some(function (h) { return h.indexOf(phrase) !== -1; })) score += 8;
        else if (r._d.indexOf(phrase) !== -1) score += 4;
      }
      if (r.old) score -= 2;   // une ressource héritée (🛠) passe après sa remplaçante, à score égal
      out.push({ r: r, score: score, intertitres: Object.keys(inter).map(Number), parTexte: parTexte });
    }
    out.sort(function (x, y) {
      if (!vide && y.score !== x.score) return y.score - x.score;
      var n = ORDRE_NIVEAU[x.r.n] - ORDRE_NIVEAU[y.r.n];
      if (n) return n;
      var cx = x.r.c[0] || '~', cy = y.r.c[0] || '~';
      if (cx !== cy) return cx < cy ? -1 : 1;
      if (x.r.y !== y.r.y) return x.r.y - y.r.y;
      return x.r.i - y.r.i;
    });
    return { analyse: a, resultats: out };
  }

  /* Les mots proposés pour le dernier mot tapé. */
  function suggestions(cat, requete, max) {
    var jetons = norm(requete).split(/\s+/);
    var dernier = jetons[jetons.length - 1] || '';
    if (dernier.length < 2 || /^([345]e_?)?c\d/.test(dernier)) return [];
    var brut = String(requete).toLowerCase().split(/\s+/).pop();
    var accentue = brut !== dernier;   // « dé » : on ne propose que des mots qui commencent par « dé »
    var cles = cat._vocabCles, k = borneInf(cles, dernier), out = [];
    while (k < cles.length && cles[k].indexOf(dernier) === 0) {
      var e = cat._vocab[cles[k]];
      if (cles[k] !== dernier && (!accentue || e.forme.toLowerCase().indexOf(brut) === 0)) out.push(e);
      k++;
    }
    out.sort(function (x, y) { return y.n - x.n || (x.forme < y.forme ? -1 : 1); });
    return out.slice(0, max || 6).map(function (e) { return e.forme; });
  }

  /* Les définitions du lexique qui répondent à la requête (le mot entier, ou l'une de ses formes). */
  function definitions(lexique, requete, niveau) {
    if (!lexique) return [];
    var a = analyser(requete), cibles = {};
    // la phrase entière ; un mot seul seulement quand la requête n'en a qu'un (« tracer » n'est pas « Packet Tracer »)
    if (a.phrase) cibles[a.phrase] = 1;
    if (a.termes.length === 1 && a.termes[0].length >= 4) cibles[a.termes[0]] = 1;
    var out = [];
    for (var i = 0; i < lexique.length && out.length < 2; i++) {
      var e = lexique[i];
      if (e.f.some(function (f) { return cibles[f]; })) {
        // la définition du niveau choisi d'abord ; sinon celle du plus jeune niveau, la plus simple (5e, 4e, 3e)
        var defs = e.d.slice().sort(function (x, y) {
          return ((y[1] === niveau) - (x[1] === niveau)) || ((ORDRE_NIVEAU[x[1]] || 0) - (ORDRE_NIVEAU[y[1]] || 0));
        });
        out.push({ mot: e.m, definition: defs[0] && defs[0][0], lien: defs[0] && defs[0][2], autres: defs.length - 1 });
      }
    }
    return out;
  }

  /* Repère, dans un texte d'origine, les morceaux qui correspondent aux termes normalisés : [[début, fin], …]. */
  function morceaux(texte, termes) {
    var n = '', carte = [];
    for (var i = 0; i < texte.length; i++) {
      var c = norm(texte[i]);
      for (var k = 0; k < c.length; k++) { n += c[k]; carte.push(i); }
    }
    var zones = [];
    termes.forEach(function (t) {
      if (!t) return;
      var p = n.indexOf(t);
      while (p !== -1) {
        zones.push([carte[p], carte[p + t.length - 1] + 1]);
        p = n.indexOf(t, p + t.length);
      }
    });
    zones.sort(function (x, y) { return x[0] - y[0]; });
    var fus = [];
    zones.forEach(function (z) {
      if (fus.length && z[0] <= fus[fus.length - 1][1]) fus[fus.length - 1][1] = Math.max(fus[fus.length - 1][1], z[1]);
      else fus.push(z.slice());
    });
    return fus;
  }

  var moteur = { norm: norm, analyser: analyser, preparer: preparer, preparerPleinTexte: preparerPleinTexte,
                 chercher: chercher, suggestions: suggestions, definitions: definitions, morceaux: morceaux,
                 groupeDuType: groupeDuType };
  if (typeof window !== 'undefined') window.RechercheCycle4 = moteur;
  if (typeof module !== 'undefined' && module.exports) module.exports = moteur;
  if (typeof document === 'undefined') return;

  /* ───────────────────────────── l'interface ───────────────────────────── */
  function demarrer() {
    var section = document.getElementById('recherche');
    var cat = window.CATALOGUE_CYCLE4;
    if (!section || !cat || !cat.r) return;
    preparer(cat);
    var racine = section.getAttribute('data-racine') || './';
    var $ = function (id) { return document.getElementById(id); };
    var champ = $('rch-q'), selNiv = $('rch-niveau'), selComp = $('rch-comp'), selType = $('rch-type');
    var zoneRes = $('rch-res'), zoneStatut = $('rch-statut'), zoneDef = $('rch-def'), zoneSugg = $('rch-sugg');
    var btnPlus = $('rch-plus'), btnEffacer = $('rch-effacer');
    var PAS = 20, montres = PAS, derniers = null, minuterie = null, chargement = null;

    function chargerScript(nom, pret) {
      if (pret()) return Promise.resolve();
      return new Promise(function (ok) {
        var s = document.createElement('script');
        s.src = racine + '_ressources-communes/recherche/' + nom;
        s.onload = ok; s.onerror = ok;   // sans le fichier, la recherche marche sur les titres, intertitres et lexiques
        document.head.appendChild(s);
      });
    }
    function chargerSuite() {
      if (!chargement) {
        chargement = Promise.all([
          chargerScript('plein_texte.js', function () { return !!window.PLEIN_TEXTE_CYCLE4; }),
          chargerScript('lexique.js', function () { return !!window.LEXIQUE_CYCLE4; })
        ]).then(function () {
          if (window.PLEIN_TEXTE_CYCLE4) preparerPleinTexte(window.PLEIN_TEXTE_CYCLE4);
          section.setAttribute('data-plein-texte', window.PLEIN_TEXTE_CYCLE4 && window.PLEIN_TEXTE_CYCLE4.cle === cat.cle ? 'oui' : 'non');
          if (champ.value.trim() || selNiv.value || selComp.value || selType.value) lancer();
        });
      }
      return chargement;
    }

    function el(tag, cls, texte) {
      var e = document.createElement(tag);
      if (cls) e.className = cls;
      if (texte !== undefined) e.textContent = texte;
      return e;
    }
    function surligner(parent, texte, termes) {
      var z = morceaux(texte, termes), p = 0;
      z.forEach(function (m) {
        if (m[0] > p) parent.appendChild(document.createTextNode(texte.slice(p, m[0])));
        parent.appendChild(el('mark', '', texte.slice(m[0], m[1])));
        p = m[1];
      });
      if (p < texte.length) parent.appendChild(document.createTextNode(texte.slice(p)));
    }
    function adresse(res, codesDemandes) {
      var r = res.r, ancre = '';
      if (r.a) {
        for (var k = 0; k < r.c.length && !ancre; k++) {
          if (r.a[r.c[k]] && codesDemandes.some(function (c) { return codeConvient({ c: [r.c[k]] }, c); })) ancre = r.a[r.c[k]];
        }
      }
      return racine + r.u + (ancre ? '#' + ancre : '');
    }

    function afficher() {
      var d = derniers;
      zoneRes.textContent = '';
      if (!d) { btnPlus.hidden = true; return; }
      var termes = d.analyse.termes;
      d.resultats.slice(0, montres).forEach(function (res) {
        var r = res.r, li = el('li', 'rch-item');
        var a = el('a', 'rch-titre');
        a.href = adresse(res, d.analyse.codes);
        a.appendChild(el('span', 'rch-emoji', r.e + ' '));
        var t = el('span'); surligner(t, r.t, termes); a.appendChild(t);
        li.appendChild(a);
        var meta = el('div', 'rch-meta');
        if (r.n) meta.appendChild(el('span', 'rch-pill rch-n' + r.n[0], r.n));
        r.c.slice(0, 4).forEach(function (c) {
          var p = el('span', 'rch-pill rch-code', c);
          p.title = (cat.codes[c] || '');
          meta.appendChild(p);
        });
        if (r.c.length > 4) meta.appendChild(el('span', 'rch-pill rch-code', '+' + (r.c.length - 4)));
        meta.appendChild(el('span', 'rch-type', r.type + (r.old ? ' · 🛠 ancienne version' : '')));
        li.appendChild(meta);
        var extrait = null;
        if (res.intertitres.length) {
          extrait = el('p', 'rch-extrait');
          res.intertitres.slice(0, 2).forEach(function (h, k) {
            if (k) extrait.appendChild(document.createTextNode(' · '));
            surligner(extrait, r._h[h][0], termes);
          });
        } else if (termes.length && r.d && morceaux(r.d, termes).length) {
          extrait = el('p', 'rch-extrait');
          surligner(extrait, r.d.length > 220 ? r.d.slice(0, 217) + '…' : r.d, termes);
        } else if (res.parTexte) {
          extrait = el('p', 'rch-extrait rch-discret', 'Le mot se trouve dans le texte de la page.');
        }
        if (extrait) li.appendChild(extrait);
        zoneRes.appendChild(li);
      });
      btnPlus.hidden = d.resultats.length <= montres;
      if (!btnPlus.hidden) btnPlus.textContent = 'Voir ' + Math.min(PAS, d.resultats.length - montres) + ' résultats de plus';
    }

    function afficherDefinitions(defs) {
      zoneDef.textContent = '';
      defs.forEach(function (d) {
        var c = el('div', 'rch-carte-def');
        var h = el('p', 'rch-def-mot'); h.appendChild(el('span', '', '📖 ')); h.appendChild(el('strong', '', d.mot));
        c.appendChild(h);
        c.appendChild(el('p', 'rch-def-texte', d.definition || ''));
        if (d.lien) {
          var a = el('a', '', 'Le lire dans le lexique de la séquence');
          a.href = racine + d.lien;
          var p = el('p', 'rch-def-lien'); p.appendChild(a);
          if (d.autres > 0) p.appendChild(document.createTextNode(' · défini aussi dans ' + d.autres + ' autre' + (d.autres > 1 ? 's' : '') + ' lexique' + (d.autres > 1 ? 's' : '')));
          c.appendChild(p);
        }
        zoneDef.appendChild(c);
      });
    }

    function afficherSuggestions(liste) {
      zoneSugg.textContent = '';
      if (!liste.length) return;
      zoneSugg.appendChild(el('span', 'rch-sugg-titre', 'Tu cherches peut-être : '));
      liste.forEach(function (mot) {
        var b = el('button', 'rch-sugg-mot', mot);
        b.type = 'button';
        b.addEventListener('click', function () {
          var v = champ.value.replace(/\S*$/, '');
          champ.value = v + mot + ' ';
          champ.focus();
          lancer();
        });
        zoneSugg.appendChild(b);
      });
    }

    function memoriserAdresse() {
      try {
        var u = new URL(location.href), p = u.searchParams;
        [['q', champ.value.trim()], ['niveau', selNiv.value], ['comp', selComp.value], ['type', selType.value]]
          .forEach(function (kv) { if (kv[1]) p.set(kv[0], kv[1]); else p.delete(kv[0]); });
        history.replaceState(null, '', u.pathname + (p.toString() ? '?' + p.toString() : '') + u.hash);
      } catch (e) { /* file:// ou navigateur ancien : l'adresse ne bouge pas, la recherche marche */ }
    }

    function lancer() {
      var q = champ.value, t0 = performance.now();
      var filtres = { niveau: selNiv.value, comp: selComp.value, type: selType.value };
      derniers = chercher(cat, window.PLEIN_TEXTE_CYCLE4 && window.PLEIN_TEXTE_CYCLE4._pret ? window.PLEIN_TEXTE_CYCLE4 : null, q, filtres);
      var ms = performance.now() - t0;
      section.setAttribute('data-ms', ms.toFixed(1));
      montres = PAS;
      btnEffacer.hidden = !q;
      var n = derniers.resultats.length, actif = q.trim() || filtres.niveau || filtres.comp || filtres.type;
      if (!actif) zoneStatut.textContent = '';
      else if (!n) zoneStatut.textContent = 'Aucune ressource ne correspond' + (q.trim() ? ' à « ' + q.trim() + ' »' : '') +
        '. Essaie un mot plus court, un autre mot, ou retire un filtre.';
      else zoneStatut.textContent = n + (n > 1 ? ' ressources trouvées' : ' ressource trouvée') +
        (q.trim() ? ' pour « ' + q.trim() + ' »' : '') + (n > PAS ? ' — les ' + PAS + ' premières :' : ' :');
      afficher();
      afficherDefinitions(definitions(window.LEXIQUE_CYCLE4, q, filtres.niveau));
      afficherSuggestions(suggestions(cat, q, 6));
      clearTimeout(minuterie);
      minuterie = setTimeout(memoriserAdresse, 500);
    }

    champ.addEventListener('focus', chargerSuite);
    champ.addEventListener('input', function () { chargerSuite(); lancer(); });
    champ.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { champ.value = ''; lancer(); }
      else if (e.key === 'ArrowDown') { var a = zoneRes.querySelector('a'); if (a) { e.preventDefault(); a.focus(); } }
      else if (e.key === 'Enter') { e.preventDefault(); var b = zoneRes.querySelector('a'); if (b && derniers && derniers.resultats.length === 1) b.click(); }
    });
    [selNiv, selComp, selType].forEach(function (s) { s.addEventListener('change', function () { chargerSuite(); lancer(); }); });
    btnPlus.addEventListener('click', function () {
      var premierNouveau = montres;
      montres += PAS; afficher();
      var a = zoneRes.children[premierNouveau] && zoneRes.children[premierNouveau].querySelector('a');
      if (a) a.focus();
    });
    btnEffacer.addEventListener('click', function () { champ.value = ''; champ.focus(); lancer(); });

    // l'adresse peut porter une recherche (« index.html?q=pieuvre&niveau=5e ») : on la rejoue
    try {
      var p = new URL(location.href).searchParams;
      if (p.get('q')) champ.value = p.get('q');
      if (p.get('niveau')) selNiv.value = p.get('niveau');
      if (p.get('comp')) selComp.value = p.get('comp');
      if (p.get('type')) selType.value = p.get('type');
      if (champ.value || selNiv.value || selComp.value || selType.value) { lancer(); chargerSuite(); }
    } catch (e) { /* rien */ }
    section.setAttribute('data-pret', 'oui');
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer);
  else demarrer();
})();
