/* Mode mission v1 — un exercice à la fois (décision de Pascal du 11/11/2026).
   Source unique : _outils/mode_mission/ (poser.py). Ne pas le modifier dans la page.

   Ce script n'invente aucun exercice : il montre ceux de la page, un écran à la fois, et habille les grilles de
   boutons radio en étiquettes à placer. Les réponses attendues sont lues dans la page elle-même (ses vérifications,
   ou `data-bonne`) ; la sauvegarde, les verrous et la validation des activités restent ceux de la page. */
(function(){
"use strict";
/* posé une seule fois. Un attribut, pas une variable `window.__…` : le contrôle des verrous (n°226) lit ces
   variables comme des expériences enregistrées, et le mode mission n'en est pas une. */
if (document.documentElement.hasAttribute("data-mode-mission")) return; document.documentElement.setAttribute("data-mode-mission", "v1");
/* La clé de la mission : le dossier ET le nom de la page (26/11/2026). Le nom seul ne suffit plus depuis que les panneaux
   portent le mode : quatre « atelier_bete_a_cornes.html », trois « tp_3e_boitier_etanche.html » (deux panneaux et le
   vrai TP) partageaient une clé — l'un effaçait les étoiles de l'autre, ou l'ouvrait sur son dernier écran. L'ancienne
   clé (le nom seul) est reprise une fois, à la première ouverture : l'élève garde ses étoiles. */
var _chemin = decodeURIComponent(location.pathname).split("/"), FICHIER = _chemin.pop() || "page", DOSSIER = _chemin.pop() || "";
var D = document, CLE = "mission:" + (DOSSIER ? DOSSIER + "/" : "") + FICHIER, CLE_AVANT = "mission:" + FICHIER;
var M, actif = false, parPanneau = {}, panneau = null, ecrans = [], k = 0, sel = null, glisse = false, cles = null, g = null, construit = false;
var ET = '<svg class="ms-et{on}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.5 6.1 20.6l1.2-6.5L2.5 9.5l6.6-.9z"/></svg>';
var COCHE = '<svg class="ms-coche" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
function $(s, r){ return (r || D).querySelector(s); }
function $$(s, r){ return [].slice.call((r || D).querySelectorAll(s)); }
function el(t, c, h){ var e = D.createElement(t); if (c) e.className = c; if (h) e.innerHTML = h; return e; }
function esc(t){ return String(t).replace(/[&<>"]/g, function(c){ return { "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;" }[c]; }); }
function net(t){ return String(t || "").replace(/\s+/g, " ").trim(); }
/* Allumé d'emblée (décision de Pascal du 14/11/2026 : « le mode mission est, pour toutes les séquences, déclenché
   d'emblée ») : à sa première visite, l'élève arrive en mission ; s'il choisit « 📄 Page complète », la page s'en souvient
   (dans ce navigateur) ; « Effacer ma sauvegarde » le remet en mission. Un navigateur piloté par un robot de test
   (`navigator.webdriver`) ouvre la page complète, comme avant : les bancs et les contrôles mesurent la page qui défile,
   et ceux du mode (banc_generique, banc_mission, banc_defaut) l'allument eux-mêmes. */
var DEFAUT = !(navigator && navigator.webdriver);
/* Mission forcée (Pascal, 20/12/2026 : « pour ce TP ainsi que les autres, il faudrait voir une question par page en mode
   mission forcé ») : une page qui porte <meta name="mode-mission" content="force"> s'ouvre toujours en mission, sans
   bouton « 📄 Page complète », et chacune de ses étapes (`ol.etapes > li`) fait son propre écran. Un navigateur de test
   garde son ouverture habituelle (page complète) et son bouton de retour : les bancs allument le mode eux-mêmes, et
   comparent ensuite la page complète. */
var FORCE = !!document.querySelector('meta[name="mode-mission"][content~="force"]');
/* Les séquences s'ouvrent toujours en mission (Pascal, 20/12/2026 : « Toutes les séquences doivent aussi s'ouvrir en mode
   mission »). « 📄 Page complète » y reste, pour la visite en cours : la page ne s'en souvient plus au rechargement. */
var OUVRIR = FORCE || /^sequence[-_]/i.test(decodeURIComponent(location.pathname).split("/").pop() || "");
/* Le bouton de la page qui efface TOUTE sa sauvegarde (règle d'or n°322 ; les mêmes identifiants que
   controle_sauvegarde_locale.py et banc_effacement.mjs). Deux usages :
   · une page qui n'en a pas n'enregistre rien d'elle-même (un TP, une activité : ses champs se vident au
     rechargement). Le mode n'y retient pas plus qu'elle — `garde` : les étoiles et les réussites vivent le temps de
     la page ; l'écran où l'on en est, le temps de l'onglet (un rechargement par mégarde ne renvoie pas au début) ;
     seul le choix d'affichage (mission ou page complète) reste dans le navigateur, comme une préférence. Rien de ce
     qu'a fait un élève n'attend le suivant ;
   · une page qui en a un efface parfois d'autres clés que celle que ce script sait lire (le kit des ateliers : une
     clé par exercice). Le geste est alors reconnu à son bouton : une clé retirée juste après un appui sur lui. */
var SIEN = "#btnReset, #btnEffacer, #btn-effacer, #clear", garde = true, appui = 0;
document.addEventListener("click", function(ev){ if (ev.target && ev.target.closest && ev.target.closest(SIEN)) appui = Date.now(); }, true);
try {
  var _rm = Storage.prototype.removeItem, _vide = Storage.prototype.clear, marque = function(){ try { sessionStorage.setItem("mission:efface", "1"); } catch (e) {} };
  /* La clé de sauvegarde de la page : un `const KEY` (« seq_… ») au premier niveau d'un script se voit d'ici ; dans près
     d'une séquence sur deux elle vit dans une fonction — on la lit alors dans le source (KEY, cle ou CLE, de valeur
     « seq_… »). Sans cela, « Effacer ma sauvegarde » laissait les étoiles de l'élève précédent sur 27 des 60 séquences
     (règle d'or n°322, point 4 ; banc_effacement.mjs, 20/11/2026). */
  var _cles = null, estCleDeLaPage = function(k){
    try { if (typeof KEY === "string" && k === KEY) return true; } catch (e) {}
    if (!_cles || document.readyState === "loading"){
      _cles = [];
      try { var motif = /(?:const|let|var)\s+(?:KEY|cle|CLE)\s*=\s*"(seq_[^"]+)"/g, sc = document.scripts, m;
        for (var i = 0; i < sc.length; i++){ if (sc[i].src || /json/.test(sc[i].type || "")) continue; var tx = sc[i].textContent; motif.lastIndex = 0; while ((m = motif.exec(tx))) _cles.push(m[1]); } } catch (e) {}
    }
    return _cles.indexOf(String(k)) !== -1;
  };
  Storage.prototype.removeItem = function(k){ if (this === window.localStorage && String(k) !== CLE && (estCleDeLaPage(k) || Date.now() - appui < 1500)) marque(); return _rm.apply(this, arguments); };
  Storage.prototype.clear = function(){ if (this === window.localStorage) marque(); return _vide.apply(this, arguments); };
} catch (e) {}
function lire(){
  var brut = null;
  try { brut = localStorage.getItem(CLE); if (brut === null && CLE_AVANT !== CLE && (brut = localStorage.getItem(CLE_AVANT)) !== null){ localStorage.setItem(CLE, brut); localStorage.removeItem(CLE_AVANT); } } catch (e) {}
  try { M = JSON.parse(brut || "null"); } catch (e) { M = null; } if (!M || M.v !== 1) M = { v:1, on:DEFAUT, k:{}, essais:{}, etoiles:{}, fait:{} };
  /* une mémoire réduite au choix d'affichage (celle d'une page sans bouton d'effacement) se complète : lue telle quelle,
     elle arrêtait le mode au premier écran (« M.k » absent) */
  ["k", "essais", "etoiles", "fait", "erreurs", "loin", "vus"].forEach(function(c){ if (!M[c] || typeof M[c] !== "object") M[c] = {}; });
  if (!garde){ var t = null; try { t = JSON.parse(sessionStorage.getItem(CLE) || "null"); } catch (e) {}
    M = { v:1, on:M.on, k:(t && t.k) || {}, essais:{}, erreurs:{}, etoiles:{}, fait:{}, loin:(t && t.loin) || {}, vus:(t && t.vus) || {} }; if (t && t.ici) M.ici = t.ici; }
  /* `vus` : les écrans réellement ouverts, par séance (04/12/2026). Une mémoire d'avant ne les a pas : on y tient pour
     ouverts tous les écrans jusqu'au plus loin atteint, comme la barre les montrait — rien ne s'éteint chez l'élève. */
  Object.keys(M.loin).forEach(function(p){ if (!M.vus[p]){ var o = {}; for (var i = 0; i < M.loin[p]; i++) o[i] = 1; M.vus[p] = o; } }); }
/* `vu` : la page a déjà enregistré quelque chose depuis que la mission tient ses comptes. Sa sauvegarde disparue ensuite,
   c'est « Effacer ma sauvegarde » : on le distingue ainsi d'une page où l'élève n'a encore rien enregistré. */
function ecrire(){ try { if (typeof KEY === "string" && localStorage.getItem(KEY) !== null) M.vu = true; localStorage.setItem(CLE, JSON.stringify(garde ? M : { v:1, on:M.on }));
  if (!garde) sessionStorage.setItem(CLE, JSON.stringify({ k:M.k, loin:M.loin, vus:M.vus, ici:M.ici })); } catch (e) {} }
function etoiles(n){ var s = ""; for (var i = 1; i <= 3; i++) s += ET.replace("{on}", i <= n ? " on" : ""); return '<span class="ms-etoiles" role="img" aria-label="' + n + " étoile" + (n > 1 ? "s" : "") + ' sur 3">' + s + "</span>"; }
/* prévenir la page qu'une réponse a changé, comme le ferait un appui : l'événement part du bouton radio coché (c'est
   lui que certaines pages écoutent pour sauvegarder), ou du groupe quand plus rien n'est coché */
function saisie(f){ var x = (f.tagName === "FIELDSET" && $("input[type=radio]:checked", f)) || f; x.dispatchEvent(new Event("input", { bubbles:true })); x.dispatchEvent(new Event("change", { bubbles:true })); }

/* Les séances : des panneaux. Trois écritures dans le dépôt :
     gabarit commun   .seance-tab[data-panel]     →  .seance-panel.active      cartes : section.card
     Book Train       [role=tab][aria-controls]   →  section.panneau.actif     cartes : div.carte
     page sans onglets (une grande étape d'une séquence découpée) : des `.seance-bloc` à la suite, tous visibles —
       ici c'est le mode qui n'en montre qu'un à la fois (`.ms-ici`), et qui mène de l'un à l'autre
   Depuis le 25/11/2026 (demande de Pascal : « que le mode mission soit pour tous les documents élèves ») :
     ateliers et cahiers des représentations : les mêmes onglets ARIA que Book Train, mais le panneau ouvert est
       celui qui n'est pas `hidden` (leur moteur, `kit.js`, ne pose pas de classe) ;
     page à cartes, sans séances (TP, activité, atelier d'une seule page) : son conteneur est l'unique panneau, et
       chacun de ses blocs (section, carte, palier) fait un écran ; ce qui précède un bloc l'accompagne. */
var G = null, CARTE = "section.card, div.carte";
var BLOC = "section, article, .card, .carte";
/* un bloc de la page : une section, une carte — ou un <div> qui s'ouvre sur son propre titre (« 📋 Ma trace Pix ») */
function estBloc(c){ return c.matches(BLOC) || (c.tagName === "DIV" && !!c.firstElementChild && c.firstElementChild.matches("h2, h3")); }
function conteneur(){
  /* le bloc qui range les cartes de la page : parmi <main>, .page, .wrap, .container, celui qui en porte le plus
     en enfants directs ; il en faut au moins trois, sinon la page n'a rien à découper */
  var meilleur = null, n = 2;
  $$("main, .page, .wrap, .container, #contenu").forEach(function(c){
    var k = enfants(c).filter(function(x){ return estBloc(x) && rendu(x); }).length;
    if (k > n){ meilleur = c; n = k; }
  });
  /* Depuis le 26/11/2026 (Pascal : « tout doit être en mode mission ») : une page courte — un panneau qui renvoie à
     l'atelier ou au TP, une page d'une ou deux cartes — se joue aussi, une carte par écran. Les pages qui en ont trois
     ou plus sont découpées comme avant. */
  if (!meilleur){ var m = 0; $$("main, .page, .wrap, .container, #contenu").forEach(function(c){
    var k = enfants(c).filter(function(x){ return estBloc(x) && rendu(x); }).length;
    if (k > m){ meilleur = c; m = k; }
  }); }
  return meilleur;
}
/* ═══ Les documents à lire : synthèses élève et lexiques (demande de Pascal du 26/11/2026 : « tout doit être en mode
       mission » ; ils avaient, depuis le 25/11, leur propre « mode lecture », retiré ce jour-là) ═══
   Une page qui se lit se découpe en PARTIES, comme le faisait le mode lecture : une carte de la page (section,
   article, .card, .carte, .bloc, .box), un bloc qui s'ouvre sur son titre, ou — dans une page écrite à plat — un titre
   h2 et ce qui le suit jusqu'au titre suivant. Ce qui précède la première partie (la question de la page, sa barre
   d'outils, le sous-titre posé avant le conteneur) se lit au premier écran seulement (`ms-entete`) ; le titre et la
   navigation restent. Ce qui suit une partie sans en être une (une note, le pied de page) l'accompagne. Une adresse
   « lexique.html#seance-s2 » (le renvoi d'une séquence à son lexique) ouvre l'écran de l'ancre. */
var LIRE = /^(synthese|lexique|carte_des_representations)/i.test(FICHIER);
var PARTIE_LUE = "section, article, .card, .carte, .bloc, .box";
function estPartieLue(c){ return c.matches(PARTIE_LUE) || (c.tagName === "DIV" && !!c.firstElementChild && c.firstElementChild.matches("h2, h3")); }
function ouvreLue(c){ return estPartieLue(c) || c.tagName === "H2"; }
function conteneurLu(){
  var meilleur = null, n = 0;
  $$("main, .page, .wrap, .container, body").forEach(function(c){ var k = enfants(c).filter(ouvreLue).length; if (k > n){ n = k; meilleur = c; } });
  return meilleur;
}
function titreLu(noeuds){
  for (var i = 0; i < noeuds.length; i++){
    var n = noeuds[i], h = n.matches("h2, h3") ? n : $("h2, h3", n);
    if (h){ var c = h.cloneNode(true); /* sans le compte de notions, « ↑ La carte », la pastille du niveau */ $$(".compte, .retour-carte, .niv, small", c).forEach(function(x){ x.remove(); }); if (net(c.textContent)) return net(c.textContent); }
    if (n.getAttribute("aria-label")) return net(n.getAttribute("aria-label"));
  }
  return "";
}
function decouperLu(C){
  var cur = null, o = [], sousTitre = false;
  enfants(C).forEach(function(c){
    if (c.classList.contains("ms-seul") || c.classList.contains("ms-invite")) return;
    if (c.tagName === "H2"){ cur = { t:"carte", n:[c] }; o.push(cur); sousTitre = true; }
    else if (estPartieLue(c) && !sousTitre){ cur = { t:"carte", n:[c] }; o.push(cur); }
    else if (cur) cur.n.push(c);
    else if (c.tagName !== "H1" && c.tagName !== "NAV") c.classList.add("ms-entete");
  });
  if (C !== D.body) for (var x = C.previousElementSibling; x; x = x.previousElementSibling){
    if (/^(H1|NAV|SCRIPT|STYLE|TEMPLATE|LINK|NOSCRIPT|HEADER)$/.test(x.tagName) || x.id === "navharm" || x.classList.contains("ms-seul") || x.classList.contains("ms-invite")) continue;
    x.classList.add("ms-entete");
  }
  o.forEach(function(e, i){ e.titre = titreLu(e.n) || "Partie " + (i + 1); });
  if (o.length) o[0].ouverture = true;
  return o;
}
function gabaritLu(){
  var L = conteneurLu(), parts = L ? decouperLu(L) : [];
  /* un document sans partie (un lexique en un seul tableau, une figure) : tout ce que porte sa zone principale fait un écran */
  if (!parts.length){
    L = $("main") || D.body;
    var tout = enfants(L).filter(function(c){ return !/^(H1|NAV|HEADER|FOOTER)$/.test(c.tagName) && c.id !== "navharm" && !c.classList.contains("evitement") && !c.classList.contains("ms-seul") && !c.classList.contains("ms-invite"); });
    if (tout.length) parts = [{ t:"carte", n:tout, titre:nomPage() || "La page", ouverture:true }];
  }
  if (!parts.length) return null;
  L.classList.add("ms-page"); if (!L.id) L.id = "ms-page";
  return { panneau:".ms-page", onglet:null, actif:"ms-ici", page:true, lecture:true, parts:parts };
}
function gabarit(){
  if (LIRE){ var gl = gabaritLu(); if (gl) return gl; }
  if ($(".seance-panel") && $(".seance-tab")) return { panneau:".seance-panel", onglet:".seance-tab", actif:"active", attr:"data-panel", de:function(o){ return o.dataset.panel; } };
  if ($("section.panneau[role=tabpanel]") && $("[role=tablist] [role=tab][aria-controls]")) return { panneau:"section.panneau[role=tabpanel]", onglet:"[role=tablist] [role=tab][aria-controls]", actif:$("section.panneau[role=tabpanel].actif") ? "actif" : null, kit:!$("section.panneau[role=tabpanel].actif") && !!$("#donnees-page"), attr:"aria-controls", de:function(o){ return o.getAttribute("aria-controls"); } };
  if ($(".seance-bloc[id]")) return { panneau:".seance-bloc[id]", onglet:null, actif:"ms-ici" };
  /* un TP à phases (`tp_algorigrammes_domotique`, dispensé jusqu'au 26/11/2026 — Pascal : « tout doit être en mode
     mission ») : ses phases `section.phase` sont ses séances, ses boutons « 0 · Symboles »… (`aria-controls`) ses onglets ; la phase
     cachée porte la classe `hidden`. Ses cartes hors des phases (« Avant de commencer », l'identification, le Bonus)
     vont à la phase qui les précède, ou à la première. */
  if ($("section.phase[id]") && $(".phase-menu button[aria-controls]")) return { panneau:"section.phase[id]", onglet:".phase-menu button[aria-controls]", actif:null, cache:"hidden", phases:true, attr:"aria-controls", de:function(o){ return o.getAttribute("aria-controls"); } };
  var c = conteneur();
  if (c){ c.classList.add("ms-page"); if (!c.id) c.id = "ms-page"; return { panneau:".ms-page", onglet:null, actif:"ms-ici", page:true }; }
  /* aucun gabarit d'exercices (une figure interactive « pièce par pièce », 26/11/2026 — Pascal : « tout doit être en
     mode mission ») : la page se lit comme un document, par parties, ou d'un seul écran */
  return gabaritLu();
}
/* le panneau ouvert : celui qui porte la classe du gabarit ; sans classe, celui que la page ne cache pas (`hidden`) */
function selActif(){ return G.actif ? G.panneau + "." + G.actif : G.cache ? G.panneau + ":not(." + G.cache + ")" : G.panneau + ":not([hidden])"; }
function panneauActif(){ return $(selActif()); }
function ongletActif(){ var P = panneauActif(); return P && G.onglet ? $$(G.onglet).filter(function(o){ return G.de(o) === P.id; })[0] || null : null; }
function nomOnglet(o){ for (var i = 0; i < o.childNodes.length; i++){ var n = o.childNodes[i]; if (n.nodeName !== "SMALL" && net(n.textContent)) return net(n.textContent); } return net(o.textContent); }
function nomSeance(){ var o = ongletActif(); if (o) return nomOnglet(o); var m = panneau && /^seance-(\d+)$/.exec(panneau.id); return m ? "Séance " + m[1] : ""; }
function nomPage(){ var h = $("h1"); return h ? net(h.textContent) : ""; }
/* la séance d'avant (-1) ou d'après (+1) : son identifiant, ou null ; et l'ouvrir */
function voisine(d){
  if (G.onglet){ var o = $$(G.onglet), i = o.indexOf(ongletActif()); return i < 0 || !o[i + d] ? null : G.de(o[i + d]); }
  var P = $$(G.panneau), j = P.indexOf(panneauActif()); return j < 0 || !P[j + d] ? null : P[j + d].id;
}
function ouvrir(id){
  if (G.onglet){ var o = $$(G.onglet).filter(function(x){ return G.de(x) === id; })[0]; if (o) o.click(); return; }
  $$(G.panneau).forEach(function(P){ P.classList.toggle(G.actif, P.id === id); }); M.ici = id; synchroniser();
}

/* Les réponses attendues, lues dans les vérifications de la page. Cinq écritures :
     const att = {id:"texte", …}  (ou `attendu`, ou `ATTENDUS = {1:{id:"texte"}, 2:{…}}`, une table par activité)
     $("id").value === "texte"      $("id").value.startsWith("début")      sv("id", "texte")  (l'ancien gabarit)
     <fieldset data-bonne="texte">                    (la réponse écrite sur la question elle-même : Book Train)
   Une réponse n'est retenue que si elle désigne UNE proposition du champ, et une seule : au moindre doute (deux
   textes pour la même question, un début commun à deux propositions), l'écran ne se vérifie pas ici — la page le
   vérifie toujours. Le banc générique rejoue chaque réponse retenue contre la vérification de la page. */
function candidats(){
  if (cles) return cles; cles = {};
  function note(id, sorte, v){ (cles[id] || (cles[id] = [])).push([sorte, v.replace(/\\(["'])/g, "$1")]); }
  var table = /const (?:att|ATT)\w*\s*=\s*\{([\s\S]*?)\};/g, paire = /(\w+)\s*:\s*"((?:[^"\\]|\\.)*)"/g,
      egal = /\(\s*["'](\w+)["']\s*\)\.value\s*===?\s*(["'])((?:(?!\2)[^\\]|\\.)*)\2/g,
      debut = /\(\s*["'](\w+)["']\s*\)\.value\.(?:startsWith\(\s*(["'])((?:(?!\2)[^\\]|\\.)*)\2\s*\)|indexOf\(\s*(["'])((?:(?!\4)[^\\]|\\.)*)\4\s*\)\s*===?\s*0)/g,
      svf = /\bsv\(\s*(["'])(\w+)\1\s*,\s*(["'])((?:(?!\3)[^\\]|\\.)*)\3\s*\)/g;
  $$("script:not([src])").forEach(function(sc){
    var t = sc.textContent, m, q; if (t.indexOf("data-mode-mission") >= 0) return;
    table.lastIndex = 0; while ((m = table.exec(t))){ paire.lastIndex = 0; while ((q = paire.exec(m[1]))) note(q[1], "=", q[2]); }
    egal.lastIndex = 0; while ((m = egal.exec(t))) note(m[1], "=", m[3]);
    debut.lastIndex = 0; while ((m = debut.exec(t))) note(m[1], "^", m[3] !== undefined ? m[3] : m[5]);
    svf.lastIndex = 0; while ((m = svf.exec(t))) note(m[2], "=", m[4]);
  });
  return cles;
}
/* Sixième écriture (25/11/2026) : les ateliers des représentations rangent leurs attendus dans
   le script JSON d'identifiant « donnees-page », par NOM de champ : `choix` {name, bonne, retours},
   `classer` {items:[{name, bonne, indice}]}, `menus` et `tableau` {cases:[{name, bonne, indice, retours}]}.
   Seules ces réponses uniques sont lues ; un texte, des cases à cocher, un croquis restent vérifiés par la page. */
var _noms = null;
function parNom(){
  if (_noms) return _noms; _noms = {};
  var sc = D.getElementById("donnees-page"), d = null;
  try { d = sc ? JSON.parse(sc.textContent) : null; } catch (e) { d = null; }
  var ex = (d && d.exercices) || {};
  function note(x){ if (x && x.name && typeof x.bonne === "string") _noms[x.name] = { bonne:x.bonne, retours:x.retours || {}, indice:x.indice || "" }; }
  Object.keys(ex).forEach(function(id){ (ex[id].widgets || []).forEach(function(w){
    if (w.type === "choix") note(w);
    else if (w.type === "classer") (w.items || []).forEach(note);
    else if (w.type === "menus" || w.type === "tableau") (w.cases || []).forEach(note);
  }); });
  return _noms;
}
function nomDe(f){ if (f.tagName === "SELECT") return f.name || ""; var r = $("input[type=radio]", f); return r ? r.name : ""; }
/* Un champ à réponse unique : un groupe de boutons radio, ou une liste déroulante qui pose une question (les pages
   pas encore révisées). Une liste d'interface (`data-interface`) n'est pas une question. */
var CHAMP = "fieldset.qcm-groupe, select[id]:not([data-interface])";
function estChamp(c){ return c.matches(CHAMP); }
function valeurs(f){ return f.tagName === "SELECT" ? [].slice.call(f.options).map(function(o){ return o.value; }).filter(Boolean) : $$("input[type=radio]", f).map(function(x){ return x.value; }); }
function lireV(f){ if (f.tagName === "SELECT") return f.value; var c = $("input[type=radio]:checked", f); return c ? c.value : ""; }
function ecrireV(f, v){ if (f.tagName === "SELECT"){ f.value = v || ""; return; } $$("input[type=radio]", f).forEach(function(r){ r.checked = (v != null && r.value === v); }); }
function intitule(f){ var l = f.tagName === "SELECT" ? (f.id && $('label[for="' + f.id + '"]')) || f.closest("label") : $("legend", f); return net(l ? l.textContent : f.getAttribute("aria-label") || "Cette question").replace(/\s*[:…]\s*$/, ""); }
function cle(f){
  if (f._msCle !== undefined) return f._msCle === null ? undefined : f._msCle;
  var c = (candidats()[f.id] || []).slice(), r = null;
  if (f.hasAttribute("data-bonne")) c.push(["=", f.getAttribute("data-bonne")]);
  var pn = G.kit ? parNom()[nomDe(f)] : null; if (pn && !c.length) c.push(["=", pn.bonne]);
  if (c.length && estChamp(f) && !f.classList.contains("positionnement")){
    var vals = valeurs(f), bons = [];
    c.forEach(function(x){
      var ok = vals.filter(function(v){ return x[0] === "=" ? v === x[1] : v.indexOf(x[1]) === 0; });
      if (x[0] === "=" && !ok.length) return;                       // un texte qui n'est pas une proposition : il parle d'autre chose
      if (ok.length !== 1) bons.push(null); else if (bons.indexOf(ok[0]) < 0) bons.push(ok[0]);
    });
    if (bons.length === 1 && bons[0] !== null) r = bons[0];
  }
  f._msCle = r; return r === null ? undefined : r;
}

/* ═══ Les écrans d'une séance : la séance, puis pour chaque activité l'atelier, le départ, une question par écran,
       « je retiens » ; puis chaque autre carte ═══
   Une ACTIVITÉ est le bloc qui porte un exercice et sa vérification. Trois formes dans le dépôt :
     · `.activite` (gabarit commun) : une ou plusieurs zones `.exo`, la vérification dans la zone ou après les aides ;
     · une carte qui EST l'activité (thèmes 1 et 3) : sa zone `.exo` porte la vérification, ou la carte la porte ;
     · `.act` (ancien gabarit) : consigne, questions, aides et vérification à la suite, sans zone.
   Sans zone marquée, la zone est ce qui va de la première question à la première aide ou à la vérification. */
function titreDe(n){ var h = n.matches && n.matches("h2,h3,h4") ? n : $("h2,h3,h4", n); return h ? net(h.textContent) : ""; }
function enfants(n){ return [].slice.call(n.children).filter(function(c){ return !/^(SCRIPT|STYLE|TEMPLATE|LINK|NOSCRIPT)$/.test(c.tagName); }); }
function rendu(c){ return getComputedStyle(c).display !== "none" && !c.hidden; }
function estAide(c){ return c.matches("details.aide1,details.aide2,details.aide"); }
/* le bouton de vérification de la page, et le message qu'elle écrit : `button[data-check]` et `.feedback` (gabarit
   commun) ; `button.verif[data-exo="x"]` et `#res-x` (Book Train : le bouton désigne sa zone `#x`) */
/* Le bouton `button.verifier` et le message `.retour[data-retour]` sont ceux du kit des ateliers. Ils ne comptent que
   dans une page du kit (un atelier, un cahier — `G.kit`) : dans une séquence, un exercice du kit incrusté garde son
   écran entier, avec son bouton à lui, comme avant (le 25/11/2026, les lire partout coupait ces écrans en deux sur
   six séquences du thème 1 — vu par banc_generique avant la livraison). */
var CHECK_BASE = "button[data-check], button.verif[data-exo]", CHECK = CHECK_BASE;
/* le bouton lui-même, ou le paragraphe qui ne porte que lui (le bouton « verifier » des ateliers, seul dans son p) */
function estCheck(c){ return c.matches(CHECK) || (c.tagName === "P" && c.children.length === 1 && c.firstElementChild.matches(CHECK) && net(c.textContent) === net(c.firstElementChild.textContent)); }
function boutonDe(c){ return c.matches(CHECK) ? c : $(CHECK, c); }
function estMessage(c){ return c.classList.contains("feedback") || (!!G.kit && c.matches(".retour[data-retour]")) || (!!c.id && c.id.indexOf("res-") === 0 && !!$('button.verif[data-exo="' + c.id.slice(4) + '"]')); }
function porteChamp(c){ return estChamp(c) || !!$(CHAMP + ",textarea,input:not([type=radio]):not([type=checkbox]):not([type=hidden])", c); }
function estActivite(c){
  if (c.matches(".activite, .act")) return true;
  if (!c.matches(CARTE) || $(".activite, .act", c)) return false;
  var k = enfants(c);
  return k.some(estCheck) || k.some(function(x){ return x.classList.contains("exo") && !!$(CHECK, x); });
}
/* Les zones d'exercice d'une suite de blocs. Une zone : ses parties (une par titre de partie), son bouton de
   vérification, son message, et ce qui suit ce bouton (la correction de la zone). Après une vérification, un nouveau
   titre de partie, une nouvelle question ou un autre bouton de vérification ouvrent la zone suivante : une zone
   « 3a… vérifier… 3b… vérifier » en fait deux. `titres` : les balises qui ouvrent une partie. */
function zonesDe(nodes, titres){
  var liste = [], z = null, cur = null;
  function nouvelle(){ z = { parts:[], check:null, fb:[], suite:[], avant:[], exo:null }; cur = null; liste.push(z); }
  nouvelle();
  nodes.forEach(function(c){
    var t = titres.indexOf(c.tagName) >= 0;
    if (z.check && (t || (c.tagName !== "DETAILS" && !estMessage(c) && (estCheck(c) || porteChamp(c))))) nouvelle();
    if (!z.check && estCheck(c)){ z.check = c; return; }
    if (estMessage(c)){ z.fb.push(c); return; }
    if (z.check){ z.suite.push(c); return; }
    if (t || !cur){ cur = { h: t ? c : null, n:[] }; z.parts.push(cur); }
    cur.n.push(c);
  });
  return liste.filter(function(x){ return x.parts.length || x.check; });
}
function activite(A, E){
  var carte = A.matches(CARTE), kids = enfants(A), nom = titreDe(A) || "Activité";
  /* une zone d'exercice marquée : `.exo`, ou le bloc que le bouton de vérification désigne (`data-exo="x"` → `#x`) */
  function designee(c){ return !!c.id && kids.some(function(b){ return estCheck(b) && boutonDe(b).getAttribute("data-exo") === c.id; }); }
  var exos = kids.filter(function(c){ return c.classList.contains("exo") || designee(c); });
  var header = kids.filter(function(c){ return c.tagName === "HEADER" || (carte && (c.tagName === "H2" || (c === kids[0] && c.tagName === "H3"))); });
  var marquee = exos.length && (A.matches(".activite") || exos.some(function(x){ return !x.classList.contains("exo") || !!$(CHECK, x); }));
  var i = marquee ? kids.indexOf(exos[0]) : -1;
  /* pas de zone marquée (carte-activité, ancien gabarit) : de la première question à la première aide ou à la
     vérification. Une activité du gabarit commun sans zone (un Bonus replié) reste un seul écran, telle quelle ; un
     volet replié n'ouvre jamais une zone. */
  if (!marquee && !A.matches(".activite")){
    for (var q = 0; q < kids.length; q++){ if (estAide(kids[q]) || estCheck(kids[q])) break; if (header.indexOf(kids[q]) < 0 && kids[q].tagName !== "DETAILS" && !kids[q].classList.contains("consigne") && porteChamp(kids[q])){ i = q; break; } }
    /* la liste des réponses d'une grille en fait partie : sans elle, la grille ne se joue pas en étiquettes */
    var d = i - 1; while (d >= 0 && kids[d].matches("details.epingle")) d--;
    if (d >= 0 && kids[d].classList.contains("qcm-cles") && kids[i].matches("fieldset.qcm-grille")) i = d;
  }
  if (i < 0){ E.push({ t:"activite", titre:nom, n:kids }); return; }
  var avant = kids.slice(0, i);
  /* la fiche de l'activité, repliée (details.fiche-activite, 15/11/2026) ou non (meta-grid), va avec le titre */
  var tete = avant.filter(function(c){ return header.indexOf(c) >= 0 || c.classList.contains("meta-grid") || c.matches("div.meta") || c.classList.contains("fiche-activite") || c.classList.contains("pastille-maison") || c.classList.contains("competence-visee"); });
  /* un exercice incrusté (atelier, rappel replié du cahier des charges) a son écran, avant le départ de l'activité */
  var ateliers = avant.filter(function(c){ return c.matches(".atelier-incruste, details.incruste-repliee"); });
  var consigne = avant.filter(function(c){ return c.classList.contains("consigne"); });
  var ress = avant.filter(function(c){ return tete.indexOf(c) < 0 && ateliers.indexOf(c) < 0 && consigne.indexOf(c) < 0; });
  var titres = carte ? ["H3", "H4"] : ["H4"], zones = [], aides = [], attente = [];
  if (marquee){
    /* à partir de la première zone : les zones, les aides (communes à l'activité), le bouton de vérification et son
       message quand ils suivent les aides, ce qui sépare deux zones (il accompagne la suivante), et la fin */
    kids.slice(i).forEach(function(c){
      if (exos.indexOf(c) >= 0){ var zs = zonesDe(enfants(c), titres); zs.forEach(function(z, r){ z.exo = c; if (!r) z.avant = attente; }); attente = []; zones = zones.concat(zs); return; }
      if (estAide(c)){ aides.push(c); return; }
      if (estCheck(c)){ var de = boutonDe(c).getAttribute("data-exo"), zc = zones.filter(function(z){ return !z.check && (!de || z.exo.id === de); }).pop(); if (zc){ zc.check = c; zc.dehors = true;
        /* un outil posé entre la dernière zone et sa vérification (l'éditeur où l'on prouve, un écrit) se joue AVANT de
           vérifier : il a son écran, après la dernière question, et c'est là que la vérification de la page parle */
        if (zc === zones[zones.length - 1] && ecrit(attente)){ zc.preuve = attente; attente = []; }
        return; } }
      if (estMessage(c)){ var zf = zones.filter(function(z){ return z.dehors && !z.fb.length; }).pop(); if (zf){ zf.fb.push(c); return; } }
      attente.push(c);
    });
  } else {
    /* la zone court de la première question à la fin du bloc, aides mises à part ; ce qui suit la dernière
       vérification (correction, à retenir) part sur l'écran « je retiens » */
    var corps = [];
    kids.slice(i).forEach(function(c){ if (estAide(c)) aides.push(c); else corps.push(c); });
    zones = zonesDe(corps, titres);
    if (zones.length){ var zd = zones[zones.length - 1]; attente = zd.suite; zd.suite = []; }
  }
  if (!zones.length){ E.push({ t:"activite", titre:nom, n:kids }); return; }
  var fin = attente;
  ateliers.forEach(function(a){ var sm = a.matches("details") ? $("summary", a) : null; E.push({ t:"atelier", titre:(sm ? net(sm.textContent) : "") || titreDe(a) || "Atelier", n:header.concat([a]) }); });
  /* ce qui précède la première partie sans poser de question (un tableau, une figure) est une ressource */
  var p0 = zones[0].parts;
  if (p0.length > 1 && !p0[0].h && !p0[0].n.some(porteChamp)) ress = ress.concat(p0.shift().n);
  E.push({ t:"depart", titre:nom, n:tete.concat(ress, consigne) });
  /* sur un écran de question, la ressource ne repose pas une question déjà posée ailleurs (une question à la fois,
     règle d'or n°335) : un bloc de la ressource qui porte un champ de réponse reste sur l'écran de départ */
  var ressQ = ress.filter(function(c){ return !(estChamp(c) || $(CHAMP + ",textarea", c)) && !c.matches("[data-schema-pour],.roles"); });      // un document désigné pour certaines questions ne va qu'à elles ; « 👥 seul ou à plusieurs » se lit au départ, pas au-dessus de chaque question (24/12/2026)
  var ressBtn = null;
  if (ressQ.length){ ressBtn = el("button", "ms-ressbtn ms-seul"); ressBtn.type = "button"; ressBtn.setAttribute("data-ms", "ress"); A.insertBefore(ressBtn, ress[0].parentNode === A ? ress[0] : kids[i]); }
  var J = 0, figs = [], ressFig = ressQ.some(visuel);
  zones.forEach(function(z){
    var retour = el("div", "ms-retour ms-seul"); retour.setAttribute("aria-live", "polite");
    if (z.check) z.check.parentNode.insertBefore(retour, z.check);
    else if (z.exo) z.exo.appendChild(retour);
    else { var der = z.parts.length ? z.parts[z.parts.length - 1].n : []; var apres = der.length ? der[der.length - 1].nextSibling : null; A.insertBefore(retour, apres); }
    if (z.check) z.check.classList.add("ms-origine");
    var tous = [];
    z.parts.forEach(function(p){ habiller(p); var ps = pas(p); ps.forEach(function(st, q){ tous.push({ p:p, st:st, j:J, q:q, sur:ps.length }); }); J++; });
    if (z.avant.length && tous.length) tous[0].st.n = z.avant.concat(tous[0].st.n);
    /* le schéma apparaît à CHAQUE question (clé de voûte n°331, précisée le 23/12/2026 — Pascal, 5e C4.7 : « le schéma
       devrait apparaître pour chaque question ») : la figure qui précède une série n'accompagnait que sa première
       question. La dernière figure lue suit maintenant les questions d'après, jusqu'à ce qu'une autre la remplace. Une
       question qui a sa figure à elle garde la sienne ; une figure d'une autre partie ne vient que si rien d'autre ne
       se voit (la ressource de l'activité a déjà la sienne). */
    tous.forEach(function(x, r){
      /* la page peut le dire elle-même : `data-schema-pour="q1 q2"` sur un document de l'activité (une planche trop
         longue pour être redite en entier) — il se montre seul à ces questions */
      var dits = x.st.champs.length ? $$("[data-schema-pour]", A).filter(function(d){ var l = d.getAttribute("data-schema-pour").split(/\s+/); return x.st.champs.some(function(f){ return l.indexOf(f.id) >= 0; }); })
        : $$("[data-schema-pour]", A).filter(function(d){ return d.getAttribute("data-schema-pour").split(/\s+/).some(function(i){ var e = D.getElementById(i); return !!e && x.st.n.some(function(c){ return c === e || c.contains(e); }); }); });
      if (dits.length){ x.st.dessin = dits; return; }
      if (r === 0 && z.avant.some(visuel)) figs = [];
      var siennes = x.st.n.filter(function(c){ return visuel(c) && !porteChamp(c); });
      /* un schéma que l'élève remplit (menus posés dessus, étiquettes) : son bloc porte des champs. La question d'après
         montre le dessin seul, tel que l'élève l'a laissé (FIG_SEULE), jamais ses menus : une question à la fois */
      if (!siennes.length && x.st.n.some(function(c){ return porteDessin(c); })){
        figs = x.st.n.filter(porteDessin); figs.partie = x.p; figs.seule = true; return;
      }
      if (siennes.length){ figs = siennes; figs.partie = x.p; figs.zone = z.avant.some(function(c){ return siennes.indexOf(c) >= 0; }) ? z : null; return; }
      if (x.preuve || !figs.length || x.st.n.some(visuel) || (figs.partie !== x.p && figs.zone !== z && ressFig)) return;
      if (figs.seule) x.st.dessin = figs; else x.st.n = figs.concat(x.st.n);
    });
    if (z.preuve){ if (tous.length) tous.push({ p:{ h:null }, st:{ n:z.preuve, champs:[] }, j:"p" + J, q:0, sur:1, preuve:true }); else fin = z.preuve.concat(fin); }
    tous.forEach(function(x, r){
      var dernier = r === tous.length - 1, base = x.preuve ? "Avant de vérifier" : x.p.h ? net(x.p.h.textContent) : "À toi de jouer";
      E.push({ t:"partie", titre: base + (x.sur > 1 ? " · " + (x.q + 1) + " sur " + x.sur : ""), act:A, ress:ressQ, ressBtn:ressBtn, retour:retour, champs:x.st.champs, dessin:x.st.dessin || [], trou:x.st.trou || "", dernier:dernier, check:z.check, fb:z.fb[0],
               id:(A.id || nom) + "#" + x.j + "." + x.q, n:(ressBtn ? [ressBtn] : []).concat(carte ? header : [], x.st.n, [retour], dernier ? z.fb.concat(z.suite) : [], aides) });
    });
  });
  if (fin.length) E.push({ t:"retenir", titre:"Je retiens — " + nom, act:A, n:header.concat(fin) });
}
/* x est-il caché DANS c ? Pas au-delà : au moment où les écrans se bâtissent, les autres séances sont fermées */
function cacheDans(x, c){ for (var p = x; p; p = p.parentElement){ if (p.matches("details:not([open]),[aria-hidden=true],[hidden]")) return true; if (p === c) return false; } return false; }
/* un bloc à regarder : une figure, une image, un dessin d'au moins 120 unités, hors dépliant — pas une icône */
function visuel(c){
  if (c.matches("details,.ms-seul")) return false;
  return [c].concat($$("figure,img,svg,canvas,object,.cac[data-cac]", c)).some(function(x){
    if (!x.matches("figure,img,svg,canvas,object,.cac[data-cac]") || cacheDans(x, c)) return false;
    if (x.matches("img")) return x.getAttribute("alt") !== "" && (+x.getAttribute("width") || x.naturalWidth || 999) >= 120;
    if (x.matches("svg")) return ((x.viewBox && x.viewBox.baseVal && x.viewBox.baseVal.width) || +x.getAttribute("width") || 0) >= 120;
    return true;
  });
}
/* le dessin d'un bloc à remplir : un schéma complété par des menus ou des étiquettes, un croquis (jamais une figure
   rangée dans une question, qui est la sienne) */
var FIG_SEULE = ".sac figure, .menus-schema .ms-dessin, .croquis-boite canvas";
function porteDessin(c){ return !!c.querySelector && porteChamp(c) && !c.matches("fieldset") && (!!$(FIG_SEULE, c) || (c.matches(".sac") && !!$("figure", c)) || (c.matches(".menus-schema") && !!$(".ms-dessin", c)) || (c.matches(".croquis-boite") && !!$("canvas", c))); }
/* Une partie se joue pas à pas : chaque question à choix sur son écran, chaque jeu d'étiquettes sur le sien, une
   série de réponses courtes (rangée) ensemble, un écrit (zone de texte et sa version étayée) sur le sien.
   Ce qui précède une question sans rien demander (un simulateur, un tableau) l'accompagne. */
function champsDe(c){ return estChamp(c) ? [c] : $$(CHAMP, c); }
function courte(f){ return f.classList.contains("qcm-rangee") || f.classList.contains("qcm-court"); }
/* un trou de code : « ▢1 — … » (la marque ▢1 est dans le code) ou « Trou ① — … » (la marque ①, dans un .trou-num) */
function trou(f){ var x = intitule(f), m = /^▢ ?(\d+)/.exec(x); if (m) return "▢" + m[1]; m = /^Trou ([①-⑳])/.exec(x); return m ? m[1] : ""; }
function ecrit(nodes){ var q = "textarea,select[data-interface],input:not([type=radio]):not([type=checkbox]):not([type=hidden])"; return nodes.some(function(c){ return c.matches(q) || !!$(q, c); }); }
function pas(p){
  var steps = [], tampon = [], n = p.n.filter(function(x){ return x !== p.h; }), i = 0;
  function contexte(){ var t = tampon; tampon = []; if (ecrit(t)){ steps.push({ n:t, champs:[] }); return []; } return t; }
  while (i < n.length){
    var c = n[i];
    if (c.classList.contains("ms-etq")){
      var grp = [c]; i++; while (i < n.length && n[i].classList.contains("ms-origine")){ grp.push(n[i]); i++; }
      steps.push({ n:contexte().concat(grp), champs:c._sets }); continue;
    }
    var f = champsDe(c);
    /* les trous ▢1, ▢2… d'un même code : un écran par trou, le code (ce qui précède) redit sur chacun, le trou en
       cours marqué dans le code (une question à la fois, règle d'or n°335 ; décision de Pascal du 16/11/2026) */
    if (f.length === 1 && courte(f[0]) && trou(f[0])){
      var ctx = contexte(), lot = [[c, f[0]]]; i++;
      while (i < n.length && champsDe(n[i]).length === 1 && courte(champsDe(n[i])[0]) && trou(champsDe(n[i])[0])){ lot.push([n[i], champsDe(n[i])[0]]); i++; }
      lot.forEach(function(x){ steps.push({ n:ctx.concat([x[0]]), champs:[x[1]], trou:trou(x[1]) }); });
      continue;
    }
    if (f.length){
      var g2 = [c], ch = f.slice(), rangee = courte(f[0]); i++;
      if (rangee) while (i < n.length && champsDe(n[i]).length && courte(champsDe(n[i])[0])){ g2.push(n[i]); ch = ch.concat(champsDe(n[i])); i++; }
      steps.push({ n:contexte().concat(g2), champs:ch }); continue;
    }
    tampon.push(c); i++;
  }
  if (tampon.length){ if (steps.length && !ecrit(tampon)) steps[steps.length - 1].n = steps[steps.length - 1].n.concat(tampon); else steps.push({ n:tampon, champs:[] }); }
  steps.forEach(function(s){ if (p.h) s.n = [p.h].concat(s.n); });
  return steps;
}
/* Une carte sans titre (ni h2, ni h3, ni h4) : son écran s'appelait « Suite » ou « À lire », ce qui ne dit rien à
   l'élève (audit externe du 20/11/2026 ; relevé : 31 écrans sur 15 séquences). Son nom se lit maintenant, dans l'ordre :
   dans son nom accessible (aria-label : « Fin de la séance 1 », « Le banc des matériaux »), sinon dans le début de son
   texte, s'il tient en quelques mots (« 🧪 Atelier Pix — Les données du jardin connecté »). L'ancien nom ne reste qu'à
   défaut. Le premier nœud qui porte un nom ou du texte décide : on ne va pas chercher un titre plus loin dans la carte. */
function titreSans(noeuds){
  for (var i = 0; i < noeuds.length; i++){
    var n = noeuds[i]; if (!n || n.nodeType !== 1) continue;
    var ref = n.getAttribute("aria-labelledby"), cible = ref ? D.getElementById(ref) : null;
    var a = net(n.getAttribute("aria-label") || (cible ? cible.textContent : ""));
    if (a) return a;
    var c = n.cloneNode(true); $$("script,style,template,noscript", c).forEach(function(x){ x.remove(); });
    var t = net(c.textContent); if (!t) continue;
    var m = /^(.*?)(?:[.!?…]\s|\s[:?!]\s|$)/.exec(t), d = m ? m[1] : t;
    if (d.length > 56 && d.indexOf(" — ") > 0) d = d.slice(0, d.indexOf(" — "));
    d = d.replace(/[\s:;,.—–-]+$/, "");
    return d.length >= 4 && d.length <= 56 && d.split(" ").length >= 2 ? d : "";
  }
  return "";
}
/* un lien seul, sans titre ni question (« 📖 Les mots de cette séance ») */
function lienSeul(C){ return !titreDe(C) && !porteChamp(C) && !$("img,svg,canvas,video,iframe,object,button,details,table", C) && !!$("a[href]", C) && net(C.textContent).split(" ").length < 12; }
/* page à cartes : les blocs que la page range APRÈS son conteneur, au même niveau (le renvoi au QCM et le Bonus
   du TP mBot2, posés avant </body>) font des écrans comme les autres */
function suivants(P){ var o = []; for (var x = P.nextElementSibling; x; x = x.nextElementSibling) if (estBloc(x) && rendu(x)) o.push(x); return o; }
/* Une page à onglets qui range sa clôture APRÈS ses panneaux (l'atelier de planification : Bonus, Bilan, QCM, traces ;
   l'entraînement au brevet : « Pour aller plus loin ») la montre sous chaque onglet. En mission, ces cartes restaient
   sous chaque écran. Elles deviennent les derniers écrans du dernier panneau, et se cachent ailleurs (25/11/2026).
   Aucune des 60 séquences n'en porte : leur clôture vit dans la dernière séance (règle d'or n°306). */
var _hors = null;
function horsPanneaux(){
  if (_hors) return _hors; _hors = [];
  if (G.page) return _hors;
  var P = $$(G.panneau), der = P[P.length - 1]; if (!der) return _hors;
  if (G.phases){ enfants(P[0].parentNode).forEach(function(c){ if (P.indexOf(c) < 0 && estBloc(c) && rendu(c)) _hors.push(c); }); return _hors; }
  $$(CARTE).forEach(function(c){
    if (!(der.compareDocumentPosition(c) & Node.DOCUMENT_POSITION_FOLLOWING) || der.contains(c)) return;      // après le dernier panneau, dans l'ordre de la page
    if (c.closest(G.panneau) || (c.parentElement && c.parentElement.closest(CARTE)) || c.closest(".ms-seul, .ms-invite, footer") || !rendu(c)) return;
    _hors.push(c);
  });
  return _hors;
}
/* TP à phases : les cartes hors des phases qui reviennent à la phase P — celles d'avant la première phase, si P est la
   première ; celles qui suivent P jusqu'à la phase suivante */
function rattaches(P){
  var tous = $$(G.panneau), i = tous.indexOf(P), avant = [], apres = [];
  horsPanneaux().forEach(function(c){
    var j = tous.filter(function(x){ return !!(x.compareDocumentPosition(c) & Node.DOCUMENT_POSITION_FOLLOWING); }).length - 1;
    if (j === i) apres.push(c); else if (j < 0 && i === 0) avant.push(c);
  });
  return { avant:avant, apres:apres };
}
function construire(P){
  if (G.lecture){
    var EL = G.parts.slice(); EL.tous = [];
    EL.forEach(function(e){ e.n.forEach(function(n){ for (var p = n; p && p !== P && (p === n || P.contains(p)); p = p.parentNode) if (EL.tous.indexOf(p) < 0) EL.tous.push(p); }); });
    return EL;
  }
  var E = [], portes = [], devant = [], tousP = $$(G.panneau);
  var R = G.phases ? rattaches(P) : null;
  (R ? R.avant.concat(enfants(P), R.apres) : enfants(P).concat(G.page ? suivants(P) : (P === tousP[tousP.length - 1] ? horsPanneaux() : []))).forEach(function(C){
    if (C.classList.contains("page-suivante") || !rendu(C)) return;          // ce que la page cache d'elle-même (fiche professeur) ne fait pas d'écran
    /* le bouton « Exercice 2 › » du kit des ateliers, seul dans son paragraphe : le mode porte le sien */
    if (C.tagName === "P" && C.children.length === 1 && C.firstElementChild.matches("button.suivant[data-vers]")){ C.classList.add("ms-origine"); return; }
    /* page à cartes : ce qui n'est pas un bloc (le titre de la page, sa mission, une note entre deux cartes) attend
       le bloc qui suit, et s'affiche avec son premier écran */
    /* une phase de TP se groupe comme une page à cartes : son titre, son paragraphe d'accroche, une ligne de boutons
       attendent la carte (ou la grille de cartes) qui suit ; ce qui reste à la fin rejoint le dernier écran. Lu un à un,
       ces morceaux faisaient des écrans d'un titre seul, d'un score seul, d'un bouton seul (26/11/2026). */
    if (G.page || G.phases){
      if (!(estBloc(C) || (G.phases && C.matches(".grid")))){ devant.push(C); return; }
      var i0 = E.length, tDevant = titreSans(devant); un(C);
      if (devant.length){ if (E.length > i0) E[i0].n = devant.concat(E[i0].n); else E.push({ t:"carte", titre:tDevant || nomPage() || "Pour commencer", n:devant }); devant = []; }
      if (E.length > i0 && E[i0].t === "carte" && (!E[i0].titre || E[i0].titre === "Suite" || E[i0].titre === "La séance")) E[i0].titre = (G.phases && tDevant) || nomPage() || "Pour commencer";
      return;
    }
    un(C);
  });
  if (devant.length){ if (E.length) E[E.length - 1].n = E[E.length - 1].n.concat(devant); else E.push({ t:"carte", titre:nomPage() || "La page", n:devant }); }
  function un(C){
    /* en tête de séance, un lien seul n'est pas un écran (il n'ouvrait la séance que sur lui) : il accompagne le premier */
    if (!E.length && lienSeul(C)){ portes.push(C); return; }
    if (estActivite(C)){ activite(C, E); return; }
    if (FORCE && etapes(C)) return;
    var acts = enfants(C).filter(estActivite);
    if (!acts.length){ E.push({ t:"carte", titre:titreDe(C) || (E.length ? titreSans([C]) || "Suite" : "La séance"), n:[C] }); return; }          // sans titre : le premier écran ouvre la séance
    var avant = [], vu = false, suite = [];
    function vider(){ if (suite.length){ var t = ""; suite.forEach(function(x){ t = t || titreDe(x); }); E.push({ t:"carte", titre:t || titreSans(suite) || "À lire", n:suite }); suite = []; } }
    enfants(C).forEach(function(x){
      if (estActivite(x)){ if (!vu){ vu = true; E.push({ t:"intro", titre:titreDe(C) || "La séance", n:avant, ouverture:true }); } vider(); activite(x, E); }
      /* le bouton « Séance suivante › » rangé DANS la carte de la séance (4e_C9.1) n'est pas un écran : le mode le cache et
         porte le sien. Il laissait dans la barre un écran fantôme, retiré au moment d'y arriver (20/11/2026). */
      else if (!vu) avant.push(x); else if (rendu(x) && !x.classList.contains("page-suivante")) suite.push(x);
    });
    vider();
  }
  /* mission forcée : une carte qui range ses consignes en étapes (`ol.etapes`, les paliers des TP de CAO) fait un écran
     par étape. Le titre de la carte (et son niveau) reste sur chaque écran ; ce qui précède la liste s'ouvre avec la
     première étape ; ce qui la suit (« ce que tu dois obtenir », le critère) fait le dernier écran. Chaque étape garde
     son numéro (`value`) : seule à l'écran, elle se numérotait « 1 ». */
  function etapes(C){
    var ol = enfants(C).filter(function(x){ return x.matches("ol.etapes"); })[0]; if (!ol) return false;
    var lis = enfants(ol).filter(function(x){ return x.tagName === "LI"; }); if (lis.length < 2) return false;
    var kids = enfants(C), i = kids.indexOf(ol), avant = kids.slice(0, i), apres = kids.slice(i + 1).filter(rendu);
    var haut = avant.filter(function(x){ return x.matches("h2, h3, .niveau"); }), titre = titreDe(C) || nomPage() || "Suite";
    lis.forEach(function(li, j){ li.value = j + 1; E.push({ t:"carte", titre:titre + " · étape " + (j + 1) + " sur " + lis.length, n:(j ? haut : avant).concat([li]) }); });
    if (apres.length) E.push({ t:"carte", titre:titre + " · ce que tu dois obtenir", n:haut.concat(apres) });
    return true;
  }
  if (portes.length){ if (E.length) E[0].n = portes.concat(E[0].n); else E.push({ t:"carte", titre:"La séance", n:portes }); }
  /* la situation de départ s'ouvre au PREMIER écran, toujours : un billet d'entrée posé en tête de séance devenait le
     premier écran, et l'ouverture (« 🎯 Avant de commencer », la ligne des compétences) ne venait qu'au deuxième — neuf
     séquences des 3e et 4e, mesuré le 11/12/2026 (Pascal : « Partout elles doivent être impérativement à la première page »,
     règle d'or n°390). L'ouverture ne s'affiche qu'une fois : sur le premier écran, au-dessus de son contenu. */
  if (E.length && !E[0].ouverture){ E.forEach(function(e){ e.ouverture = false; }); E[0].ouverture = true; }
  /* L'éditeur Python reste sous les yeux (Pascal, 17/11/2026 : « on dit que l'éditeur Python est intégré à
     l'activité, mais je ne le vois pas »). Une activité « prédire → tester → reporter » pose ses prédictions sans
     l'éditeur (on prédit avant d'essayer), puis l'éditeur arrive avec la première question qui le lit… et
     disparaissait aux suivantes, qui lisent pourtant la console. Une fois montré dans une activité, il accompagne
     désormais chaque écran de question qui suit, jusqu'à « je retiens ». Seul l'éditeur lui-même est repris : un bloc
     qui porterait aussi une question n'est pas répété (une question à la fois, règle d'or n°335). */
  function editeurDe(n){ return n.matches && (n.matches(".editeur-py") || !!$(".editeur-py", n)) && !$$(CHAMP, n).some(function(f){ return !f.closest(".editeur-py"); }) ? n : null; }
  var outils = [], enAttente = null;          // un éditeur posé sur l'écran de départ de l'activité vaut pour ses questions
  E.forEach(function(e){
    if (e.t === "depart"){ enAttente = null; e.n.forEach(function(n){ enAttente = enAttente || editeurDe(n); }); return; }
    if (e.t !== "partie" || !e.act) return;
    var deja = outils.filter(function(o){ return o.act === e.act; })[0];
    if (!deja && enAttente){ deja = { act:e.act, n:enAttente }; outils.push(deja); }
    enAttente = null;
    var ed = null; e.n.forEach(function(n){ ed = ed || editeurDe(n); });
    if (ed){ if (!deja) outils.push({ act:e.act, n:ed }); return; }
    if (deja && e.n.indexOf(deja.n) < 0){ e.n = e.n.concat([deja.n]); e.outil = deja.n; }
  });
  /* tous les blocs qui se montrent ou se cachent : ceux des écrans, et leurs conteneurs jusqu'au panneau */
  E.tous = [];
  E.forEach(function(e){ e.n.concat(e.ress || []).forEach(function(n){ for (var p = n; p && p !== P && (p === n || P.contains(p)); p = p.parentNode) if (E.tous.indexOf(p) < 0) E.tous.push(p); }); });
  return E;
}

/* ═══ Les étiquettes : une grille de boutons radio (mêmes réponses pour plusieurs questions) se joue en étiquettes
       à poser. Poser une étiquette coche le bouton radio de la page : rien d'autre ne change. ═══ */
var numeroReserve = 0;
function habiller(p){
  var j = 0;
  while (j < p.n.length){
    var c = p.n[j];
    if (c.classList.contains("qcm-cles")){
      /* l'épinglé (« 📌 Revoir le document », n°375) se pose juste avant la première question, donc ici, entre les réponses
         et la grille : on le range avant elles, sinon la grille perd ses étiquettes (23/12/2026) */
      while (j + 1 < p.n.length && p.n[j + 1].matches("details.epingle")){ p.n.splice(j, 0, p.n.splice(j + 1, 1)[0]); j++; }
      var sets = [], q = j + 1;
      while (q < p.n.length && p.n[q].matches("fieldset.qcm-grille")){ sets.push(p.n[q]); q++; }
      if (sets.length >= 2){
        var comp = el("div", "ms-etq ms-seul"); comp._sets = sets; comp._reserveId = "ms-propositions-" + (++numeroReserve);
        comp._libs = $$("input[type=radio]", sets[0]).map(function(r){ return r.value; });
        var att = sets.map(cle); comp._unique = att.every(function(a){ return a !== undefined; }) && att.filter(function(a, x){ return att.indexOf(a) === x; }).length === sets.length;   // chaque étiquette sert une fois au plus (il peut en rester : les leurres)
        c.parentNode.insertBefore(comp, c); c.classList.add("ms-origine"); sets.forEach(function(f){ f.classList.add("ms-origine"); });
        p.n.splice(j, 0, comp); j = q + 1; continue;
      }
    }
    j++;
  }
}
function peindre(comp){
  var pris = comp._sets.map(lireV), fini = comp._sets.every(function(f){ return f.classList.contains("ms-juste"); });
  var cible = sel && sel.comp === comp && sel.i !== undefined ? sel.i : null;
  if (cible !== null && comp._sets[cible].classList.contains("ms-juste")){ sel = null; cible = null; }
  var h = '<p class="ms-geste">Touche une case pour faire apparaître les propositions. Choisis ensuite la réponse, ou ouvre les propositions d’abord.</p><div class="ms-lignes">'
    + comp._sets.map(function(f, i){
        var v = lireV(f), juste = f.classList.contains("ms-juste"), cl = "ms-cible" + (cible === i ? " choisie" : "") + (v ? " pleine" : "") + (comp._fonduPose === i ? " fondu-pose" : "") + (juste ? " juste" : "") + (f.classList.contains("ms-faux") ? " faux" : "");
        return '<div class="ms-l"><div class="ms-nom">' + $("legend", f).innerHTML + '</div><button type="button" class="' + cl + '" data-i="' + i + '"' + (juste ? " disabled" : "")
          + ' aria-pressed="' + (cible === i) + '" aria-label="' + esc(net($("legend", f).textContent) + " : " + (v || "case vide")) + '">' + (v ? "<span>" + esc(v) + "</span>" : '<span class="ms-vide">' + (cible === i ? "choisis une proposition" : "touche pour compléter") + "</span>") + (juste ? COCHE : "") + "</button></div>"; }).join("")
    + "</div>";
  if (!fini){
    var labs = comp._libs.map(function(t, j){ return (comp._unique && pris.indexOf(t) >= 0) ? "" : '<button type="button" class="ms-lab' + (sel && sel.comp === comp && sel.j === j ? " choisie" : "") + '" data-j="' + j + '" aria-pressed="' + !!(sel && sel.comp === comp && sel.j === j) + '">' + esc(t) + "</button>"; }).join("");
    var trop = comp._unique ? comp._libs.length - comp._sets.length : 0, plein = pris.every(function(v){ return !!v; });
    var titre = plein ? "Toutes les cases sont remplies : appuie sur « Vérifier »" : "Propositions" + (!comp._unique ? " — chacune peut servir plusieurs fois" : trop > 0 ? " — attention, " + trop + " en trop" : "");
    var nombre = pris.filter(Boolean).length;
    var statut = cible !== null ? "Case choisie : " + net($("legend", comp._sets[cible]).textContent) :
      sel && sel.comp === comp && sel.j !== undefined ? "Proposition choisie : " + comp._libs[sel.j] + " — touche sa case." : "";
    var vider = cible !== null && pris[cible] ? '<button type="button" class="ms-vider" data-ms-vider>Vider la case choisie</button>' : "";
    var ouvert = !!comp._propositions;
    h += '<div class="ms-reserve"><div class="ms-reserve-en-tete"><p class="ms-reserve-t">' + esc(titre) + ' · ' + nombre + ' / ' + comp._sets.length + ' cases remplies</p>'
      + '<button type="button" class="ms-voir-propositions" data-ms-voir-propositions aria-expanded="' + ouvert + '" aria-controls="' + comp._reserveId + '">' + (ouvert ? "Masquer les propositions" : "Voir les propositions") + '</button></div>'
      + '<p class="ms-reserve-statut" role="status">' + esc(statut) + '</p><div id="' + comp._reserveId + '" class="ms-reserve-l' + (comp._fonduReserve ? " fondu-reserve" : "") + '"' + (ouvert ? "" : " hidden") + '>' + (labs || '<span class="ms-geste">Toutes les réponses sont placées. Appuie sur « Vérifier ».</span>') + "</div>" + vider + "</div>";
  }
  var act = D.activeElement, quoi = act && comp.contains(act) ? (act.dataset.i !== undefined ? '[data-i="' + act.dataset.i + '"]' : act.dataset.j !== undefined ? '[data-j="' + act.dataset.j + '"]' : null) : null;
  var ancienneReserve = $(".ms-reserve-l", comp), defile = ancienneReserve ? ancienneReserve.scrollTop : 0;
  comp.innerHTML = h;
  comp._fonduReserve = false; comp._fonduPose = null;
  var nouvelleReserve = $(".ms-reserve-l", comp); if (nouvelleReserve) nouvelleReserve.scrollTop = defile;
  if (quoi){ var x = $(quoi, comp); if (x && !x.disabled) x.focus({ preventScroll:true }); }
}
function poser(comp, i, valeur){
  var f = comp._sets[i]; if (f.classList.contains("ms-juste")) return;
  if (comp._unique && valeur) comp._sets.forEach(function(o){ if (o !== f && lireV(o) === valeur && !o.classList.contains("ms-juste")){ ecrireV(o, null); saisie(o); } });
  if (valeur && lireV(f) !== valeur) comp._fonduPose = i;
  ecrireV(f, valeur); f.classList.remove("ms-faux"); saisie(f);
}

/* ═══ L'habillage de la page : la barre de la mission, la barre basse, le bouton de la barre d'outils ═══ */
var tete, pied, bMission, ancre, revenir, horsVue = false;
/* un bouton de la page déjà fixé en bas à droite (« ⬆ haut de page » de Book Train) : le nôtre se pose au-dessus, sans
   le toucher (cible tactile, WCAG 2.5.8). Mesuré une fois, à la première apparition. */
var place = false;
function placer(){
  place = true; var h = 0;
  $$("body *").forEach(function(x){
    if (x === revenir || x.closest(".ms-pied, .ms-tete")) return;
    var s = getComputedStyle(x); if (s.position !== "fixed") return;
    var r = parseFloat(s.right), bo = parseFloat(s.bottom); if (isNaN(r) || isNaN(bo) || r > 120 || bo > 120) return;
    /* un panneau rangé hors de l'écran (le lexique replié du TP à phases, à droite, de toute la hauteur) n'est pas un
       bouton : compté, il envoyait le nôtre au-dessus du haut de l'écran (banc_barre, B3, 26/11/2026) */
    var q = x.getBoundingClientRect(); if (q.left >= innerWidth || q.right <= 0 || q.height > 160) return;
    h = Math.max(h, bo + (x.offsetHeight || parseFloat(s.height) || 48));
  });
  if (h) revenir.style.bottom = "calc(" + Math.ceil(h + 10) + "px + env(safe-area-inset-bottom,0px))";
}
/* La barre de la mission colle sous la navigation du site. La feuille de style la pose à 44 px (une navigation collante
   d'une ligne, le gabarit des séquences) ; une navigation qui ne colle pas (les TP) la laisserait flotter à 44 px du
   haut, le texte défilant au-dessus d'elle, et une navigation plus haute la recouvrirait : on mesure. */
function clavierDedans(){ try { return !!tete.querySelector(":focus-visible"); } catch (e) { return tete.contains(D.activeElement); } }          // un vieux Safari (avant 15.4) ne connaît pas « :focus-visible » : la mission doit s'ouvrir quand même
var basNav = 0;          // ce que la navigation du site garde collé en haut : 47 px à la souris, 59 au doigt, 0 si elle défile ou s'il n'y en a pas
function caler(){
  if (!tete) return; var n = $("#navharm"), h = 0;          // sans navigation (les lexiques), la tête se colle tout en haut : à 44 px, le texte défilait au-dessus d'elle
  if (n){ var s = getComputedStyle(n); h = (s.display !== "none" && (s.position === "sticky" || s.position === "fixed")) ? Math.round(n.getBoundingClientRect().height + (parseFloat(s.top) || 0)) : 0; }
  basNav = h;
  /* Au téléphone (décision de Pascal, 25/12/2026) : les barres prenaient 38 % de l'écran. Quand l'élève descend, seule la
     ligne de progression reste collée ; le titre est déjà celui de l'activité, juste dessous. Un haut négatif suffit : la
     tête remonte avec la page et s'arrête à sa dernière ligne, sans que rien ne saute. Elle est entière au début de l'écran,
     et tant que le clavier est dedans (WCAG 2.4.11). « Petit » : étroit, ou couché (peu de hauteur). */
  var petit = actif && window.matchMedia("(max-width:640px),(max-height:500px)").matches && !clavierDedans();
  if (petit) h -= Math.max(0, Math.round($("#msRail").parentNode.getBoundingClientRect().top - tete.getBoundingClientRect().top) - 4);
  tete.style.top = petit || Math.abs(h - 44) > 4 ? h + "px" : ""; degager();
}
/* Tout défilement vers un élément (un lien, la touche Tab, le navigateur) s'arrête sous la barre de la mission, à sa hauteur du
   moment : une centaine de pixels. La marge fixe de la page (64 px) laissait le titre dessous (24/12/2026). */
function degager(){ D.documentElement.style.scrollPaddingTop = actif && tete ? ((tete.style.top ? parseFloat(tete.style.top) : 44) + tete.offsetHeight + 10) + "px" : ""; }
function voirRevenir(){ if (!revenir) return; var v = !actif && horsVue; if (v && !place) placer(); revenir.classList.toggle("voir", v); }
/* ═══ Figer les animations (WCAG 2.2.2 ; veille du 16/11/2026) : une boucle sans fin (un flux, un moteur qui tourne,
       un buzzer) s'arrête d'un bouton, en mission (⏸ dans la barre) comme en page complète (à côté du bouton de la
       mission). Le choix vaut pour tout le site, sur cet appareil. Le bouton n'apparaît que si la page a une boucle. ═══ */
var CLE_FIGE = "anim-figee";
function boucles(){
  var r = false;
  function voir(rs){ for (var i = 0; rs && i < rs.length && !r; i++){ var x = rs[i]; if (x.style && /infinite/.test((x.style.animationIterationCount || "") + " " + (x.style.animation || ""))) r = true; else if (x.cssRules && x.cssRules.length) voir(x.cssRules); } }
  [].slice.call(D.styleSheets).forEach(function(s){ try { voir(s.cssRules); } catch (e) {} });
  return r;
}
function figee(){ try { return localStorage.getItem(CLE_FIGE) === "1"; } catch (e) { return false; } }
function peindreFige(){
  var f = D.documentElement.classList.contains("anim-figee");
  $$("[data-pause-animations]").forEach(function(b){
    b.setAttribute("aria-pressed", f ? "true" : "false");
    var dit = f ? "Relancer les animations" : "Figer les animations";
    if (b.id === "msFiger"){ b.textContent = f ? "▶️" : "⏸️"; b.setAttribute("aria-label", dit); b.title = dit; }
    else b.textContent = (f ? "▶️ " : "⏸️ ") + dit;
  });
}
function figer(){
  if (!boucles()) return;
  D.documentElement.classList.toggle("anim-figee", figee());
  var b = el("button", "btn ms-figer-page"); b.type = "button"; b.setAttribute("data-pause-animations", "");
  if (bMission && bMission.parentNode) bMission.parentNode.appendChild(b);
  var m = $("#msFiger"); if (m) m.hidden = false;
  $$("[data-pause-animations]").forEach(function(x){ x.addEventListener("click", function(){
    var f = !D.documentElement.classList.contains("anim-figee");
    D.documentElement.classList.toggle("anim-figee", f);
    try { localStorage.setItem(CLE_FIGE, f ? "1" : "0"); } catch (e) {}
    peindreFige();
  }); });
  peindreFige();
}
function chrome(){
  /* le bouton d'entrée se range dans le cadre « Ma progression », AVANT les onglets : rien ne s'ajoute entre les
     onglets et les panneaux (controle_squelette, D5), ni dans la barre d'outils (deux lignes à 390 px), ni dans le
     panneau de la séance — celui que mesurent les contrôles */
  var cadre = $(".progress-wrap"), invite = el("div", "ms-invite");          // sans ce cadre : juste AVANT les onglets, jamais dans la barre d'outils
  bMission = el("button", "btn"); bMission.id = "btnMission"; bMission.type = "button";
  bMission.textContent = "🎮 Mode mission : un exercice à la fois";
  invite.appendChild(bMission);
  if (G.lecture){ var p0 = G.parts[0].n[0]; p0.parentNode.insertBefore(invite, p0); }          // un document à lire : juste avant sa première partie
  else if (cadre) cadre.appendChild(invite); else { var b0 = $("#seances") || (G.phases && rattaches($(G.panneau)).avant[0]) || $(G.panneau); b0.parentNode.insertBefore(invite, b0); }
  bMission.addEventListener("click", entrer);
  /* Revenir en mission (Pascal, 16/11/2026 : « quand l'élève quitte ce mode, il a du mal à revenir : aucun bouton
     apparent ») : en page complète, dès que le bouton du haut sort de l'écran, un petit bouton reste en bas à droite. */
  revenir = el("button", "ms-revenir"); revenir.type = "button"; revenir.id = "msRevenir";
  revenir.innerHTML = '🎮 <span>Mode mission</span>'; revenir.setAttribute("aria-label", "Revenir au mode mission : un exercice à la fois");
  /* posé à côté du bouton du haut, AVANT les onglets (il flotte : sa place dans la page ne se voit pas) — jamais après
     la barre d'onglets, où controle_squelette (D5) le compterait comme un contenu hors de toute séance */
  invite.appendChild(revenir); revenir.addEventListener("click", entrer);
  if (window.IntersectionObserver) new IntersectionObserver(function(es){ horsVue = !es[es.length - 1].isIntersecting; voirRevenir(); }).observe(bMission);
  else horsVue = true;
  tete = el("div", "ms-tete ms-seul", '<div class="ms-ligne1"><p class="ms-ou" id="msOu" role="heading" aria-level="2"></p><button type="button" class="ms-figer" id="msFiger" hidden data-pause-animations aria-pressed="false" aria-label="Figer les animations">⏸️</button><button type="button" class="ms-quitter" id="msQuitter">📄 Page complète</button><div class="ms-gains" id="msGains"><span class="ms-jauge" aria-hidden="true"><i id="msJauge"></i></span>' + ET.replace("{on}", " on") + '<span id="msCompte"></span></div></div><nav aria-label="Écrans de la séance"><ol class="ms-rail" id="msRail"></ol></nav>');
  /* un repère sans hauteur juste avant la barre : collée en haut de l'écran, la barre ne dit plus où elle commence */
  var premier = G.lecture ? G.parts[0].n[0] : G.phases ? (rattaches($(G.panneau)).avant[0] || $(G.panneau)) : $(G.panneau); ancre = el("div", "ms-ancre ms-seul"); premier.parentNode.insertBefore(ancre, premier); premier.parentNode.insertBefore(tete, premier);
  figer();
  pied = el("div", "ms-pied ms-seul", '<div class="ms-pied-in"><button type="button" class="ms-btn ms-prec" id="msPrec" aria-label="Écran précédent">← <span>Précédent</span></button><button type="button" class="ms-btn ms-verif" id="msVerif">Vérifier</button><span class="ms-vide-f" id="msVide" hidden></span><button type="button" class="ms-btn ms-suiv" id="msSuiv">Suivant →</button></div>');
  D.body.appendChild(pied);
  var tCale = null; window.addEventListener("resize", function(){ if (!actif) return; clearTimeout(tCale); tCale = setTimeout(caler, 120); });
  $("#msQuitter").addEventListener("click", sortir);
  if (FORCE && DEFAUT){ $("#msQuitter").hidden = true; $("#msQuitter").style.display = "none"; }          // mission forcée : pas de retour à la page complète (un banc, lui, le garde pour comparer)
  $("#msPrec").addEventListener("click", function(){ aller(k - 1); });
  $("#msSuiv").addEventListener("click", suivant);
  $("#msVerif").addEventListener("click", verifier);
  /* la tête se recale quand le clavier y entre ou en sort, et quand sa hauteur change (un titre qui passe à deux lignes) */
  tete.addEventListener("focusin", function(){ if (actif) caler(); });
  tete.addEventListener("focusout", function(){ setTimeout(function(){ if (actif) caler(); }, 0); });
  if (window.ResizeObserver) new ResizeObserver(function(){ if (actif) caler(); }).observe(tete);
  $("#msRail").addEventListener("click", function(ev){ var b = ev.target.closest("[data-k]"); if (b) aller(+b.dataset.k); });
}
function parties(seul){ var t = []; Object.keys(parPanneau).forEach(function(id){ if (seul && id !== seul) return; parPanneau[id].forEach(function(e){ if (e.t === "partie" && e.champs.some(function(f){ return cle(f) !== undefined; })) t.push(e); }); }); return t; }
/* ═══ La barre d'étapes (Pascal, 16/11/2026 : « certaines leds n'étaient pas allumées alors que l'élève avait fait le
       parcours ») ═══
   Avant, un écran sans question ne s'allumait que s'il était AVANT l'écran en cours : revenir en arrière éteignait
   tout ce qui suivait, avancer le rallumait. Et un écran où l'on écrit, sans rien à vérifier ici, ne s'allumait jamais.
   Désormais : un écran sans question s'allume une fois dépassé, et le reste (M.loin, l'écran le plus loin atteint, par
   séance) ; une question s'allume une fois vérifiée ; répondue mais pas vérifiée, elle se cercle (« à vérifier ») ;
   un écrit s'allume une fois écrit. Jamais selon que la réponse est juste : la barre ne trahit rien.
   Audit du 17/11/2026 : « la barre emploie "fait" pour un écran visité, le tableau de bord "validé" pour une activité
   réussie ; un élève peut croire avoir réussi ». Un écran allumé se dit donc « vu », « vérifié » ou « écrit », et il
   s'allume dans la couleur neutre de la page : le vert reste aux étoiles, qui seules disent la réussite.
   Audit externe du 01/12/2026 (décision de Pascal du 03/12, « 1a ») : un saut de l'écran 1 à l'écran 6, par la barre,
   annonçait « vu » les écrans 2 à 5, jamais ouverts. « Dépassé » ne suffit donc plus : un écran sans question s'allume
   s'il a été OUVERT (M.vus, par séance) et dépassé. En avançant écran par écran, rien ne change. */
function textes(e){ var q = "textarea,input[type=text],input[type=number],input:not([type])", o = []; e.n.forEach(function(n){ if (!n.matches) return; if (n.matches(q)) o.push(n); $$(q, n).forEach(function(x){ if (o.indexOf(x) < 0) o.push(x); }); }); return o.filter(function(x){
  /* Le transfert « exercice jumeau » est dans une aide facultative ; il ne conditionne pas
     l'achèvement de la question principale. Ne pas écarter un écrit principal ou un jumeau
     placé en activité propre. Le jumeau reste sauvegardé et corrigé par l'atelier. */
  return !(x.matches("textarea[name$=__jumeau]") && x.closest("details.aide,details.aide1,details.aide2"));
}); }
function etatPas(e, j){
  var passe = j < (M.loin[panneau.id] || 0) && !!(M.vus[panneau.id] || {})[j];
  if (e.t !== "partie") return passe ? "fait" : "";
  if (M.fait[e.id]) return "fait";
  var avec = e.champs.filter(function(f){ return cle(f) !== undefined; });
  if (avec.length) return avec.every(function(f){ return lireV(f); }) ? "repondu" : "";
  if (e.dernier && e.check) return passe ? "repondu" : "";          // la vérification de la page attend son appui
  var ts = textes(e);
  /* une question à cases à cocher (le kit des ateliers : « coche tout ce qui manque ») n'a pas de valeur unique : elle
     est répondue dès qu'une case l'est. Lue comme un groupe de boutons radio, elle ne l'était jamais, et son écran
     restait éteint dans la barre, écrit et dépassé (banc_barre, B2, cinq pages du kit — 25/11/2026). */
  function repondu(f){ return !!lireV(f) || (f.tagName === "FIELDSET" && !$("input[type=radio]", f) && !!$("input[type=checkbox]:checked", f)); }
  if (e.champs.length || ts.length) return e.champs.every(repondu) && ts.every(function(x){ return net(x.value); }) ? "fait" : "";
  return passe ? "fait" : "";
}
function barre(){
  var s = ecrans[k];
  var ns = nomSeance();
  $("#msOu").innerHTML = esc(s.titre) + "<small>" + (ns ? esc(ns) + " · " : "") + "écran " + (k + 1) + " sur " + ecrans.length + "</small>";
  var ps = parties(panneau && panneau.id), gagne = ps.reduce(function(a, e){ return a + (M.etoiles[e.id] || 0); }, 0), max = ps.length * 3;
  $("#msCompte").textContent = gagne + " / " + max; $("#msJauge").style.width = (max ? Math.round(100 * gagne / max) : 0) + "%";
  $("#msGains").hidden = !max;                          // rien à gagner ici (un TP à suivre pas à pas) : pas de « ⭐ 0 / 0 »
  $("#msGains").setAttribute("aria-label", gagne + " étoiles gagnées sur " + max + " dans cette séance. Chaque écran en rapporte jusqu'à 3 : 3 sans erreur, 2 avec une erreur (deux si l'écran a trois réponses ou plus), 1 au-delà");
  $("#msGains").title = "Chaque écran rapporte jusqu'à 3 étoiles : 3 sans erreur, 2 avec une erreur (deux si l'écran a trois réponses ou plus), 1 au-delà. Ouvrir une aide ne retire rien.";
  /* un TP en mission forcée a jusqu'à 83 écrans (20/12/2026) : à 5 px d'écart, la barre dépassait 390 px — serrée au-delà de 40 */
  $("#msRail").classList.toggle("ms-dense", ecrans.length > 40);
  /* audit design du 21/12/2026 (D1) : au-delà de 20 écrans, un pas de la barre fait quelques pixels — 48 à 83 boutons que le doigt
     ne peut pas viser et que le clavier traverse un par un avant d'arriver à la consigne. La barre devient alors un dessin
     de l'avancement (des <span>, hors de l'ordre de tabulation, cachés aux lecteurs d'écran : « écran 3 sur 83 » est écrit
     juste au-dessus) ; la souris peut encore y cliquer ; on avance par « Précédent » et « Suivant ». */
  var long = ecrans.length > 20;
  $("#msRail").classList.toggle("ms-long", long);
  var railNav = $("#msRail").parentNode;                // le <nav> entier : un repère de navigation vide ne s'annonce pas
  if (long) railNav.setAttribute("aria-hidden", "true"); else railNav.removeAttribute("aria-hidden");
  $("#msRail").innerHTML = ecrans.map(function(e, j){ var et = etatPas(e, j); return '<li><' + (long ? "span" : 'button type="button"') + ' class="ms-pas' + (et ? " " + et : "") + (j === k ? " ici" : "") + '" data-k="' + j + '"' + (j === k ? ' aria-current="step"' : "") + ' aria-label="Écran ' + (j + 1) + " sur " + ecrans.length + " : " + esc(e.titre) + (et === "fait" ? (e.t !== "partie" ? ", vu" : (e.champs.some(function(f){ return cle(f) !== undefined; }) || e.check) ? ", vérifié" : ", écrit") : et === "repondu" ? ", répondu, pas encore vérifié" : "") + '"></' + (long ? "span" : "button") + '></li>'; }).join("");
  var exo = s.t === "partie", aVerifier = exo && (s.champs.some(function(f){ return cle(f) !== undefined; }) || (s.dernier && s.check));
  $("#msPrec").disabled = k === 0 && !voisine(-1);
  $("#msVerif").hidden = !aVerifier; $("#msVide").hidden = aVerifier || !exo;
  var suiv = $("#msSuiv"), fin = k === ecrans.length - 1, apres = voisine(1);
  suiv.classList.toggle("seul", !exo); suiv.hidden = fin && !apres;
  suiv.textContent = fin ? (G.attr === "aria-controls" && !G.actif ? "Exercice suivant →" : "Séance suivante →") : s.t === "intro" ? "C'est parti →" : "Suivant →";
}

/* la ressource de l'activité (schéma, tableau) accompagne chaque question : ouverte par défaut, téléphone compris
   (règles d'or n°331 et n°335, 15/11/2026 : l'élève répond le schéma sous les yeux) — et l'élève garde la main */
function ressVue(){ return M.ress === undefined ? true : M.ress; }
/* le trou de l'écran se marque dans le code qu'il complète : chaque « ▢N » du code devient une marque, la sienne
   s'allume (le texte du code ne change pas ; hors mission, rien ne se voit) */
function marquerTrou(s){
  $$(".ms-trou-ici", panneau).forEach(function(x){ x.classList.remove("ms-trou-ici"); });
  if (!s.trou) return;
  s.n.concat(s.ress || []).forEach(function(n){
    (n.matches("pre,.pytrous") ? [n] : $$("pre,.pytrous", n)).forEach(function(z){
      var marques = $$(".trou-num", z).filter(function(x){ return x.textContent.indexOf(s.trou) >= 0; });
      if (!marques.length){
        if (!z._trous){
          z._trous = true;
          var w = D.createTreeWalker(z, NodeFilter.SHOW_TEXT), t, l = [];
          while ((t = w.nextNode())) if (/▢ ?\d/.test(t.nodeValue)) l.push(t);
          l.forEach(function(t){
            var fr = D.createDocumentFragment();
            t.nodeValue.split(/(▢ ?\d+)/).forEach(function(b, j){
              if (!b) return;
              if (j % 2){ var sp = el("span", "ms-trou"); sp.textContent = b; sp.setAttribute("data-trou", b.replace(" ", "")); fr.appendChild(sp); }
              else fr.appendChild(D.createTextNode(b));
            });
            t.parentNode.replaceChild(fr, t);
          });
        }
        marques = $$('.ms-trou[data-trou="' + s.trou + '"]', z);
      }
      marques.forEach(function(x){ x.classList.add("ms-trou-ici"); });
    });
  });
}
/* ═══ La correction se voit (règle d'or n°336, 16/11/2026) ═══
   Pascal : « le mode mission ne contient pas les corrections ». Elles y étaient, repliées sous leur titre sur l'écran
   « je retiens », et passaient inaperçues. Une fois l'activité vérifiée (la dernière question a lancé la vérification
   de la page), sa correction s'ouvre d'elle-même, sur l'écran « je retiens » comme sous la dernière question. Avant,
   elle reste repliée et une ligne dit où elle est et quand elle s'ouvrira : on essaie d'abord, on se corrige ensuite. */
var CORR = "details.correction, details.corrige, details.correction-complete";
function corrections(s){ var o = []; s.n.forEach(function(n){ if (!n.matches) return; if (n.matches(CORR)) o.push(n); $$(CORR, n).forEach(function(c){ if (o.indexOf(c) < 0) o.push(c); }); }); return o; }
/* un écran qui se vérifie : des réponses connues, ou la vérification de la page sous sa dernière question */
function verifiable(e){ return e.t === "partie" && (e.champs.some(function(f){ return cle(f) !== undefined; }) || (e.dernier && !!e.check)); }
/* l'activité est vérifiée quand chacun de ses écrans qui se vérifie l'a été ; une activité sans rien à vérifier (des
   réponses écrites) ouvre sa correction dès l'écran « je retiens » : l'élève compare avec ce qu'il a écrit */
function etatActivite(A){
  var vs = ecrans.filter(function(e){ return e.t === "partie" && e.act === A && verifiable(e); });
  return !vs.length ? "ecrit" : vs.every(function(e){ return M.fait[e.id]; }) ? "verifiee" : "a-faire";
}
function ouvrirCorrections(s, A){
  var cs = corrections(s); if (!cs.length) return;
  var et = etatActivite(A), ok = et !== "a-faire";
  if (ok) cs.forEach(function(c){ if (!c._msOuverte){ c.open = true; c._msOuverte = true; } });
  var note = s._msCorNote;
  if (!note){ note = s._msCorNote = el("p", "ms-cor-note ms-seul"); cs[0].parentNode.insertBefore(note, cs[0]); s.n.push(note); ecrans.tous.push(note); }
  note.textContent = et === "verifiee" ? "✅ Ta correction est ouverte juste en dessous : compare-la avec tes réponses, une par une."
                   : et === "ecrit" ? "✅ Ta correction est ouverte juste en dessous : compare-la avec ce que tu as écrit, ligne par ligne."
                   : "🔎 La correction est juste en dessous. Réponds d'abord aux questions et vérifie : elle s'ouvrira toute seule.";
}

/* Grand écran : la figure à gauche, la question à droite (n°331, 23/12/2026) — l'une au-dessus de l'autre, la figure
   poussait la question sous le bas de l'écran. Seulement quand elles se suivent dans la page et que la figure n'est pas
   un long bandeau (une chaîne de gauche à droite garde toute la largeur). La feuille de style ne l'applique qu'à
   l'écran, dès 1 000 px : au téléphone, la figure reste au-dessus. */
function coteACote(s){
  $$(".ms-cote,.ms-cote-fig,.ms-cote-q", D).forEach(function(x){ x.classList.remove("ms-cote", "ms-cote-fig", "ms-cote-q"); });
  if (s.t !== "partie" || !s.champs.length) return;
  var q = $$(".ms-etq", panneau).filter(function(c){ return c._sets && c._sets.indexOf(s.champs[0]) >= 0; })[0] || s.champs[0], voit = function(x){ return !x.classList.contains("ms-cache") && x.getClientRects().length > 0; };
  /* une case posée SUR un dessin (bête à cornes), un schéma à compléter, un tableau : le dessin est la question, on n'y
     touche pas (23/12/2026 : la première version séparait les cases de leur bête à cornes, sept pages) */
  if (q.closest(".ms-dessin,.menus-schema,.tableau-menus,.sac,.cac,table")) return;
  for (; q && q !== panneau && panneau.contains(q); q = q.parentElement){
    if ([q].concat([].slice.call(q.parentElement.children)).some(function(x){ return /absolute|fixed/.test(getComputedStyle(x).position) && x.getClientRects().length; })) return;
    var f = q.previousElementSibling; while (f && !voit(f)) f = f.previousElementSibling;
    if (!f) continue;
    var seul = f.classList.contains("ms-dessin-seul") ? f : $(".ms-dessin-seul", f);
    if (!seul && (!visuel(f) || porteChamp(f))) continue;
    if (!seul && !f.matches("figure,img,svg,picture,.figure,.schema") || $$("figure,img,svg,canvas,object,table", f).filter(function(x){ return !x.closest("figure figure,svg svg,figure svg svg") && x.getBoundingClientRect().height >= 60 && !x.matches("figure"); }).length > 1) return;
    var o = seul || f, m = o.matches("img,svg,canvas,object") ? o : $("img,svg,canvas,object", o); if (!m) return;
    if (m.tagName === "IMG" && !m.naturalWidth && !m.complete) m.addEventListener("load", function(){ if (ecrans[k] === s) coteACote(s); }, { once:true });
    var bo = m.getBoundingClientRect(), L = m.naturalWidth || bo.width, H = m.naturalHeight || bo.height;
    if (!L || !H || L / H > 1.9 || !/^(block|flow-root)$/.test(getComputedStyle(q.parentElement).display)) return;
    q.parentElement.classList.add("ms-cote"); f.classList.add("ms-cote-fig"); q.classList.add("ms-cote-q"); return;
  }
}

/* ═══ Montrer un écran : tout ce qui n'en fait pas partie se cache (à l'écran seulement) ═══ */
function vide(s){ return (s.t === "carte" || s.t === "retenir") && s.n.every(function(n){ return !n.offsetParent || (!net(n.innerText) && !$("img,svg,canvas,video,iframe,object,input,textarea,select", n)); }); }
function montrer(haut){
  var s = ecrans[k], vis = [];
  if (s.t === "retenir" && s.act) ouvrirCorrections(s, s.act);
  s.n.forEach(function(n){ vis.push(n); for (var p = n.parentNode; p && p !== panneau && panneau.contains(p); p = p.parentNode) vis.push(p); });
  if (s.t === "partie" && s.ress.length && ressVue()) s.ress.forEach(function(n){ vis.push(n); for (var p = n.parentNode; p && p !== panneau && panneau.contains(p); p = p.parentNode) vis.push(p); });
  /* le dessin seul d'un bloc déjà rempli (n°331) : le bloc se montre, tout ce qui n'est pas le dessin se tait */
  $$(".ms-tait", D).forEach(function(n){ n.classList.remove("ms-tait"); });
  $$(".ms-dessin-seul", D).forEach(function(n){ n.classList.remove("ms-dessin-seul"); n.removeAttribute("inert"); });
  (s.dessin || []).forEach(function(c){
    var f = c.hasAttribute("data-schema-pour") ? c : $$("figure,.ms-dessin,canvas", c)[0]; if (!f) return;
    if (f === c) while (c.parentNode !== s.act && s.act.contains(c.parentNode)) c = c.parentNode;          // le document que la page désigne : seul dans son bloc
    for (var p = f; p && p !== panneau && panneau.contains(p); p = p.parentNode) if (vis.indexOf(p) < 0) vis.push(p);
    f.classList.add("ms-dessin-seul"); if ($("button,select,input,textarea,[tabindex]", f)) f.setAttribute("inert", "");
    for (var q = f; q !== c; q = q.parentNode) [].forEach.call(q.parentNode.children, function(x){ if (x !== q && !vis.some(function(v){ return x === v || x.contains(v); })) x.classList.add("ms-tait"); });      // jamais la question elle-même
  });
  ecrans.tous.forEach(function(n){ n.classList.toggle("ms-cache", vis.indexOf(n) < 0); });
  horsPanneaux().forEach(function(n){ if (ecrans.tous.indexOf(n) < 0) n.classList.add("ms-cache"); });      // la clôture rangée après les panneaux : au dernier seulement
  var ouv = $("#ouverture"); if (ouv) ouv.classList.toggle("ms-cache", !s.ouverture);
  /* « l'éditeur Python est intégré à l'activité » ne se dit que là où on le voit : sur les écrans de prédiction,
     qui viennent avant lui, l'annonce se tait (17/11/2026) */
  var edIci = s.n.some(function(n){ return n.matches && (n.matches(".editeur-py") || !!$(".editeur-py", n)); });
  $$(".activite-en-ligne", panneau).forEach(function(b){
    var A = b.closest(".activite, .act, .card, .carte, section"); if (!A || !$(".editeur-py", A)) return;
    b.classList.toggle("ms-sans-outil", !edIci);
  });
  if (s.ressBtn) s.ressBtn.textContent = ressVue() ? "📎 Masquer la ressource de l'activité" : "📎 Revoir la ressource de l'activité";
  coteACote(s);
  $$(".ms-etq", panneau).forEach(peindre); peindreRetour(s); bilan(s); marquerTrou(s);
  if (ecrans.length > 1 && vide(s)){ ecrans.splice(k, 1); k = Math.min(k, ecrans.length - 1); return montrer(haut); }
  if (!G.onglet){ var bout = k === ecrans.length - 1 && !voisine(1); $$(".page-suivante").forEach(function(x){ x.classList.toggle("ms-montre", bout && !x.closest(G.panneau)); }); }
  if (G.lecture) D.body.classList.toggle("ms-suite", k > 0);
  /* TP à phases : un écran fait des cartes rattachées (hors de la phase) ne montre pas la phase vide autour */
  if (G.phases) panneau.classList.toggle("ms-cache", !s.n.some(function(n){ return panneau.contains(n); }));          // passé le premier écran, la question de la page et sa barre d'outils attendent
  M.loin[panneau.id] = Math.max(M.loin[panneau.id] || 0, k); (M.vus[panneau.id] = M.vus[panneau.id] || {})[k] = 1;
  barre(); caler(); M.k[panneau.id] = k; ecrire(); niveaux();
  /* l'écran qui ouvre la séquence commence par son ouverture dépliée — « 🎯 Avant de commencer : trois choses à lire »
     (n°337), la situation, la problématique — et non par la tête de la mission, plus bas : l'élève lit avant de faire
     (17/11/2026 ; avant, ce premier écran défilait de 3 000 à 5 500 px au-delà de l'ouverture). Repliée (« 📖 Rappel »,
     dès la séance 2), l'ouverture ne tient qu'une ligne : l'écran commence à la tête de la mission, comme avant.
     Une page sans volet d'ouverture (les pages engendrées de 3e_C9.2) : la carte seule, à la première séance de la page. */
  var ouvr = $("#ouverture"), carte = $("#trois-lignes"), premier = panneau === $(G.panneau);
  var debut = (ouvr && ouvr.open && ouvr.offsetParent) ? ouvr : (!ouvr && premier && carte && carte.offsetParent) ? carte : null;
  /* l'ouverture n'est un début que si elle est AVANT la barre : rangée après elle (la carte « Avant de commencer » d'un
     TP à phases, posée sous la barre), elle passerait sous la barre collée en haut — on part de la barre (26/11/2026) */
  if (debut && tete && !(debut.compareDocumentPosition(tete) & Node.DOCUMENT_POSITION_FOLLOWING)) debut = null;
  var cible = (s.ouverture && debut) ? debut : ancre;
  /* la ligne des compétences (règle d'or n°390, 11/12/2026) : le premier écran de la page la montre. Dans une page à
     volet, elle est la tête de l'ouverture ; dans une page sans volet (QCM, TP, pages engendrées de 3e_C9.2), elle est
     au-dessus de la carte « Avant de commencer » ou de la tête de la mission, qui la faisaient défiler hors de l'écran.
     Au premier écran de la première séance, on part d'elle quand elle précède la cible (et la barre collée en haut). */
  var ligne = $(".badges");
  if (k === 0 && premier && ligne && ligne.offsetParent && (ligne.compareDocumentPosition(cible) & Node.DOCUMENT_POSITION_FOLLOWING)
      && (!tete || (ligne.compareDocumentPosition(tete) & Node.DOCUMENT_POSITION_FOLLOWING))) cible = ligne;
  /* … et le titre de la page au-dessus d'elle (règle d'or n°4 : le titre d'abord ; révision du 20/12/2026 : le premier
     écran d'une séquence ouvrait sous son <h1>, l'élève ne lisait jamais le nom de sa séquence) */
  var h1 = $("h1");
  if (k === 0 && premier && h1 && h1.offsetParent && (h1.compareDocumentPosition(cible) & Node.DOCUMENT_POSITION_FOLLOWING)
      && (!tete || (h1.compareDocumentPosition(tete) & Node.DOCUMENT_POSITION_FOLLOWING))
      && cible.getBoundingClientRect().top - h1.getBoundingClientRect().top < 400) cible = h1;
  if (haut){ var y = Math.max(0, cible.getBoundingClientRect().top + window.scrollY - (basNav ? Math.max(52, basNav + 8) : $("#navharm") && window.innerHeight > 500 ? 52 : 8)); try { window.scrollTo({ top:y, behavior:"instant" }); } catch (e) { window.scrollTo(0, y); } }
}
/* Les titres d'un écran se lisent sans sauter de niveau (audit du jardin connecté, 19/11/2026) : le titre d'écran est
   de niveau 2 ; un titre de l'écran ne descend que d'un niveau à la fois — « a) » (h4) sous le titre de l'activité (h2)
   s'annonce au niveau 3. Seul le niveau annoncé change (aria-level), pas la balise ; il revient en quittant la mission. */
/* Un titre peut porter déjà son niveau annoncé (`aria-level`) : les exercices du kit incrustés dans une séquence le
   reçoivent de leur générateur depuis le 25/11/2026 (« les titres incrustés suivent la séquence »). C'est ce niveau-là
   qu'on lit, et qu'on rend en quittant la mission (`data-ms-niveau` le garde). Ne lire que la balise laissait passer un
   saut de 3 à 5 dans l'écran d'un exercice incrusté (banc_generique, quatre séquences du thème 1). */
function niveaux(){
  $$("[data-ms-niveau]").forEach(function(h){ var o = h.getAttribute("data-ms-niveau"); if (o) h.setAttribute("aria-level", o); else h.removeAttribute("aria-level"); h.removeAttribute("data-ms-niveau"); });
  if (!actif || !panneau) return;
  var avant = 2;
  $$("h2,h3,h4,h5,h6", panneau).forEach(function(h){
    if (!h.getClientRects().length) return;
    var a = h.getAttribute("aria-level"), n = +(a || h.tagName.charAt(1)), v = Math.min(n, avant + 1);
    if (v !== n){ h.setAttribute("data-ms-niveau", a || ""); h.setAttribute("aria-level", String(v)); }
    avant = v;
  });
}
D.addEventListener("toggle", function(){ if (actif) niveaux(); }, true);
function aller(j){
  if (j < 0){ var av = voisine(-1); if (av){ M.k[av] = 1e9; ouvrir(av); } return; }
  if (j >= ecrans.length) return;
  k = j; sel = null; reprendre(); montrer(true);
}
function suivant(){
  if (k < ecrans.length - 1) return aller(k + 1);
  var apres = voisine(1); if (apres){ M.loin[panneau.id] = ecrans.length; M.k[apres] = 0; ouvrir(apres); }
}
function synchroniser(){
  sel = null;
  panneau = panneauActif(); if (!panneau) return;
  ecrans = parPanneau[panneau.id] || (parPanneau[panneau.id] = construire(panneau));
  k = Math.min(Math.max(0, M.k[panneau.id] || 0), ecrans.length - 1);
  montrer(true);
}

/* ═══ Vérifier une partie : les réponses justes restent ; une étiquette fausse retourne dans la réserve ═══
   Contre le tâtonnement (essayer jusqu'à ce que ça passe, sans lire) :
   · les erreurs se comptent réponse par réponse, pas par appui sur « Vérifier » : ce sont elles qui font les étoiles ;
   · après une erreur, « Vérifier » souffle deux secondes — le temps de relire ;
   · au deuxième essai manqué sur le même écran, le coup de pouce de l'activité s'ouvre ; au quatrième, le second. */
var souffle = 0, minuterie = null;
function reprendre(){ souffle = 0; if (minuterie){ clearTimeout(minuterie); minuterie = null; } var b = $("#msVerif"); if (b){ b.removeAttribute("aria-disabled"); b.textContent = "Vérifier"; } }
function souffler(){ var b = $("#msVerif"); souffle = Date.now() + 2000; b.setAttribute("aria-disabled", "true"); b.textContent = "Relis d'abord…"; if (minuterie) clearTimeout(minuterie); minuterie = setTimeout(reprendre, 2000); }
function coupDePouce(s, niveau){
  var a = s.n.filter(function(c){ return c.matches && c.matches("details.aide1,details.aide2,details.aide"); }), d = a[Math.min(niveau, a.length) - 1];
  if (!d) return " Relis la consigne, puis réessaie.";
  var deja = d.open; d.open = true; d.classList.add("ms-pousse");
  return deja ? " Relis le coup de pouce ouvert juste en dessous, puis réessaie." : " Un coup de pouce vient de s'ouvrir juste en dessous : lis-le, puis réessaie.";
}
function dire(s, ton, html, n, liste, fin){ s.msg = html ? { ton:ton, html:html, n:n, liste:liste || [], fin:fin || "" } : null; peindreRetour(s); if (html && s.retour.scrollIntoView) s.retour.scrollIntoView({ block:"nearest" }); }
function peindreRetour(s){
  if (!s.retour) return; var m = s.msg; s.retour.className = "ms-retour ms-seul" + (m && m.ton ? " " + m.ton : "");
  s.retour.innerHTML = m ? (m.n ? etoiles(m.n) : "") + '<div class="ms-retour-t"><p>' + m.html + "</p>" + (m.liste && m.liste.length ? '<ul class="ms-pq">' + m.liste.map(function(x){ return "<li>" + x + "</li>"; }).join("") + "</ul>" : "") + (m.fin ? "<p>" + m.fin + "</p>" : "") + "</div>" : "";
}
/* Le pourquoi d'une erreur, écrit dans la page : `data-pourquoi` sur la proposition choisie (pourquoi elle ne convient
   pas), sinon `data-indice` sur la question (ce qu'elle demande). Jamais la bonne réponse. */
function raison(f, seule){
  var r = f.tagName === "SELECT" ? f.selectedOptions[0] : $("input[type=radio]:checked", f), pq = (r && r.getAttribute("data-pourquoi")) || f.getAttribute("data-indice");
  if (!pq){ var pn = G.kit ? parNom()[nomDe(f)] : null; pq = pn ? (pn.retours[lireV(f)] || pn.indice) : ""; }          // le pourquoi d'un atelier : dans ses données
  if (!pq) return "";
  if (f.classList.contains("ms-origine")) return "<b>« " + esc(lireV(f)) + " »</b> ne va pas avec « " + esc(intitule(f)) + " ». " + esc(pq);
  var t = intitule(f);          // l'intitulé de la question, puis son pourquoi : deux phrases, pas une seule
  return seule ? esc(pq) : "<b>" + esc(t) + (/[?!.»]$/.test(t) ? "" : "\u00a0:") + "</b> " + esc(pq);
}
function marquer(f, ok){
  f.classList.toggle("ms-juste", ok === true); f.classList.toggle("ms-faux", ok === false);
  if (f.tagName !== "SELECT") return;
  var m = f._msMarque; if (!m){ m = f._msMarque = el("span", "ms-marque ms-seul"); m.setAttribute("aria-live", "polite"); f.parentNode.insertBefore(m, f.nextSibling); }
  m.textContent = ok === true ? "✓ juste" : ok === false ? "✗ à revoir" : ""; m.className = "ms-marque ms-seul" + (ok === true ? " juste" : ok === false ? " faux" : "");
}
function verifier(){
  var s = ecrans[k]; if (s.t !== "partie" || Date.now() < souffle) return;
  var avec = s.champs.filter(function(f){ return cle(f) !== undefined; }), vides = avec.filter(function(f){ return !lireV(f); }).length;
  if (vides){ dire(s, "", "Il reste " + vides + " question" + (vides > 1 ? "s" : "") + " sans réponse. Réponds à tout avant de vérifier."); return; }
  sel = null;
  var gain = 0;
  if (avec.length){
    var fautes = avec.filter(function(f){ return lireV(f) !== cle(f); });
    avec.forEach(function(f){ marquer(f, lireV(f) === cle(f)); });
    if (fautes.length){
      M.essais[s.id] = (M.essais[s.id] || 0) + 1; M.erreurs[s.id] = (M.erreurs[s.id] || 0) + fautes.length; ecrire();
      var justes = avec.length - fautes.length, enEtq = fautes.filter(function(f){ return f.classList.contains("ms-origine"); }), essais = M.essais[s.id];
      var seule = avec.length === 1, raisons = fautes.map(function(f){ return raison(f, seule); }).filter(Boolean);
      var debut = seule || !justes ? "Pas encore." : "Pas encore. " + justes + " réponse" + (justes > 1 ? "s justes restent" : " juste reste") + " en place.";
      debut += enEtq.length ? " " + enEtq.length + " étiquette" + (enEtq.length > 1 ? "s retournent" : " retourne") + " dans la réserve." : "";
      var suite = essais >= 2 ? coupDePouce(s, essais >= 4 ? 2 : 1).trim() : raisons.length ? "Corrige, puis vérifie de nouveau." : "Relis la consigne, puis réessaie.";
      if (seule && raisons.length) dire(s, "encore", debut + " " + raisons[0], 0, [], suite); else dire(s, "encore", debut, 0, raisons, suite);
      souffler();
      $$(".ms-etq", panneau).forEach(function(comp){
        if (comp._sets.some(function(f){ return enEtq.indexOf(f) >= 0; }) && !comp._propositions){ comp._propositions = true; comp._fonduReserve = true; }
        peindre(comp);
      });
      setTimeout(function(){ enEtq.forEach(function(f){ if (f.classList.contains("ms-faux")){ ecrireV(f, null); f.classList.remove("ms-faux"); saisie(f); } }); if (actif) $$(".ms-etq", panneau).forEach(peindre); }, 950);
      return;
    }
    /* 3 étoiles : aucune erreur · 2 : une erreur (deux sur un jeu de trois réponses ou plus) · 1 : au-delà.
       Ouvrir une aide ne retire rien. */
    var err = M.erreurs[s.id] || 0, n = !err ? 3 : err <= (avec.length >= 3 ? 2 : 1) ? 2 : 1, avant = M.etoiles[s.id] || 0;
    M.etoiles[s.id] = Math.max(avant, n); gain = M.etoiles[s.id] - avant;
    /* la règle des étoiles se dit au moment où elles tombent (audit du jardin connecté, 19/11/2026) */
    dire(s, "ok", n === 3 ? "Tout est juste, du premier coup : 3 étoiles sur 3." : "Tout est juste. Tu as corrigé tes erreurs : c'est comme ça qu'on apprend. " + (n === 2 ? "2 étoiles sur 3" : "1 étoile sur 3") + " : " + (err === 1 ? "une erreur" : err + " erreurs") + " en route.", n);
  } else dire(s, "", "C'est noté. Lis le message de la vérification ci-dessous.");
  M.fait[s.id] = true; ecrire();
  if (s.dernier && s.check){          // la vérification de la page : c'est elle qui valide l'activité — son message se lit au-dessus de la barre
    boutonDe(s.check).click();
    if (s.fb && net(s.fb.textContent) && s.fb.scrollIntoView){ s.fb.classList.add("ms-message"); s.fb.scrollIntoView({ block:"nearest" }); }
  }
  if (s.act) ouvrirCorrections(s, s.act);          // une correction posée sous la question s'ouvre aussi (n°336)
  $$(".ms-etq", panneau).forEach(peindre); barre();
  if (gain){ var b = el("span", "ms-gain"); b.textContent = "+" + gain; $("#msGains").appendChild(b); setTimeout(function(){ b.remove(); }, 1600); }
  $("#msSuiv").focus({ preventScroll:true });
}

/* Au bilan de la séquence : les étoiles gagnées, au-dessus de l'auto-positionnement — qui reste le choix de l'élève */
/* la séance qui porte la première question pas encore réussie, nommée comme son onglet ; "" si on ne sait pas la nommer */
function premiereAFaire(){
  var ids = Object.keys(parPanneau);
  for (var i = 0; i < ids.length; i++){
    if (!parties(ids[i]).some(function(e){ return !M.fait[e.id]; })) continue;
    var o = G.onglet ? $$(G.onglet).filter(function(x){ return G.de(x) === ids[i]; })[0] : null, m = /^seance-(\d+)$/.exec(ids[i]);
    return o ? nomOnglet(o) : m ? "Séance " + m[1] : "";
  }
  return "";
}
/* La carte du bilan de la séquence. Le mode la reconnaissait à son identifiant (« bilan ») ou à son positionnement
   (`#je-me-positionne`, `fieldset.positionnement`) : 22 séquences sur 56 n'ont ni l'un ni l'autre, et n'avaient donc
   jamais de « Ta mission : … » (relevé du 20/11/2026). À défaut de ces marques, c'est la DERNIÈRE carte dont le titre
   dit « bilan » (« 🪞 Mon bilan personnel », « 🏁 Bilan de la séquence ») : une seule par page. */
var _bilanParTitre;
function bilanParTitre(){
  if (_bilanParTitre !== undefined) return _bilanParTitre;
  var marque = false, c = null;
  Object.keys(parPanneau).forEach(function(id){ parPanneau[id].forEach(function(e){
    var n = e.t === "carte" ? e.n[0] : null;
    /* TP à phases : la phase dont le titre dit « bilan » porte le bilan de la mission */
    if (G.phases && n && n.nodeType === 1 && n.matches("h2") && /\bbilan\b/i.test(n.textContent) && n.parentNode.matches(G.panneau)){ c = n.parentNode; return; }
    if (!n || n.nodeType !== 1 || n.matches("h2,h3,h4")) return;
    if (n.id === "bilan" || $("#je-me-positionne, fieldset.positionnement", n)) marque = true;
    else if (/\bbilan\b/i.test(e.titre || "") && $("h2,h3", n)) c = n;
  }); });
  return (_bilanParTitre = marque ? null : c);
}
function bilan(s){
  if (G.lecture) return;                                    // un document à lire n'a pas de mission à faire le bilan
  if ((s.t !== "carte" && s.t !== "intro") || !s.n[0] || s.n[0].nodeType !== 1) return;
  /* la carte que montre l'écran : le nœud lui-même ; ou, quand la carte du bilan porte une activité (« Où en es-tu ? » de
     4e_C6.2), le parent de son titre — l'écran n'en montre alors que le début, et il est de type « intro » */
  var titre = s.n[0].matches("h2,h3,h4"), C = titre ? s.n[0].parentNode : s.n[0];
  if (s.t === "intro" ? !(titre && C.id === "bilan") : !(C.id === "bilan" || $("#je-me-positionne, fieldset.positionnement", C) || C === bilanParTitre())) return;
  /* Une page sans question que le mode vérifie (réponses tapées, TP à suivre pas à pas) n'a pas d'étoiles à compter :
     pas de « Ta mission : 0 étoile sur 0 » au bilan, comme la barre ne montre pas « ⭐ 0 / 0 » (Pascal, 05/12/2026,
     sur « Bit par bit », 3e_C4.5 ; même encart vide sur tp_mbot2_python et tp_algorigrammes_domotique). */
  if (!parties().length) return;
  var b = s._msBilan || $(".ms-bilan", C);
  if (!b){
    b = el("div", "ms-bilan ms-seul");
    if (titre){ C.insertBefore(b, s.n[0].nextSibling); s.n.push(b); ecrans.tous.push(b); }          // il suit l'écran de son titre, pas ceux des activités de la carte
    else { var h = $("h2,h3", C); if (h) h.parentNode.insertBefore(b, h.nextSibling); else C.insertBefore(b, C.firstChild); }
  }
  s._msBilan = b;
  /* « Ton positionnement, ci-dessous » ne se dit que si la carte en porte un (des choix à cocher, ou le mot lui-même) */
  var positionne = !!$("#je-me-positionne, fieldset.positionnement, input[type=radio], select", C) || /positionn/i.test(C.textContent);
  var ps = parties(), gagne = ps.reduce(function(a, e){ return a + (M.etoiles[e.id] || 0); }, 0), faites = ps.filter(function(e){ return M.fait[e.id]; }).length;
  var corrigees = ps.reduce(function(a, e){ return a + (M.fait[e.id] ? (M.erreurs[e.id] || 0) : 0); }, 0);
  /* Tant qu'il reste des questions, le bilan le dit et nomme la séance où reprendre (audit du jardin de 4e, 20/11/2026 :
     après une seule question réussie, l'élève lisait au bilan un texte de fin de séquence et pouvait se croire arrivé). */
  var reste = ps.length - faites, ou = reste ? premiereAFaire() : "";
  b.innerHTML = "<p><b>Ta mission : " + gagne + " étoile" + (gagne > 1 ? "s" : "") + " sur " + (ps.length * 3) + "</b> — " + faites + " question" + (faites > 1 ? "s" : "") + " réussie" + (faites > 1 ? "s" : "") + " sur " + ps.length + ".</p>" + (reste ? '<p class="ms-reste">⏳ <b>Ta mission n\'est pas finie</b> : il te reste ' + reste + " question" + (reste > 1 ? "s" : "") + (ou ? ". La prochaine t'attend ici : " + esc(ou) : "") + ".</p>" : "") + (corrigees ? "<p>En route, tu as corrigé " + corrigees + " erreur" + (corrigees > 1 ? "s" : "") + " : c'est comme ça qu'on apprend.</p>" : "") + "<p>Trois étoiles : juste du premier coup." + (positionne ? " Ton positionnement, ci-dessous, c'est toi qui le choisis." : "") + "</p>";
}

/* ═══ Entrer, sortir ═══ */
function entrer(){
  if (!construit){
    $$(G.panneau).forEach(function(P){ parPanneau[P.id] = construire(P); });
    Object.keys(parPanneau).forEach(function(id){ parPanneau[id].forEach(function(e){            // ce qui était réussi le reste
      if (e.t === "partie" && M.fait[e.id]) e.champs.forEach(function(f){ if (cle(f) !== undefined && lireV(f) === cle(f)) marquer(f, true); }); }); });
    construit = true;
  }
  /* ce qui a été réussi en page complète (toutes les réponses justes, ou la vérification de la page passée) compte comme
     fait : l'élève qui sort du mode, travaille dans la page puis revient retrouve sa barre allumée. Lu à l'entrée
     seulement, jamais pendant la mission : la barre ne dit pas si une réponse en cours est juste. */
  Object.keys(parPanneau).forEach(function(id){ parPanneau[id].forEach(function(e){
    if (e.t !== "partie" || M.fait[e.id]) return;
    var avec = e.champs.filter(function(f){ return cle(f) !== undefined; });
    if (avec.length ? avec.every(function(f){ return lireV(f) === cle(f); }) : (e.dernier && e.fb && /(^|\s)ok(\s|$)/.test(e.fb.className))) M.fait[e.id] = true;
  }); });
  actif = true; M.on = true; D.body.classList.add("ms"); voirRevenir(); caler();
  if (!G.onglet && !panneauActif()) ((M.ici && $(G.panneau + '[id="' + M.ici + '"]')) || $(G.panneau)).classList.add(G.actif);
  synchroniser();
}
function sortir(){
  if (G.phases) $$(G.panneau).forEach(function(P){ P.classList.remove("ms-cache"); });
  $$(".ms-dessin-seul", D).forEach(function(n){ n.classList.remove("ms-dessin-seul"); n.removeAttribute("inert"); });
  $$(".ms-tait", D).forEach(function(n){ n.classList.remove("ms-tait"); });
  actif = false; M.on = false; ecrire(); D.body.classList.remove("ms"); D.body.classList.remove("ms-suite"); voirRevenir(); degager();
  niveaux();
  var ouv = $("#ouverture"); if (ouv) ouv.classList.remove("ms-cache");
  bMission.focus({ preventScroll:true }); bMission.scrollIntoView({ block:"center" });
}

/* ═══ Les gestes sur les étiquettes : toucher, glisser, clavier ═══ */
function sousPointeur(ev){ var x = D.elementFromPoint(ev.clientX, ev.clientY); return x && x.closest(".ms-cible:not(:disabled)"); }
D.addEventListener("click", function(ev){
  if (!actif) return;
  /* une séquence découpée en pages : qui passe à la page suivante en mission y arrive en mission */
  if (ev.target.closest(".page-suivante a[href], a.seance-tab[href]")){ try { sessionStorage.setItem("mission:suite", "1"); } catch (e) {} return; }
  var r = ev.target.closest("[data-ms=ress]"); if (r){ M.ress = !ressVue(); montrer(false); return; }
  if (glisse) return;
  var voir = ev.target.closest("[data-ms-voir-propositions]");
  if (voir){ var cp = voir.closest(".ms-etq");
    cp._propositions = !cp._propositions; cp._reserveManuelle = cp._propositions; cp._fonduReserve = cp._propositions;
    if (!cp._propositions && sel && sel.comp === cp) sel = null;
    peindre(cp); $('[data-ms-voir-propositions]', cp).focus({preventScroll:true}); return;
  }
  var vider = ev.target.closest("[data-ms-vider]");
  if (vider){ var cv = vider.closest(".ms-etq"), iv = sel && sel.comp === cv ? sel.i : undefined;
    if (iv !== undefined){ poser(cv, iv, null); sel = null; peindre(cv); var bv = $('[data-i="' + iv + '"]', cv); if (bv) bv.focus({preventScroll:true}); }
    return;
  }
  var lab = ev.target.closest(".ms-lab");
  if (lab){ var comp = lab.closest(".ms-etq"), j = +lab.dataset.j;
    if (!comp._propositions) return;
    if (sel && sel.comp === comp && sel.i !== undefined){
      var ic = sel.i; poser(comp, ic, comp._libs[j]); sel = null;
      if (!comp._reserveManuelle) comp._propositions = false;
      peindre(comp);
      var bc = $('[data-i="' + ic + '"]', comp); if (bc) bc.focus({preventScroll:true});
    } else { sel = (sel && sel.comp === comp && sel.j === j) ? null : { comp:comp, j:j }; peindre(comp); }
    return;
  }
  var c = ev.target.closest(".ms-cible"); if (c && !c.disabled){ var co = c.closest(".ms-etq"), i = +c.dataset.i;
    if (sel && sel.comp === co && sel.j !== undefined){ poser(co, i, co._libs[sel.j]); sel = null; }
    else { sel = sel && sel.comp === co && sel.i === i ? null : { comp:co, i:i };
      if (sel && !co._propositions){ co._propositions = true; co._fonduReserve = true; }
    }
    peindre(co); }
});
D.addEventListener("input", function(){ if (actif && ecrans[k] && ecrans[k].t === "partie") barre(); });
D.addEventListener("change", function(ev){      // une réponse changée à la main n'est plus ni juste ni fausse : elle se revérifie
  if (!actif || !ev.isTrusted) return; var f = ev.target.closest && ev.target.closest(CHAMP);
  if (f && !f.classList.contains("ms-origine")) marquer(f, null); });
D.addEventListener("pointerdown", function(ev){
  if (!actif) return; var src = ev.target.closest(".ms-lab, .ms-cible.pleine"); if (!src || src.disabled) return;
  if (ev.pointerType === "touch" && src.classList.contains("ms-cible")) return;      // au doigt : toucher la case la sélectionne ; glisser fait défiler la page
  var comp = src.closest(".ms-etq"), depuis = src.dataset.i !== undefined ? +src.dataset.i : null;
  g = { x:ev.clientX, y:ev.clientY, id:ev.pointerId, src:src, comp:comp, depuis:depuis, val: depuis !== null ? lireV(comp._sets[depuis]) : comp._libs[+src.dataset.j], f:null };
});
window.addEventListener("pointermove", function(ev){
  if (!g || ev.pointerId !== g.id) return;
  if (!g.f){ if (Math.hypot(ev.clientX - g.x, ev.clientY - g.y) < 8) return; g.f = el("div", "ms-fantome"); g.f.textContent = g.val; D.body.appendChild(g.f); g.src.classList.add("part"); }
  g.f.style.transform = "translate(" + ev.clientX + "px," + ev.clientY + "px) translate(-50%,-65%) rotate(-2deg)";
  $$(".ms-cible.vise").forEach(function(x){ x.classList.remove("vise"); });
  var c = sousPointeur(ev); if (c && c.closest(".ms-etq") === g.comp) c.classList.add("vise");
});
function lache(ev, annule){
  if (!g || ev.pointerId !== g.id) return; var d = g; g = null; if (!d.f) return;
  d.f.remove(); glisse = true; setTimeout(function(){ glisse = false; }, 0);
  var c = annule ? null : sousPointeur(ev);
  if (c && c.closest(".ms-etq") === d.comp){ var i = +c.dataset.i; if (d.depuis !== null && d.depuis !== i) poser(d.comp, d.depuis, null); poser(d.comp, i, d.val); }
  else if (d.depuis !== null && !annule) poser(d.comp, d.depuis, null);
  sel = null; peindre(d.comp);
}
window.addEventListener("pointerup", function(ev){ lache(ev, false); });
window.addEventListener("pointercancel", function(ev){ lache(ev, true); });

/* pour les bancs : la réponse que le mode retient pour un groupe, et l'écran en cours */
D.documentElement._mission = { cle: cle, parties: function(){ return construit ? parties().length : null; }, gabarit: function(){ return G ? { P:G.panneau, T:G.onglet, A:G.actif || null, de:G.attr || null, actif:selActif(), page:!!G.page, kit:!!G.kit, phases:!!G.phases, lecture:!!G.lecture } : null; },
  /* TP à phases : les cartes hors des phases que montre la phase `id` (« Avant de commencer », le Bonus…) */
  rattaches: function(id){ var P = D.getElementById(id); if (!G || !G.phases || !P) return []; var R = rattaches(P); return R.avant.concat(R.apres); }, ecran: function(){ var s = ecrans[k]; return s ? { t:s.t, id:s.id || "", dernier:!!s.dernier, check:!!s.check, fb:s.fb ? s.fb.id || "" : null } : null; } };
function init(){
  /* une page montrée dans un cadre (la figure « pièce par pièce » dans l'écran de sa séquence) : la séquence est déjà en
     mission ; une seconde barre dans le cadre ferait doublon. Le mode ne s'allume que sur la page ouverte seule. */
  try { if (window.self !== window.top) return; } catch (e) { return; }
  G = gabarit(); if (!G) return;                                    // gabarit non reconnu : la page reste telle quelle
  if (G.kit) CHECK = CHECK_BASE + ", [data-exo] button.verifier";
  /* un groupe de boutons radio sans identifiant (ateliers) en reçoit un, tiré du nom de ses boutons : c'est par lui
     que les bancs désignent une question. Rien d'autre ne le lit. */
  if (G.kit) $$(G.panneau).forEach(function(P){ $$("fieldset.qcm-groupe:not([id])", P).forEach(function(f){ var nm = nomDe(f); if (nm && !D.getElementById("ms-q-" + nm)) f.id = "ms-q-" + nm; }); });
  garde = !!$(SIEN);
  lire();
  /* « Effacer ma sauvegarde » efface aussi la mission : sur un poste partagé, l'élève suivant ne trouve ni les
     étoiles ni l'écran du précédent. La page efface sa clé puis se recharge ; on le voit ici à sa clé absente. */
  /* « Effacer ma sauvegarde » : la page retire sa clé (ou vide tout) puis se recharge. Certaines pages réécrivent leur clé
     dès le chargement, avant ce script : le geste d'effacer est donc repéré au moment où il a lieu (marque de session). */
  var efface = false; try { efface = sessionStorage.getItem("mission:efface") === "1"; sessionStorage.removeItem("mission:efface"); } catch (e) {}
  try { if (efface || (typeof KEY === "string" && localStorage.getItem(KEY) === null && (M.vu || Object.keys(M.etoiles).length || Object.keys(M.fait).length || Object.keys(M.k).length || Object.keys(M.erreurs).length))){ M = { v:1, on:((efface || M.vu) ? DEFAUT : M.on), k:{}, essais:{}, erreurs:{}, etoiles:{}, fait:{}, loin:{}, vus:{} }; ecrire(); } } catch (e) {}
  chrome();
  /* la séance change (onglet, bouton « séance suivante », lien vers une ancre) : le mode suit le panneau ouvert */
  function suivre(){ if (actif && panneauActif() !== panneau) synchroniser(); }
  if (G.onglet) $$(G.onglet).forEach(function(o){ o.addEventListener("click", function(){ setTimeout(suivre, 0); }); });
  if (window.MutationObserver){ var obs = new MutationObserver(suivre); $$(G.panneau).forEach(function(P){ obs.observe(P, { attributes:true, attributeFilter:["class", "hidden"] }); }); }
  /* un lien de la page vers une ancre que le mode cache (un sommaire, « voir l'étape 3 ») mène à son écran */
  D.addEventListener("click", function(ev){
    if (!actif || !ev.target.closest) return;
    var a = ev.target.closest('a[href^="#"]'); if (!a || a.getAttribute("href").length < 2) return;
    var but = null; try { but = D.getElementById(decodeURIComponent(a.getAttribute("href").slice(1))); } catch (e) {}
    if (but && location.hash === a.getAttribute("href") && but.closest(G.panneau) && but.closest(G.panneau) !== panneau){ ev.preventDefault(); versAncre(location.hash.slice(1)); return; }   // le même lien une deuxième fois : l'adresse ne change pas, le navigateur ne dit rien
    if (!but || !panneau || !panneau.contains(but) || but.getClientRects().length) return;
    for (var j = 0; j < ecrans.length; j++){
      if (ecrans[j].n.some(function(n){ return n === but || (n.contains && n.contains(but)) || (but.contains && but.contains(n)); })){ ev.preventDefault(); aller(j); try { but.scrollIntoView({ block:"start" }); } catch (e) {} return; }
    }
  });
  var suite = false; try { suite = sessionStorage.getItem("mission:suite") === "1"; sessionStorage.removeItem("mission:suite"); } catch (e) {}
  if (OUVRIR && DEFAUT) M.on = true;          // mission forcée, ou une séquence : même après un « Page complète »
  if (M.on || suite) entrer();
  /* une page ouverte par « page.html#ancre » : l'écran de l'ancre, et l'ancre en haut, sous la barre. D'abord pour les
     documents à lire (la séquence renvoie au lexique par « #seance-s2 », 26/11/2026) ; depuis le 04/12/2026 pour toute
     page : le TP de 4e renvoie au TP de 5e par « tp_5e_de_onshape.html#palier-2 », et l'élève qui avait déjà ouvert ce TP
     retrouvait son écran 1 (audit externe du 01/12/2026). L'ancre d'une séance entière (le panneau lui-même, ou ce qui
     le contient) ne déplace rien : la séance garde l'écran où l'élève s'était arrêté.
     24/12/2026 (relevé de Sentinelle) : l'ancre peut être dans une AUTRE séance, ou une autre phase d'un TP. On l'ouvre
     d'abord. Avant, la page ouvrait la séance un instant plus tard, et le mode y montrait l'écran 1 ; la phase d'un TP
     restait fermée, en mission comme en page complète. */
  function cible(nom){ try { return D.getElementById(decodeURIComponent(nom)); } catch (e) { return null; } }
  function ouvrirPour(but){          // ouvre le panneau qui porte l'ancre ; vrai s'il a fallu en changer
    var P = but.closest(G.panneau); if (!P) return false;
    var change = P !== panneauActif();
    if (change){ if (!actif && !G.onglet) return false; ouvrir(P.id); if (P !== panneauActif()) return false; }
    if (actif && panneau !== P){ synchroniser(); change = true; }
    return change;
  }
  var versAncre = function(nom){
    var but = cible(nom); if (!actif || !but) return;
    /* l'ancre est hors des séances (un film de la situation, l'ouverture) : le premier écran vient de remonter la page, on y revient */
    if (!but.closest(G.panneau)){ if (but.getClientRects().length) but.scrollIntoView({ block:"start" }); return; }
    var change = ouvrirPour(but);
    if (!panneau || but === panneau || !panneau.contains(but)) return;
    if (!G.lecture && !change && but.getClientRects().length) return;          // déjà à l'écran (un lien « Aller au contenu ») : le navigateur y mène seul
    for (var j = 0; j < ecrans.length; j++) if (ecrans[j].n.some(function(n){ return n === but || (n.contains && n.contains(but)) || (!G.lecture && but.contains(n)); })){
      aller(j); try { but.scrollIntoView({ block:"start" }); } catch (e) {} return; }
  };
  /* page complète : une séquence ouvre elle-même la séance de l'ancre ; si rien ne l'a fait, on ouvre le panneau */
  function secours(){
    var but = location.hash.length > 1 ? cible(location.hash.slice(1)) : null;
    if (actif || !but || but.getClientRects().length || !ouvrirPour(but)) return;
    setTimeout(function(){ but.scrollIntoView({ block:"start" }); }, 60);
  }
  if (location.hash.length > 1) versAncre(location.hash.slice(1));
  window.addEventListener("load", function(){ setTimeout(secours, 150); });
  window.addEventListener("hashchange", function(){ if (location.hash.length > 1) versAncre(location.hash.slice(1)); setTimeout(secours, 150); });
}
if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", init); else init();
})();
