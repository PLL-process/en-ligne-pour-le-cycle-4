/* Épinglé du contexte — règle d'or n°375 (28/11/2026). Source unique : _outils/epingle_contexte/ (poser.py).
   Pascal : « quand je regarde les questions, je ne me souviens plus du contexte… parce que ce n'est pas dans la même
   fenêtre ». Dans la page complète d'une séquence, une série de questions passe souvent sous son document ou sa
   consigne : 600 à 2 000 px plus bas au téléphone. Pour chaque série, ce script pose, juste avant la première
   question, un dépliant collé en haut de l'écran (« 📌 Revoir le document et la consigne ») qui en contient une
   copie : l'élève la rouvre sur place, à côté de la question, sans remonter. Comme dans les ateliers
   (`moteur.epingle`, PR #1004).
   - Une série : un bloc dont au moins deux enfants directs posent une question (champ, liste, groupe de boutons).
   - Le contexte : ses enfants d'avant la première question, puis ce qui précède le bloc jusqu'au titre de
     l'activité — des blocs à lire seulement (texte, liste, figure, tableau sans champ, liste des clés…), jamais une
     aide repliée, une fiche, un bouton ni un champ. Rien de neuf : une copie mot pour mot (n°341).
   - L'épinglé ne se montre que si la série est plus haute que la fenêtre ; il se recalcule quand la fenêtre change.
   - La copie est inerte (on ne coche rien dedans) ; ses identifiants sont suffixés ; ses titres deviennent du texte.
   - Rien en mode mission (chaque écran y montre déjà la ressource, n°331), rien à l'impression, rien dans un billet
     d'entrée, un tableau à remplir ni un outil qu'on manipule (constructeur, simulateur, banc). Sans JavaScript, la
     page reste telle quelle. */
