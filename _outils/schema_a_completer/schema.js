/* Schéma à compléter — l'élève pose ses étiquettes DANS un diagramme FAST ou un algorigramme, puis un jumeau
   numérique met SA production à l'essai. Source unique : _outils/schema_a_completer/ (schema.js, schema.css), posée
   dans la page par poser.py, entre deux marqueurs. Ne pas la modifier dans une page.

   Pourquoi (Pascal, 10/12/2026, clé de voûte n°386) : sur un atelier d'algorigramme fait avec une autre IA, l'élève
   touchait la case en pointillés du dessin, choisissait son étiquette, la voyait écrite dans la forme, puis faisait
   tourner SON algorigramme sur un banc (49, 50, 51 lux). « Pour tous les diagrammes FAST, j'aimerais employer cette
   méthode. » Le moteur reprend le geste de la chaîne à compléter (_outils/chaine_a_completer/) : pas de fenêtre
   modale (n°188), une réserve d'étiquettes sous le dessin, toucher ou glisser, le clavier.

   LA PAGE DÉCLARE, à la place des questions :
     <div class="sac" data-sac='{ … }'>
       <figure> <svg> … le dessin, avec ses cases (des formes en pointillés qui portent un id) … </svg> </figure>
       <div class="sac-questions"> … les groupes de boutons radio (fieldset.qcm-groupe) … </div>
     </div>
   data-sac :
     cases   {"<id d'une forme du SVG>": "<id du fieldset, ou nom du groupe de boutons>"} — la forme est la case ;
             poser une étiquette coche le bouton de cette valeur (sauvegarde, vérification, mode mission, impression
             lisent toujours les groupes).
     auto    "miroir" : les cases se lisent sur les boutons du kit des ateliers (`data-miroir="<id d'un texte du SVG>"`) ;
             la forme est `#<id>-cadre` si elle existe, sinon le texte. Le kit écrit déjà le choix dans le texte.
     ecrire  {"<id de case>": "<id d'un <text> du SVG>"} — où écrire l'étiquette (sinon : dans la forme, centrée).
     reutilisables  une étiquette peut servir dans plusieurs cases.
     propres  chaque case a ses propres étiquettes (son groupe) : une case ouverte n'offre que les siennes.
     lecture (FAST) {"fu": "…", "branches": [{"ft": "…" | {"case": id}, "sols": ["…" | {"case": id}]}]} — le bouton
             « Lire mon FAST » dit le diagramme de l'élève dans les deux sens (comment ? → ; ← pourquoi ?).
     banc (algorigramme) — le jumeau numérique exécute l'algorigramme DE L'ÉLÈVE :
       debut  l'id du premier nœud ;  noeuds {id: {suite} | {case, oui, non} | {case, suite} | {si:[v,op,n], oui, non}
              | {fait:{…}, suite} | {fin:true}} ; un nœud `tour:true` clôt un tour de boucle quand on y revient ;
       traits {"a>b": "id id …"} : les flèches du SVG à allumer sur ce passage (facultatif ; l'id d'un nœud est aussi
              celui de sa forme dans le SVG, s'il existe) ;
       sens   {"<valeur d'étiquette>": {si:["lux","<",50]} | {fait:{"lampe":"allumée"}} | {rien:true}} ; une condition
              peut combiner : {si:[…], et:[…]} ou {si:[…], ou:[[…],[…]]} ;
       entrees [{nom, dit, unite, min, max, pas, cas:[49,50,51], depart}] ; etat {…} (l'état au départ) ;
       memoire ["pompe"] : ce qui se garde d'un essai au suivant (on peut le régler avant l'essai) ;
       attendu [{si:{lux:49}, avant:{…}, alors:{lampe:"allumée"}}] : le cahier des charges, cas par cas ;
       dire   {"lampe": "la lampe"} ; jumeau : l'id d'un élément de la page (un rendu réaliste de l'objet) qui reçoit
              data-<sortie>="<valeur>" et la variable CSS --<entrée> (0 à 1) : la page en dessine l'apparence.
     Sans JavaScript, le dessin et les questions restent visibles : rien ne se perd.

   GESTES : toucher une étiquette puis sa case ; ou toucher la case puis son étiquette ; ou glisser ; au clavier, Entrée
   sur une case l'ouvre, Entrée sur une étiquette la pose. Une case juste (vérifiée) ne bouge plus.
   LE BANC dit ce que fait le dessin de l'élève et le compare au cahier des charges, cas par cas : il ne donne jamais
   l'étiquette attendue, et il ne compte pas dans le score (la vérification de la page le fait). */