(function(){
  "use strict";
  var D = document, W = window;
  var CHAMP = "input:not([type=hidden]):not([type=button]):not([type=submit]):not([type=reset]),select,textarea";
  var NON_LU = "canvas,iframe,video,audio,object,embed,form,dialog";
  var EXCLU = "details,.fiche-activite,.meta,.meta-grid,.critere,.retour,.feedback,[aria-live],.ms-retour,.ms-ressbtn," +
              ".no-print,.epingle,.correction,.aide,nav,header,footer,[hidden]";
  var TITRE = /^H[1-6]$/;
  var poses = [];

  /* un bloc qui pose UNE question : un groupe (fieldset), ou un bloc sans titre dont les champs répondent à une seule
     question (un champ, ou des boutons d'un même nom) — une carte entière, avec ses titres et ses séries, n'en est pas un */
  function question(el){
    if (el.nodeType !== 1) return false;
    if (el.matches("fieldset") || el.matches(CHAMP)) return true;
    if (el.querySelector("h1,h2,h3,h4,h5,h6,section,article")) return false;
    var fs = el.querySelectorAll("fieldset");
    if (fs.length) return fs.length === 1;
    var champs = el.querySelectorAll(CHAMP), noms = {};
    if (!champs.length) return false;
    [].forEach.call(champs, function(c, i){ noms[c.name || c.id || ("#" + i)] = 1; });
    return Object.keys(noms).length === 1;
  }
  function aLire(el){
    if (el.nodeType !== 1 || TITRE.test(el.tagName) || el.matches(EXCLU) || el.matches(NON_LU + ",button,script,style,noscript,template,br,hr")) return false;
    if (el.querySelector(CHAMP + "," + NON_LU)) return false;
    return el.matches("img,svg,figure,picture") || (el.textContent || "").replace(/\s+/g, "").length > 0 || !!el.querySelector("img,svg");
  }
  function horsSujet(el){
    // un outil qu'on manipule (constructeur de chaîne, simulateur, banc d'essai, éditeur) : ses réglages ne sont pas
    // une série de questions — un épinglé y casserait l'ordre du clavier (banc de 5e_C4.1, point 52)
    return !!el.closest("#billet,.billet,[aria-labelledby^=billet],[data-cas=dans-la-question],.identite,.identification,.toolbar,.progress-wrap,[class*=editeur]," +
      ".cb,[class*=constructeur],[class*=simul],[class*=banc]," + "table,thead,tbody,tr,td,th,ul,ol,dl,select,.epingle,.ms-tete,.ms-pied,nav,header,footer");
  }

  /* le contexte d'une série : ses enfants d'avant la 1re question, puis, en remontant, ce qui précède jusqu'au titre */
  function contexte(C, q1, horsBloc){
    var dedans = [], dehors = [], k;
    if (!horsBloc) for (k = C.firstElementChild; k && k !== q1; k = k.nextElementSibling) if (aLire(k)) dedans.push(k);
    var n = C, tours = 0, fini = false;
    while (n && n.parentElement && !fini && tours < 3){
      for (k = n.previousElementSibling; k; k = k.previousElementSibling){
        if (k.matches("details")) continue;          // une aide, un approfondissement replié : ni contexte ni frontière
        if (TITRE.test(k.tagName) || k.querySelector("h1,h2,h3,h4,h5") ) { fini = true; break; }
        if (question(k)) { fini = true; break; }     // une autre série : son contexte n'est pas le nôtre
        if (aLire(k)) dehors.unshift(k);
      }
      if (fini) break;
      n = n.parentElement; tours++;
      if (n.matches("section,article,.card,.activite,.carte,main,body")) break;
    }
    return dehors.concat(dedans);
  }

  /* La copie ne se fabrique qu'à la première ouverture : avant, la page ne porte aucun doublon (ni texte, ni schéma, ni
     bouton) que ses scripts ou ses bancs pourraient compter. Inerte ; sans bouton ; un identifiant n'y reste que si la
     copie le cite elle-même (flèches et titres d'un schéma), renommé « epN-k » — aucun sélecteur de la page ne l'attrape. */
  var compte = 0;
  function copie(blocs){
    var boite = D.createElement("div"); boite.className = "epingle-copie"; boite.setAttribute("inert", "");
    blocs.forEach(function(b){ boite.appendChild(b.cloneNode(true)); });
    [].forEach.call(boite.querySelectorAll("button,script,noscript,template"), function(x){ x.parentNode.removeChild(x); });
    var n = ++compte, k = 0, cites = {}, ids = {};
    [].forEach.call(boite.querySelectorAll("*"), function(x){
      [].forEach.call(x.attributes, function(a){
        if (/^(for|aria-labelledby|aria-describedby|aria-controls|aria-owns)$/.test(a.name)) a.value.split(/\s+/).forEach(function(t){ cites[t] = 1; });
        else if (/^(href|xlink:href)$/.test(a.name) && a.value.charAt(0) === "#") cites[a.value.slice(1)] = 1;
        else a.value.replace(/url\(#([^)\s]+)\)/g, function(m, i){ cites[i] = 1; });
      });
    });
    [].forEach.call(boite.querySelectorAll("[id]"), function(x){
      if (cites[x.id]) { ids[x.id] = "ep" + n + "-" + (++k); x.id = ids[x.id]; } else x.removeAttribute("id"); });
    [].forEach.call(boite.querySelectorAll("*"), function(x){
      [].slice.call(x.attributes).forEach(function(a){
        var v = a.value, nv = v;
        if (/^(for|aria-labelledby|aria-describedby|aria-controls|aria-owns)$/.test(a.name)){
          // un renvoi vers un élément resté hors de la copie (le champ d'une étiquette) : il ne se dédouble pas
          nv = v.split(/\s+/).filter(function(t){ return ids[t]; }).map(function(t){ return ids[t]; }).join(" ");
          if (!nv) { x.removeAttribute(a.name); return; }
        }
        else if (/^(href|xlink:href)$/.test(a.name) && v.charAt(0) === "#" && ids[v.slice(1)]) nv = "#" + ids[v.slice(1)];
        else if (v.indexOf("url(#") >= 0) nv = v.replace(/url\(#([^)\s]+)\)/g, function(m, i){ return "url(#" + (ids[i] || i) + ")"; });
        if (nv !== v) x.setAttribute(a.name, nv);
      });
    });
    [].forEach.call(boite.querySelectorAll("h1,h2,h3,h4,h5,h6"), function(h){
      var p = D.createElement("p"); p.className = "epingle-titre"; p.innerHTML = h.innerHTML; h.parentNode.replaceChild(p, h); });
    return boite;
  }
  function visuel(b){ return b.matches("figure,img,svg,picture,table,pre,.qcm-cles,.cles-grille") || !!b.querySelector("figure,img,svg,table,pre"); }
  function etiquette(blocs){
    var doc = blocs.some(function(b){ return b.matches("figure,img,svg,table,pre,.qcm-cles,.cles-grille") || !!b.querySelector("figure,img,svg,table,pre"); });
    var texte = blocs.some(function(b){ return !b.matches("figure,img,svg,table,pre,.qcm-cles,.cles-grille"); });
    return "📌 Revoir " + (doc ? (texte ? "le document et la consigne" : "le document") : "la consigne");
  }

  var faits = [];
  var io = typeof IntersectionObserver === "function" ? new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting) poses.forEach(function(p){ if (p.C === e.target) caler1(p); }); }); }) : null;
  function poser(){
    var series = [];
    [].forEach.call(D.body.querySelectorAll("*"), function(C){
      if (horsSujet(C) || C.matches("fieldset,label,p,li")) return;
      var qs = [].filter.call(C.children, question);
      if (qs.length < 2 || series.indexOf(C) >= 0 || faits.indexOf(C) >= 0) return;
      // les propositions d'UNE question (des boutons d'un même nom, chacun dans son étiquette) ne sont pas une série
      var noms = {};
      qs.forEach(function(q, i){ var c = q.matches(CHAMP) ? q : q.querySelector(CHAMP); noms[(c && (c.name || c.id)) || ("#" + i)] = 1; });
      if (Object.keys(noms).length < 2) return;
      // des questions posées SUR un dessin (menus placés en position absolue dans les cases d'une bête à cornes) : le
      // dessin est leur contexte, sous elles ; un épinglé glissé parmi eux prenait une case de la grille et décalait
      // les menus hors de leurs formes (banc de 5e_C2.1, 03/12/2026). Décidé au chargement : au téléphone, les menus
      // passent sous le dessin, et la série redevient une série.
      if (qs.some(function(q){ return getComputedStyle(q).position === "absolute"; })) return;
      series.push(C);
    });
    series.forEach(function(C){
      faits.push(C);
      /* une série par titre : un bloc qui enchaîne « a) … », « b) … » sous leurs titres a un épinglé par partie */
      var groupes = [[]];
      [].forEach.call(C.children, function(k){ if (TITRE.test(k.tagName)) groupes.push([k]); else groupes[groupes.length - 1].push(k); });
      groupes.forEach(function(g, gi){ epingler(C, g, gi); });
    });
  }
  function epingler(C, g, gi){
      var q1 = null, i;
      for (i = 0; i < g.length && !q1; i++) if (question(g[i])) q1 = g[i];
      if (!q1) return;
      // une partie titrée sans rien à lire avant ses questions : le contexte est celui du bloc (la figure, la consigne)
      var blocs = gi === 0 ? contexte(C, q1) : g.slice(0, g.indexOf(q1)).filter(aLire);
      if (!blocs.length && gi > 0) blocs = contexte(C, null, true);     // ce qui précède le bloc, pas la partie a)
      // pas de document dans ce contexte : le dernier document posé plus haut dans le bloc, ou celui de l'activité
      if (!blocs.some(visuel)){
        var vus = [].slice.call(C.children, 0, [].indexOf.call(C.children, q1)).filter(function(k){ return aLire(k) && visuel(k); });
        if (!vus.length) vus = contexte(C, null, true).filter(visuel);
        if (vus.length && blocs.indexOf(vus[vus.length - 1]) < 0) blocs.unshift(vus[vus.length - 1]);
      }
      if (!blocs.length) return;
      // une étiquette posée juste avant son champ reste collée à lui : l'épinglé passe avant elle
      var avantQ = q1.previousElementSibling;
      if (avantQ && avantQ.matches("label") && !avantQ.querySelector(CHAMP)) q1 = avantQ;
      var d = D.createElement("details"); d.className = "epingle"; d.setAttribute("data-cas", "epingle"); d.hidden = true;
      var s = D.createElement("summary"); s.textContent = etiquette(blocs); d.appendChild(s);
      var corps = D.createElement("div"); corps.className = "epingle-corps"; corps.tabIndex = 0;
      corps.setAttribute("role", "region"); corps.setAttribute("aria-label", s.textContent.replace("📌 Revoir ", "") + ", copie épinglée");
      d.appendChild(corps);
      d.addEventListener("toggle", function(){ if (d.open && !corps.firstChild) corps.appendChild(copie(blocs)); });
      C.insertBefore(d, q1);
      poses.push({ d: d, C: C, debut: blocs[0], g: g });
      if (io) io.observe(C);
  }

  /* les barres collées en haut de l'écran (navigation du site, onglets) : l'épinglé se cale dessous */
  function haut(){
    var h = 0;
    [].forEach.call(D.querySelectorAll("body *"), function(x){
      if (x.closest(".epingle")) return;
      var s = getComputedStyle(x);
      if ((s.position !== "sticky" && s.position !== "fixed") || s.top === "auto" || s.display === "none") return;
      var r = x.getBoundingClientRect();
      if (r.width < innerWidth * 0.5 || r.height > innerHeight * 0.4 || r.height < 20) return;
      if (s.position === "fixed" && r.top > 2) return;
      h = Math.max(h, (parseFloat(s.top) || 0) + r.height);
    });
    return Math.ceil(h);
  }
  /* montré seulement si la série (du début du contexte à la dernière question) dépasse la fenêtre ; une série qu'on ne
     voit pas (onglet fermé, écran de mission) garde son épinglé, et se recalcule quand elle entre dans l'écran */
  var hauteur = 0;
  function caler1(p){
    var qs = p.g.filter(question), der = qs[qs.length - 1];
    if (!der || !p.C.getClientRects().length || !p.debut.getClientRects().length) { p.d.hidden = !der; return; }
    var hd = p.d.hidden ? 0 : p.d.getBoundingClientRect().height;
    var serie = der.getBoundingClientRect().bottom - p.debut.getBoundingClientRect().top - hd;
    p.d.hidden = serie <= innerHeight - hauteur;
  }
  function caler(){
    if (!poses.length) return;
    hauteur = haut();
    D.documentElement.style.setProperty("--haut-epingle", (hauteur + 4) + "px");
    poses.forEach(caler1);
  }
  /* des pages écrivent leurs questions par script, parfois après le chargement : on repasse, sans refaire une série */
  var ecoute = false;
  function essai(){
    try { poser(); caler(); } catch (e) { return; }
    if (!ecoute && poses.length) { ecoute = true; ecouter(); }
  }
  function lancer(){ essai(); [100, 400, 1200].forEach(function(ms){ setTimeout(essai, ms); }); }
  function ecouter(){
    var t = null;
    W.addEventListener("resize", function(){ clearTimeout(t); t = setTimeout(caler, 150); });
    if (typeof MutationObserver === "function") new MutationObserver(function(){ clearTimeout(t); t = setTimeout(caler, 150); })
      .observe(D.body, { attributes: true, attributeFilter: ["class"] });
  }
  if (D.readyState === "complete") lancer(); else W.addEventListener("load", lancer);
})();