(function(){
  "use strict";
  if (window.SchemaACompleter) return;
  var D = document, NS = "http://www.w3.org/2000/svg";
  var MOINS = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function $$(s, r){ return [].slice.call((r || D).querySelectorAll(s)); }
  function el(t, c, h){ var e = D.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; }
  function esc(t){ return String(t).replace(/[&<>"]/g, function(c){ return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]; }); }
  function net(t){ return String(t || "").replace(/\s+/g, " ").trim(); }
  function lireV(f){ var c = f.querySelector("input[type=radio]:checked"); return c ? c.value : ""; }
  function valeurs(f){ return $$("input[type=radio]", f).map(function(r){ return r.value; }); }
  function radio(f, v){ return $$("input[type=radio]", f).filter(function(x){ return x.value === v; })[0]; }
  function libelle(f, v){
    var r = radio(f, v); if (!r) return v;
    if (r.getAttribute("data-texte")) return r.getAttribute("data-texte");
    var l = f.querySelector('label[for="' + r.id + '"]') || r.closest("label");
    return l ? net(l.textContent) : v;
  }
  function legende(f){
    var l = f.querySelector("legend"); if (!l) return net(f.getAttribute("aria-label") || "");
    var c = l.cloneNode(true); $$(".encoche", c).forEach(function(x){ x.remove(); });
    return net(c.textContent);
  }
  function ecrireRadio(f, v){
    var r = null;
    $$("input[type=radio]", f).forEach(function(x){ x.checked = (v != null && x.value === v); if (x.checked) r = x; });
    var cible = r || $$("input[type=radio]", f)[0] || f;
    cible.dispatchEvent(new Event("input", {bubbles: true}));
    cible.dispatchEvent(new Event("change", {bubbles: true}));
  }
  /* l'état vérifié d'un groupe : le mode mission (ms-juste, ms-faux) ou l'encoche du kit des ateliers */
  function etat(f){
    if (f.classList.contains("ms-juste")) return "juste";
    if (f.classList.contains("ms-faux")) return "faux";
    var e = f.querySelector(".encoche.juste, .encoche.faux");
    return e ? (e.classList.contains("juste") ? "juste" : "faux") : "";
  }
  /* le nom court d'une case : sa légende sans la question qui la suit (« La case de la ligne X : quelle étiquette … ? ») */
  function court(f){ var l = legende(f), i = l.lastIndexOf(" : "); return (i > 0 && /\?$/.test(l)) ? l.slice(0, i) : l; }
  function retour(f){ var r = f.querySelector(".retour-option"); return r ? net(r.textContent) : ""; }

  /* écrire un texte dans le SVG, en lignes (même coupe que le kit des ateliers : data-car, data-lignes) */
  function ecrireSvg(t, chaine, videDefaut){
    var car = parseInt(t.getAttribute("data-car") || "18", 10), max = parseInt(t.getAttribute("data-lignes") || "3", 10);
    var vide = t.getAttribute("data-vide") || videDefaut || "", x = t.getAttribute("x"), il = parseFloat(t.getAttribute("data-interligne") || "1.15");
    var pre = t.getAttribute("data-prefixe"), brut = net(chaine);
    var mots = (brut && pre ? pre + " " + brut : brut).split(" ").filter(Boolean), src = mots.length ? mots : vide.split(/\s+/).filter(Boolean), lignes = [], cour = "";
    src.forEach(function(m){ var e = cour ? cour + " " + m : m; if (e.length > car && cour){ lignes.push(cour); cour = m; } else cour = e; });
    if (cour) lignes.push(cour);
    if (lignes.length > max){ lignes = lignes.slice(0, max); lignes[max - 1] = lignes[max - 1].replace(/.{0,2}$/, "…"); }
    while (t.firstChild) t.removeChild(t.firstChild);
    var d0 = -((lignes.length - 1) / 2) * il;
    lignes.forEach(function(l, j){ var s = D.createElementNS(NS, "tspan"); s.setAttribute("x", x); s.setAttribute("dy", (j ? il : d0) + "em"); s.textContent = l; t.appendChild(s); });
    t.classList.toggle("rempli", mots.length > 0);
  }

  var choix = null, glisse = null, vientDeGlisser = false;

  function Schema(racine){
    var conf = {};
    try { conf = JSON.parse(racine.getAttribute("data-sac") || "{}"); } catch (e) { console.warn("schéma à compléter : data-sac illisible", e); return; }
    var svg = racine.querySelector("svg"), q = racine.querySelector(".sac-questions");
    if (!svg || !q) { console.warn("schéma à compléter : il faut un <svg> et un .sac-questions"); return; }
    var cases = [];                                     // {id, forme, texte, f, kit}
    function groupe(ref){
      var f = D.getElementById(ref);
      if (f && f.tagName === "FIELDSET") return f;
      var r = racine.querySelector('input[type=radio][name="' + (window.CSS && CSS.escape ? CSS.escape(ref) : ref) + '"]');
      return r ? r.closest("fieldset") : null;
    }
    if (conf.auto === "miroir") {
      var vus = {};
      $$("input[type=radio][data-miroir]", q).forEach(function(r){
        if (vus[r.name]) return; vus[r.name] = 1;
        var id = r.getAttribute("data-miroir"), t = svg.querySelector("#" + CSS.escape(id)), f = r.closest("fieldset");
        if (!t || !f) return;
        cases.push({id: id, forme: svg.querySelector("#" + CSS.escape(id + "-cadre")) || t, texte: t, f: f, kit: true});
      });
    } else Object.keys(conf.cases || {}).forEach(function(id){
      var forme = svg.querySelector("#" + CSS.escape(id)), f = groupe(conf.cases[id]);
      if (!forme || !f) { console.warn("schéma à compléter : case ou groupe absent", id); return; }
      var tid = (conf.ecrire || {})[id], t = tid ? svg.querySelector("#" + CSS.escape(tid)) : (forme.tagName === "text" ? forme : null);
      cases.push({id: id, forme: forme, texte: t, f: f, kit: false});
    });
    if (!cases.length) return;
    cases.forEach(function(c){ c.f.classList.add("ms-origine"); c.forme.classList.add("sac-forme"); });
    var etiquettes = [], textes = {}, reutil = !!conf.reutilisables, uid = Math.random().toString(36).slice(2, 7);
    cases.forEach(function(c){ valeurs(c.f).forEach(function(v){ if (etiquettes.indexOf(v) < 0) { etiquettes.push(v); textes[v] = libelle(c.f, v); } }); });
    function tx(v){ return textes[v] || v; }
    function parId(id){ return cases.filter(function(c){ return c.id === id; })[0]; }

    /* la mise en page : le dessin (et son calque de cases), le message, la réserve ; à côté, le banc et son jumeau */
    racine.classList.add("sac-pret");
    var fig = svg.closest("figure") && racine.contains(svg.closest("figure")) ? svg.closest("figure") : svg;
    var cadre = el("div", "sac-cadre"); fig.parentNode.insertBefore(cadre, fig); cadre.appendChild(fig);
    var indice = el("p", "sac-indice", "↔ Fais glisser le schéma de côté pour le voir en entier."); cadre.parentNode.insertBefore(indice, cadre.nextSibling);
    var zone = el("div", "sac-zone"); svg.parentNode.insertBefore(zone, svg); zone.appendChild(svg);
    var calque = el("div", "sac-calque"); calque.setAttribute("role", "group");
    calque.setAttribute("aria-label", conf.nom || "Les cases du schéma, à compléter avec les étiquettes"); zone.appendChild(calque);
    var msg = el("p", "sac-msg"); msg.setAttribute("aria-live", "polite");
    var retours = el("ul", "sac-retours"); retours.hidden = true;
    var reserve = el("div", "sac-reserve"), papier = el("p", "sac-papier");
    papier.innerHTML = "<b>Les étiquettes à écrire dans les cases" + (reutil ? " (une étiquette peut servir plusieurs fois)" : "") + "&nbsp;:</b> " + etiquettes.map(function(v){ return esc(tx(v)); }).join(" · ");
    [msg, retours, reserve, papier].forEach(function(n){ racine.insertBefore(n, q); });

    var visee = null;                                   // la case ouverte (toucher la case d'abord)
    var ouvert = false, manuel = false, fondu = false;
    function vides(){ return cases.filter(function(c){ return !lireV(c.f); }); }
    function dire(t){ msg.textContent = t || ""; }
    function ecrireCase(c){
      var v = lireV(c.f), s = v ? tx(v) : "";
      if (c.kit) { ecrireSvg(c.texte, s, "…"); c.texte.classList.toggle("sac-fondu-texte", !!v && Date.now() < (c.animation || 0)); return; }   // même écriture que le kit des ateliers (il réécrit après nous : identique)
      var t = c.texte;
      if (!t) {                                         // pas de texte désigné : un texte à nous, centré dans la forme
        t = c.forme.parentNode.querySelector('text.sac-ecrit[data-pour="' + c.id + '"]');
        if (!t) {
          var b; try { b = c.forme.getBBox(); } catch (e) { return; }
          if (!b.width) return;
          t = D.createElementNS(NS, "text"); t.setAttribute("class", "sac-ecrit"); t.setAttribute("data-pour", c.id);
          t.setAttribute("x", b.x + b.width / 2); t.setAttribute("y", b.y + b.height / 2);
          t.setAttribute("text-anchor", "middle"); t.setAttribute("dominant-baseline", "middle");
          var fs = conf.taille || Math.max(12, Math.min(18, b.height * .3));
          t.setAttribute("font-size", fs); t.setAttribute("data-car", Math.max(6, Math.floor((b.width * .84) / (fs * .55))));
          t.setAttribute("data-lignes", Math.max(1, Math.min(3, Math.floor(b.height * .86 / (fs * 1.15)))));
          c.forme.parentNode.insertBefore(t, c.forme.nextSibling);
        }
      }
      ecrireSvg(t, s); t.classList.toggle("sac-fondu-texte", !!v && Date.now() < (c.animation || 0));
    }
    /* au téléphone (comme la chaîne, n°376) : le dessin garde son plus petit texte à 12 px, et son cadre défile de côté */
    var plusPetit = 0;
    function lisible(){
      var vb = svg.viewBox && svg.viewBox.baseVal; if (!vb || !vb.width) return;
      if (!plusPetit) $$("text", svg).forEach(function(t){ if (!net(t.textContent)) return; var f = parseFloat(getComputedStyle(t).fontSize); if (f && (!plusPetit || f < plusPetit)) plusPetit = f; });
      if (!plusPetit) return;
      /* comme la chaîne (n°376) : pas de défilement tant que le plus petit texte garde 10 px, ni sur un écran d'ordinateur ;
         plus étroit, le dessin prend la largeur où ce texte fait 12 px, et son cadre défile de côté */
      var plancher = Math.ceil(vb.width * 10 / plusPetit), voulu = Math.ceil(vb.width * 12 / plusPetit), place = cadre.clientWidth;
      var deborde = place > 0 && place < plancher - 1 && window.innerWidth <= 760;
      svg.style.minWidth = deborde ? Math.min(voulu, vb.width * 1.6) + "px" : (place ? "0px" : "");
      cadre.classList.toggle("sac-defile", deborde);
    }
    function placer(){
      lisible();
      var R = calque.getBoundingClientRect(); if (!R.width) return false;
      calque.innerHTML = "";
      cases.forEach(function(c){
        var r = c.forme.getBoundingClientRect(), v = lireV(c.f), st = etat(c.f);
        if (c.forme === c.texte && c.kit) { var p = 8; r = {left: r.left - p * 2, top: r.top - p, width: r.width + p * 4, height: r.height + p * 2}; }
        var b = el("button", "sac-case" + (v ? " pleine" : "") + (st ? " " + st : "") + (visee === c ? " vise" : ""));
        b.type = "button"; b.setAttribute("data-case", c.id);
        b.style.left = ((r.left - R.left) / R.width * 100) + "%"; b.style.top = ((r.top - R.top) / R.height * 100) + "%";
        b.style.width = (r.width / R.width * 100) + "%"; b.style.height = (r.height / R.height * 100) + "%";
        if (st === "juste") b.disabled = true;
        b.setAttribute("aria-pressed", String(visee === c && st !== "juste"));
        b.setAttribute("aria-label", legende(c.f) + " : " + (v ? tx(v) + (st === "juste" ? ", juste" : st === "faux" ? ", à revoir" : "") : "case vide"));
        b.innerHTML = st ? '<span class="sac-marque" aria-hidden="true">' + (st === "juste" ? "✓" : "✗") + "</span>" : "";
        calque.appendChild(b);
        c.forme.classList.toggle("sac-pleine", !!v); c.forme.classList.toggle("sac-faux", st === "faux"); c.forme.classList.toggle("sac-juste", st === "juste");
      });
      return true;
    }
    function peindreReserve(){
      var pris = cases.map(function(c){ return lireV(c.f); }), finies = cases.every(function(c){ return etat(c.f) === "juste"; });
      reserve.hidden = finies; if (finies) { visee = null; ouvert = false; manuel = false; return; }
      if (visee && etat(visee.f) === "juste") visee = null;
      if (cases.some(function(c){return etat(c.f) === "faux";}) && !ouvert){ouvert = true; fondu = true;}
      var offertes = visee && conf.propres ? valeurs(visee.f) : etiquettes;      // `propres` : une case ouverte n'offre que ses étiquettes
      var ordreL = visee ? offertes.filter(function(v){ return reutil || pris.indexOf(v) < 0; }).concat(offertes.filter(function(v){ return !reutil && pris.indexOf(v) >= 0; })) : etiquettes;
      var labs = ordreL.map(function(v){
        /* une étiquette posée quitte la réserve ; quand une case est ouverte, toutes s'offrent (une étiquette déjà posée
           ailleurs y est déplacée) */
        var posee = !reutil && pris.indexOf(v) >= 0;
        if (posee && (!visee || cases.some(function(c){ return c !== visee && lireV(c.f) === v && etat(c.f) === "juste"; }))) return "";
        var on = !!(choix && choix.api === api && choix.v === v);
        return '<button type="button" class="sac-lab' + (on ? " choisie" : "") + (posee ? " posee" : "") + '" data-v="' + esc(v) + '" aria-pressed="' + on + '"'
          + (posee ? ' title="déjà posée dans une autre case : elle y sera retirée"' : "") + ">" + esc(tx(v)) + "</button>";
      }).join("");
      var trop = reutil ? 0 : etiquettes.length - cases.length, plein = pris.every(Boolean);
      var tete = visee ? "Pour la case « " + esc(court(visee.f)) + " »&nbsp;: choisis une proposition"
        : plein ? "Toutes les cases sont remplies&nbsp;: vérifie, ou mets ton schéma à l'essai."
        : "Propositions" + (reutil ? " — chacune peut servir plusieurs fois" : trop > 0 ? " — attention, " + trop + " en trop" : "");
      var ancienne = reserve.querySelector(".sac-reserve-l"), defile = ancienne ? ancienne.scrollTop : 0;
      reserve.innerHTML = '<div class="sac-reserve-entete"><p class="sac-reserve-t">' + tete + " · " + pris.filter(Boolean).length + "/" + cases.length + ' cases remplies</p>'
        + '<button type="button" class="sac-voir" aria-expanded="' + ouvert + '" aria-controls="sac-propositions-' + uid + '">' + (ouvert ? "Masquer les propositions" : "Voir les propositions") + '</button></div>'
        + '<div id="sac-propositions-' + uid + '" class="sac-reserve-l' + (fondu ? " sac-fondu-reserve" : "") + '"' + (ouvert ? "" : " hidden") + '>' + (labs || '<span class="sac-geste">Toutes les propositions sont posées.</span>')
        + (visee && lireV(visee.f) ? '<button type="button" class="sac-vider">↺ Vider cette case</button>' : "") + "</div>";
      var nouvelle = reserve.querySelector(".sac-reserve-l"); if(nouvelle)nouvelle.scrollTop=defile;
      fondu = false;
    }
    function peindreRetours(){
      var l = cases.filter(function(c){ return etat(c.f) === "faux"; }).map(function(c){
        var r = retour(c.f); return "<li><b>✗ " + esc(court(c.f)) + "</b>" + (r ? "&nbsp;: " + esc(r) : "&nbsp;: à revoir.") + "</li>"; });
      retours.innerHTML = l.join(""); retours.hidden = !l.length;
    }
    function signature(){ return cases.map(function(c){ return lireV(c.f); }).join("\u0001"); }
    /* repeindre garde le focus du clavier : la case ou l'étiquette qui l'avait le retrouve dans le dessin neuf */
    function cleFocus(){
      var a = D.activeElement; if (!a || !racine.contains(a)) return null;
      if (a.classList.contains("sac-case")) return "c:" + a.getAttribute("data-case");
      if (a.classList.contains("sac-lab")) return "v:" + a.getAttribute("data-v");
      return a.classList.contains("sac-vider") ? "x" : a.classList.contains("sac-voir") ? "t" : null;
    }
    function rendreFocus(k){
      if (!k) return;
      var n = k === "t" ? reserve.querySelector(".sac-voir") : k === "x" ? reserve.querySelector(".sac-vider") : k[0] === "c" ? calque.querySelector('[data-case="' + CSS.escape(k.slice(2)) + '"]')
                                                                           : reserve.querySelector('.sac-lab[data-v="' + CSS.escape(k.slice(2)) + '"]');
      if (n && !n.closest("[hidden]") && D.activeElement !== n) n.focus({preventScroll: true});
    }
    function rendre(){
      var k = cleFocus();
      cases.forEach(ecrireCase); placer(); peindreReserve(); peindreRetours(); if (lecture) lecture.maj();
      rendreFocus(k);
      var s = signature(); if (banc && s !== api._sig) banc.perime(); api._sig = s;          // une réponse changée : l'essai d'avant ne vaut plus
    }
    function poser(c, v){
      if (!c || etat(c.f) === "juste") return;
      if (v && valeurs(c.f).indexOf(v) < 0) { dire("« " + tx(v) + " » ne se pose pas dans cette case."); return false; }
      if (!reutil && v && cases.some(function(o){return o !== c && lireV(o.f) === v && etat(o.f) === "juste";})) { dire("Cette proposition est déjà validée dans une autre case."); return false; }
      if (!reutil && v) cases.forEach(function(o){ if (o !== c && lireV(o.f) === v && etat(o.f) !== "juste") { ecrireRadio(o.f, null); o.f.classList.remove("ms-faux"); } });
      if (v && lireV(c.f) !== v) c.animation = Date.now()+210;
      c.f.classList.remove("ms-faux"); ecrireRadio(c.f, v); dire("");
    }
    function caseBouton(c){ return c && calque.querySelector('[data-case="' + CSS.escape(c.id) + '"]'); }
    function suivante(){ var v = vides()[0]; return caseBouton(v); }
    var api = {racine: racine, rendre: rendre, poser: poser, cases: cases, etiquettes: etiquettes, parId: parId, tx: tx, annulerCible:function(){visee=null;if(!manuel)ouvert=false;}};

    racine.addEventListener("click", function(ev){
      if (vientDeGlisser) return;
      var clavier = ev.detail === 0;
      if(ev.target.closest(".sac-voir")){ouvert=!ouvert;manuel=ouvert;fondu=ouvert;if(!ouvert){visee=null;if(choix&&choix.api===api)choix=null;} rendre();dire("");reserve.querySelector(".sac-voir")?.focus({preventScroll:true});return;}
      if (ev.target.closest(".sac-vider")) { poser(visee, null); var cv = visee; visee = null; rendre(); var bv = caseBouton(cv); if (bv) bv.focus(); return; }
      var lab = ev.target.closest(".sac-lab");
      if (lab && ouvert && racine.contains(lab)) {
        var v = lab.getAttribute("data-v");
        if (visee) { var c0 = visee; if(poser(c0, v) === false)return; visee = null; choix = null; if(!manuel)ouvert=false; rendre(); var s0 = clavier ? suivante() || caseBouton(c0) : caseBouton(c0); if (s0) s0.focus({preventScroll:true}); return; }
        choix = (choix && choix.api === api && choix.v === v) ? null : {api: api, v: v};
        peindreReserve();
        if (choix) { dire("« " + tx(v) + " » est prise : touche sa case dans le schéma."); if (clavier) { var s1 = suivante(); if (s1) s1.focus(); } }
        else dire("");
        return;
      }
      var b = ev.target.closest(".sac-case");
      if (b && !b.disabled && calque.contains(b)) {
        var c = parId(b.getAttribute("data-case"));
        if (choix && choix.api === api) { if(poser(c, choix.v) === false)return; choix = null; visee = null; rendre(); var s2 = clavier ? suivante() : null; if (s2) s2.focus(); return; }
        visee = visee === c ? null : c;
        if(visee && !ouvert){ouvert=true;fondu=true;} else if(!visee && !manuel)ouvert=false;
        rendre();
        if (visee) { dire("Choisis la proposition de cette case, juste en dessous du schéma."); var l0 = reserve.querySelector(".sac-lab"); if (clavier && l0) l0.focus(); }
        else dire("");
      }
    });
    racine.addEventListener("keydown", function(ev){ if (ev.key === "Escape" && (choix || visee)) { choix = null; visee = null; if(!manuel)ouvert=false; rendre(); dire(""); } });
    var obs = new MutationObserver(function(){ if (!api._peint) { api._peint = true; requestAnimationFrame(function(){ api._peint = false; rendre(); }); } });
    cases.forEach(function(c){ obs.observe(c.f, {attributes: true, attributeFilter: ["class"], subtree: true, childList: true}); });
    q.addEventListener("change", function(){ rendre(); });
    if (window.ResizeObserver) new ResizeObserver(function(){ var w = svg.getBoundingClientRect().width; if (w && w !== api._w) { api._w = w; placer(); } }).observe(zone);

    /* ── FAST : lire SON diagramme dans les deux sens ── */
    var lecture = null;
    if (conf.lecture) lecture = (function(L){
      var boite = el("div", "sac-lecture"), bt = el("button", "sac-bouton", "📖 Lire mon FAST dans les deux sens"), sortie = el("ol", "sac-lignes");
      bt.type = "button"; bt.setAttribute("aria-expanded", "false"); sortie.hidden = true;
      boite.appendChild(bt); boite.appendChild(sortie); racine.insertBefore(boite, q);
      /* une case du schéma : l'étiquette posée ; un autre texte vivant du dessin (une fonction écrite au clavier) : ce qu'il porte */
      function mot(x){
        if (x && typeof x === "object") {
          var c = parId(x.case), v = c ? lireV(c.f) : "", t = !c && svg.querySelector("#" + CSS.escape(x.case));
          if (t && t.classList.contains("rempli")) v = net([].map.call(t.querySelectorAll("tspan"), function(s){ return s.textContent; }).join(" ") || t.textContent);
          return v ? "« " + esc(c ? tx(v) : v) + " »" : '<span class="sac-trou">(case vide)</span>';
        }
        return "« " + esc(x) + " »";
      }
      function maj(){
        if (sortie.hidden) return;
        sortie.innerHTML = '<li class="sac-sens">→ vers la droite, on répond à <b>Comment&nbsp;?</b> ; ← vers la gauche, à <b>Pourquoi&nbsp;?</b></li>' + L.branches.map(function(b){
          return "<li>" + mot(L.fu) + ' <span class="sac-fl">— comment&nbsp;? →</span> ' + mot(b.ft) + ' <span class="sac-fl">— comment&nbsp;? →</span> ' + (b.sols || []).map(mot).join(' <i>ou</i> ') + "</li>";
        }).join("");
      }
      bt.addEventListener("click", function(){ sortie.hidden = !sortie.hidden; bt.setAttribute("aria-expanded", String(!sortie.hidden)); maj(); });
      return {maj: maj};
    })(conf.lecture);

    /* ── Algorigramme : le banc d'essai et son jumeau numérique ── */
    var banc = null;
    if (conf.banc) banc = (function(B){
      var E = B.entrees || [], memo = B.memoire || [], etatCourant = JSON.parse(JSON.stringify(B.etat || {}));
      var boite = el("div", "sac-banc"), jumeau = B.jumeau ? D.getElementById(B.jumeau) : null;
      boite.innerHTML = '<p class="sac-banc-t">🧪 ' + esc(B.titre || "Mets ton algorigramme à l'essai") + "</p>";
      if (jumeau) { jumeau.classList.add("sac-jumeau"); boite.appendChild(jumeau); }
      var champs = el("div", "sac-entrees"), entrees = {};
      E.forEach(function(e){
        var id = "sac-" + uid + "-" + e.nom, d = e.depart != null ? e.depart : (e.cas || [e.min || 0])[0];
        var p = el("div", "sac-entree");
        p.innerHTML = '<label for="' + id + '">' + esc(e.dit || e.nom) + (e.unite ? " (" + esc(e.unite) + ")" : "") + "</label>"
          + '<input type="range" id="' + id + '" min="' + (e.min || 0) + '" max="' + (e.max != null ? e.max : 100) + '" step="' + (e.pas || 1) + '" value="' + d + '">'
          + '<output for="' + id + '">' + d + "</output>"
          + (e.cas ? '<span class="sac-cas">' + e.cas.map(function(v){ return '<button type="button" class="sac-cas-b" data-e="' + esc(e.nom) + '" data-v="' + v + '">' + v + "</button>"; }).join("") + "</span>" : "");
        champs.appendChild(p); entrees[e.nom] = p.querySelector("input");
        entrees[e.nom].addEventListener("input", function(){ p.querySelector("output").textContent = this.value; montrerJumeau(); });
      });
      boite.appendChild(champs);
      var mem = null;
      if (memo.length) {
        mem = el("div", "sac-memoire"); mem.setAttribute("role", "group"); mem.setAttribute("aria-label", "L'état avant l'essai");
        boite.appendChild(mem);
      }
      var boutons = el("div", "sac-boutons");
      boutons.innerHTML = '<button type="button" class="sac-bouton" data-b="tour">▶ Jouer un tour</button><button type="button" class="sac-bouton" data-b="pas">⏭ Pas à pas</button>'
        + ((B.attendu || []).length ? '<button type="button" class="sac-bouton" data-b="tous">✔ Essayer les cas limites</button>' : "");
      boite.appendChild(boutons);
      var trace = el("ol", "sac-trace"), verdict = el("div", "sac-verdict"); verdict.setAttribute("aria-live", "polite");
      boite.appendChild(trace); boite.appendChild(verdict);
      var note = el("p", "sac-note", "Cet essai ne change pas ton score&nbsp;: il montre ce que fait <b>ton</b> algorigramme.");
      boite.appendChild(note);
      racine.classList.add("sac-avec-banc");
      var cote = el("div", "sac-cote"); cadre.parentNode.insertBefore(cote, cadre); cote.appendChild(cadre); cote.appendChild(boite);

      function dit(k){ return (B.dire || {})[k] || k; }
      function peindreMemoire(){
        if (!mem) return;
        mem.innerHTML = "<span>Avant l'essai&nbsp;:</span> " + memo.map(function(k){
          var vals = (B.valeurs || {})[k] || [];
          return vals.map(function(v){ var on = etatCourant[k] === v; return '<button type="button" class="sac-mem" data-k="' + esc(k) + '" data-v="' + esc(v) + '" aria-pressed="' + on + '">' + esc(dit(k)) + " " + esc(v) + "</button>"; }).join("");
        }).join(" ");
      }
      function lesEntrees(){ var r = {}; E.forEach(function(e){ r[e.nom] = Number(entrees[e.nom].value); }); return r; }
      function montrerJumeau(etat){
        if (!jumeau) return;
        var en = lesEntrees(), st = etat || etatCourant;
        E.forEach(function(e){ var mi = e.min || 0, ma = e.max != null ? e.max : 100; jumeau.style.setProperty("--" + e.nom, ((en[e.nom] - mi) / (ma - mi || 1)).toFixed(3)); jumeau.setAttribute("data-" + e.nom, en[e.nom]); });
        Object.keys(st).forEach(function(k){ jumeau.setAttribute("data-" + k, st[k]); });
      }
      function vrai(c, v){
        var a = v[c[0]], n = c[2];
        switch (c[1]) { case "<": return a < n; case "<=": case "≤": return a <= n; case ">": return a > n; case ">=": case "≥": return a >= n; case "=": case "==": return a == n; case "!=": case "≠": return a != n; }
        return false;
      }
      /* une condition : [v, op, n], ou {et: [conditions]}, ou {ou: [conditions]} — « H < 35 ET (heure < 8 OU heure > 17) » */
      function evalue(c, v){ if (Array.isArray(c)) return vrai(c, v); if (c && c.et) return c.et.every(function(x){ return evalue(x, v); }); if (c && c.ou) return c.ou.some(function(x){ return evalue(x, v); }); return false; }
      function condition(s, v){
        var r = evalue(s.si, v);
        if (s.et) r = r && [].concat(Array.isArray(s.et[0]) ? s.et : [s.et]).every(function(c){ return vrai(c, v); });
        if (s.ou) r = r || s.ou.some(function(c){ return vrai(c, v); });
        return r;
      }
      /* exécuter UN tour de l'algorigramme de l'élève, avec ces entrées et cet état */
      function executer(en, etat0){
        var st = JSON.parse(JSON.stringify(etat0)), pas = [], n = B.debut, garde = 0, vus = {};
        function trait(a, b){ pas.push({trait: a + ">" + b}); }
        while (n && garde++ < 80) {
          var N = B.noeuds[n]; if (!N) break;
          if (N.tour && vus[n]) { pas.push({fin: true, tour: true}); break; }       // revenu au début de la boucle : un tour est fait
          vus[n] = true; pas.push({noeud: n});
          if (N.fin) { pas.push({fin: true}); break; }
          var s = N, c = null;
          if (N.case) {
            c = parId(N.case); var v = c ? lireV(c.f) : "";
            if (!v) return {pas: pas, arret: "vide", c: c, etat: st};
            s = (B.sens || {})[v] || {};
          }
          var test = N.oui != null || N.non != null;
          if (test) {
            if (!s.si) return {pas: pas, arret: "forme", c: c, etat: st, quoi: "test"};
            var en2 = {}; Object.keys(st).forEach(function(k){ en2[k] = st[k]; }); Object.keys(en).forEach(function(k){ en2[k] = en[k]; });
            var ok = condition(s, en2), suiv = ok ? N.oui : N.non;
            pas[pas.length - 1].branche = ok ? "oui" : "non";
            trait(n, suiv); n = suiv; continue;
          }
          if (N.case && s.si) return {pas: pas, arret: "forme", c: c, etat: st, quoi: "action"};
          if (s.fait) Object.keys(s.fait).forEach(function(k){ st[k] = s.fait[k]; });
          pas[pas.length - 1].fait = s.fait || null;
          trait(n, N.suite); n = N.suite;
        }
        return {pas: pas, etat: st};
      }
      function forme(id){ return id && svg.querySelector("#" + CSS.escape(id)); }
      function eteindre(){ $$(".sac-actif, .sac-passe", svg).forEach(function(x){ x.classList.remove("sac-actif", "sac-passe"); }); }
      function allumer(p, dernier){
        var ids = p.noeud ? [p.noeud] : p.trait ? String((B.traits || {})[p.trait] || "").split(/\s+/) : [];
        ids.forEach(function(id){ var f = forme(id); if (f) { f.classList.add(dernier ? "sac-actif" : "sac-passe"); } });
      }
      function nomNoeud(id){ var N = B.noeuds[id] || {}; if (N.case) { var c = parId(N.case), v = c ? lireV(c.f) : ""; return v ? tx(v) : "case vide"; } return N.dit || id; }
      function decrire(r, en){
        var l = [];
        r.pas.forEach(function(p){ if (p.noeud) l.push("<li>" + esc(nomNoeud(p.noeud)) + (p.branche ? ' → <b class="sac-' + p.branche + '">' + (p.branche === "oui" ? "Oui" : "Non") + "</b>" : "") + "</li>"); });
        if (r.arret === "vide") l.push('<li class="sac-stop">⛔ Ton algorigramme s\'arrête ici&nbsp;: la case « ' + esc(court(r.c.f)) + " » est vide.</li>");
        if (r.arret === "forme") l.push('<li class="sac-stop">⛔ ' + (r.quoi === "test" ? "Un losange pose une question à laquelle on répond oui ou non&nbsp;: l'étiquette de la case « " + esc(legende(r.c.f)) + " » n'en est pas une."
                                                                     : "Cette case attend une étape du programme&nbsp;: l'étiquette de la case « " + esc(legende(r.c.f)) + " » est une question.") + "</li>");
        return l.join("");
      }
      function phrase(st){ return Object.keys(st).filter(function(k){ return !B.sorties || B.sorties.indexOf(k) >= 0; }).map(function(k){ return dit(k) + " " + st[k]; }).join(", "); }
      function jouer(lent){
        var en = lesEntrees(), avant = JSON.parse(JSON.stringify(etatCourant)), r = executer(en, avant);
        trace.innerHTML = decrire(r, en); eteindre(); verdict.innerHTML = "";
        var fin = function(){
          if (!r.arret) { memo.forEach(function(k){ etatCourant[k] = r.etat[k]; }); if (!memo.length) etatCourant = JSON.parse(JSON.stringify(B.etat || {})); }
          montrerJumeau(r.arret ? avant : r.etat); peindreMemoire();
          var a = attenduPour(en, avant);
          verdict.innerHTML = r.arret ? "" : '<p class="sac-res">Avec ton algorigramme&nbsp;: <b>' + esc(phrase(r.etat)) + "</b>." + (a ? (egal(r.etat, a.alors) ? ' <span class="sac-ok">✓ C\'est ce que demande le cahier des charges.</span>'
                       : ' <span class="sac-ko">✗ Le cahier des charges demande autre chose dans ce cas&nbsp;: relis ta case de test ou d\'action.</span>') : "") + "</p>";
        };
        if (MOINS || !lent) { r.pas.forEach(function(p, i){ allumer(p, i === r.pas.length - 1); }); fin(); return; }
        var i = 0; (function suite(){ if (i > 0) $$(".sac-actif", svg).forEach(function(x){ x.classList.replace("sac-actif", "sac-passe"); }); if (i >= r.pas.length) { fin(); return; } allumer(r.pas[i], true); i++; setTimeout(suite, 320); })();
      }
      var pasApas = null;
      function unPas(){
        if (!pasApas) { var en = lesEntrees(); pasApas = {r: executer(en, JSON.parse(JSON.stringify(etatCourant))), i: 0, en: en}; eteindre(); trace.innerHTML = ""; verdict.innerHTML = ""; }
        var P = pasApas; $$(".sac-actif", svg).forEach(function(x){ x.classList.replace("sac-actif", "sac-passe"); });
        while (P.i < P.r.pas.length && P.r.pas[P.i].trait) { allumer(P.r.pas[P.i], true); P.i++; }
        if (P.i >= P.r.pas.length) { pasApas = null; jouer(false); return; }
        allumer(P.r.pas[P.i], true); P.i++;
        var faits = {pas: P.r.pas.slice(0, P.i)}; trace.innerHTML = decrire(faits, P.en);
        if (P.i >= P.r.pas.length) { var rr = P.r; pasApas = null; if (rr.arret) trace.innerHTML = decrire(rr, P.en); else jouer(false); }
      }
      function egal(a, b){ return Object.keys(b).every(function(k){ return String(a[k]) === String(b[k]); }); }
      function attenduPour(en, avant){
        return (B.attendu || []).filter(function(a){ return Object.keys(a.si).every(function(k){ return Number(en[k]) === Number(a.si[k]); }) && (!a.avant || egal(avant, a.avant)); })[0];
      }
      function tous(){
        eteindre(); trace.innerHTML = "";
        var lignes = (B.attendu || []).map(function(a){
          var en = lesEntrees(); Object.keys(a.si).forEach(function(k){ en[k] = a.si[k]; });
          var avant = JSON.parse(JSON.stringify(B.etat || {})); if (a.avant) Object.keys(a.avant).forEach(function(k){ avant[k] = a.avant[k]; });
          var r = executer(en, avant), cas = Object.keys(a.si).map(function(k){ var e = E.filter(function(x){ return x.nom === k; })[0]; return a.si[k] + (e && e.unite ? " " + e.unite : ""); }).join(", ")
            + (a.avant ? " (avant : " + esc(phrase(a.avant)) + ")" : "");
          if (r.arret) return {ok: false, h: "<li>" + esc(cas) + "&nbsp;: ⛔ ton algorigramme s'arrête avant la fin.</li>"};
          var ok = egal(r.etat, a.alors);
          return {ok: ok, h: '<li class="' + (ok ? "sac-ok" : "sac-ko") + '">' + esc(cas) + "&nbsp;: " + esc(phrase(r.etat)) + " " + (ok ? "✓" : "✗ — le cahier des charges demande autre chose") + "</li>"};
        });
        var bons = lignes.filter(function(x){ return x.ok; }).length;
        verdict.innerHTML = '<ul class="sac-cas-l">' + lignes.map(function(x){ return x.h; }).join("") + "</ul>"
          + '<p class="sac-res">' + (bons === lignes.length ? '<span class="sac-ok">✓ Sur les ' + lignes.length + " cas limites, ton algorigramme fait ce que demande le cahier des charges.</span>"
                                                            : '<span class="sac-ko">' + bons + " cas sur " + lignes.length + " conformes&nbsp;: regarde les cas marqués ✗, et suis ton algorigramme pas à pas.</span>") + "</p>";
      }
      boite.addEventListener("click", function(ev){
        var b = ev.target.closest("button"); if (!b) return;
        if (b.classList.contains("sac-cas-b")) { var i = entrees[b.getAttribute("data-e")]; i.value = b.getAttribute("data-v"); i.dispatchEvent(new Event("input")); pasApas = null; jouer(true); return; }
        if (b.classList.contains("sac-mem")) { etatCourant[b.getAttribute("data-k")] = b.getAttribute("data-v"); peindreMemoire(); montrerJumeau(); pasApas = null; return; }
        var a = b.getAttribute("data-b");
        if (a === "tour") { pasApas = null; jouer(true); } else if (a === "pas") unPas(); else if (a === "tous") { pasApas = null; tous(); }
      });
      peindreMemoire(); montrerJumeau();
      return {perime: function(){ pasApas = null; eteindre(); trace.innerHTML = ""; verdict.innerHTML = ""; }, executer: executer, tous: tous};
    })(conf.banc);

    /* une seconde passe une fois les polices et la mise en page posées */
    rendre();
    racine._sac = api; api.banc = banc;
    return api;
  }

  /* ── Glisser une étiquette (ou une case pleine) vers une case ── */
  function caseSous(ev){ var x = D.elementFromPoint(ev.clientX, ev.clientY); return x && x.closest(".sac-case:not(:disabled)"); }
  D.addEventListener("pointerdown", function(ev){
    var src = ev.target.closest(".sac-lab, .sac-case.pleine"); if (!src || src.disabled) return;
    if (ev.pointerType === "touch" && src.classList.contains("sac-case")) return;
    var r = src.closest(".sac"); if (!r || !r._sac) return;
    var de = src.getAttribute("data-case"), c = de ? r._sac.parId(de) : null;
    glisse = {id: ev.pointerId, x: ev.clientX, y: ev.clientY, src: src, api: r._sac, de: c, v: c ? lireV(c.f) : src.getAttribute("data-v"), f: null};
  });
  window.addEventListener("pointermove", function(ev){
    var g = glisse; if (!g || ev.pointerId !== g.id) return;
    if (!g.f) { if (Math.hypot(ev.clientX - g.x, ev.clientY - g.y) < 8) return; g.f = el("div", "sac-fantome"); g.f.textContent = g.api.tx(g.v); D.body.appendChild(g.f); g.src.classList.add("part"); }
    g.f.style.transform = "translate(" + ev.clientX + "px," + ev.clientY + "px) translate(-50%,-70%) rotate(-2deg)";
    $$(".sac-case.vise-glisse").forEach(function(x){ x.classList.remove("vise-glisse"); });
    var c = caseSous(ev); if (c && g.api.racine.contains(c)) c.classList.add("vise-glisse");
  });
  function lache(ev, annule){
    var g = glisse; if (!g || ev.pointerId !== g.id) return; glisse = null; if (!g.f) return;
    g.f.remove(); vientDeGlisser = true; setTimeout(function(){ vientDeGlisser = false; }, 0);
    var b = annule ? null : caseSous(ev);
    if (b && g.api.racine.contains(b)) { var c = g.api.parId(b.getAttribute("data-case")); if (g.de && g.de !== c) g.api.poser(g.de, null); g.api.poser(c, g.v); }
    else if (g.de && !annule) g.api.poser(g.de, null);
    choix = null; g.api.annulerCible(); g.api.rendre();
  }
  window.addEventListener("pointerup", function(ev){ lache(ev, false); });
  window.addEventListener("pointercancel", function(ev){ lache(ev, true); });

  function init(){ $$(".sac[data-sac]").forEach(function(r){ if (!r._sac) Schema(r); }); }
  window.SchemaACompleter = {init: init, Schema: Schema};
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", init); else init();
  /* la page remet ses réponses après coup (sauvegarde relue), un onglet caché s'ouvre : on repeint */
  window.addEventListener("load", function(){ $$(".sac").forEach(function(r){ if (r._sac) r._sac.rendre(); }); });
  D.addEventListener("click", function(ev){ if (ev.target.closest("[role=tab], .tab, .onglet, summary")) setTimeout(function(){ $$(".sac").forEach(function(r){ if (r._sac) r._sac.rendre(); }); }, 60); });
})();
