/*! relief.js — les mots en relief (skill mots-en-relief). SOURCE UNIQUE : posée dans les pages par
   poser_relief.py, entre deux marqueurs. Ne pas la modifier dans une page.

   Ce que fait ce script, et rien d'autre :
     1. une notion (data-relief="n" avec data-def) se touche, se survole à la souris ou s'ouvre au clavier : sa
        définition s'affiche près du mot ; une notion marquée data-relief-renvoi prend la définition de la même notion
        ailleurs dans la page (un bloc écrit par un outil ne porte pas la définition : il renvoie) ;
     2. un emplacement [data-relief-legende] reçoit la légende des formes que la page emploie ;
     3. une zone [data-relief-cache] reçoit le bouton « Cacher les mots à retenir » (les notions deviennent des trous
        que l'élève retrouve, puis touche pour vérifier).
   Sans ce script, la page reste entière : les formes sont posées par la feuille de style seule.
   Aucun réseau, aucun stockage, aucune dépendance ; fonctionne hors ligne et en file://. */
(function () {
  "use strict";
  if (window.Relief) return;

  var doc = document;
  var NOTION = '[data-relief="n"]';
  var NOTION_DEFINIE = '[data-relief="n"][data-def]';
  var NOTION_OUVRABLE = NOTION_DEFINIE + ',[data-relief="n"][data-relief-renvoi]';
  var SURVOL = window.matchMedia ? window.matchMedia("(hover: hover) and (pointer: fine)") : null;
  var COMMANDES = "a[href],button,label,summary,select,option,textarea,input";
  var LEGENDE = [
    ["n", "mot à retenir", "touche-le ou survole-le : sa définition s’ouvre"],
    ["l", "donc", "un mot qui relie deux idées"],
    ["v", "n’est pas", "attention, piège"],
    ["c", "Compare", "ce que tu dois faire"]
  ];
  var fiche = null, parties = null, ouvertPar = null, popover = false, audio = null, attente = 0;
  var parSurvol = false, minuterie = 0;

  function cleDe(el) {
    return (el.getAttribute("data-terme") || el.textContent).replace(/\s+/g, " ").trim().toLowerCase();
  }
  /* la notion qui porte la définition : elle-même, ou la même notion ailleurs dans la page */
  function sourceDe(el) {
    if (el.hasAttribute("data-def")) return el;
    if (!el.hasAttribute("data-relief-renvoi")) return null;
    var cle = cleDe(el), liste = doc.querySelectorAll(NOTION_DEFINIE);
    for (var i = 0; i < liste.length; i++) if (cleDe(liste[i]) === cle) return liste[i];
    return null;
  }
  function annulerMinuterie() {
    if (minuterie) { clearTimeout(minuterie); minuterie = 0; }
  }

  function zoneEteinte(el) {
    var z = el.closest("[data-relief-zone]");
    return !!z && z.getAttribute("data-relief-zone") === "aucun";
  }
  function dansUneCommande(el) {
    var c = el.parentElement && el.parentElement.closest(COMMANDES);
    return !!c;
  }
  function estNatif(el) {
    return el.tagName === "A" || el.tagName === "BUTTON";
  }
  function rendreTouchable(el) {
    if (el.hasAttribute("data-relief-pret")) return;
    el.setAttribute("data-relief-pret", "");
    if (estNatif(el)) return;
    if (!el.hasAttribute("tabindex")) el.setAttribute("tabindex", "0");
    el.setAttribute("role", "button");
  }

  /* ---------- 1. La définition au toucher ---------- */

  function preparer(racine) {
    var liste = racine.querySelectorAll ? racine.querySelectorAll(NOTION_OUVRABLE) : [];
    for (var i = 0; i < liste.length; i++) {
      var el = liste[i];
      if (el.hasAttribute("data-relief-pret") || zoneEteinte(el) || dansUneCommande(el) || !sourceDe(el)) continue;
      rendreTouchable(el);
      el.setAttribute("aria-haspopup", "dialog");
      el.setAttribute("aria-expanded", "false");
    }
  }

  function creer(nom, classe, texte) {
    var el = doc.createElement(nom);
    if (classe) el.className = classe;
    if (texte) el.textContent = texte;
    return el;
  }

  function creerFiche() {
    fiche = creer("div", "relief-fiche");
    fiche.id = "relief-fiche";
    fiche.setAttribute("role", "dialog");
    fiche.setAttribute("tabindex", "-1");
    parties = {
      mot: creer("strong", "relief-fiche-mot"),
      def: creer("p", "relief-fiche-def"),
      ex: creer("p", "relief-fiche-ex"),
      ecouter: creer("button", "relief-fiche-ecouter", "🔊 Écouter"),
      fermer: creer("button", "relief-fiche-fermer", "✕")
    };
    parties.ecouter.type = "button";
    parties.fermer.type = "button";
    parties.fermer.setAttribute("aria-label", "Fermer la définition");
    fiche.appendChild(parties.mot);
    fiche.appendChild(parties.def);
    fiche.appendChild(parties.ex);
    fiche.appendChild(parties.ecouter);
    fiche.appendChild(parties.fermer);
    /* popover « manual » : la fiche passe au-dessus des barres fixes (mode mission), et c'est ce script qui décide
       quand elle se ferme — un second toucher sur le même mot la referme au lieu de la rouvrir. */
    popover = typeof fiche.showPopover === "function";
    if (popover) fiche.setAttribute("popover", "manual");
    parties.ecouter.addEventListener("click", ecouter);
  }

  function remplir(el) {
    var source = sourceDe(el) || el;
    var mot = el.getAttribute("data-terme") || source.getAttribute("data-terme") || el.textContent.replace(/\s+/g, " ").trim();
    var ex = source.getAttribute("data-ex");
    var son = source.getAttribute("data-audio");
    parties.mot.textContent = mot;
    parties.def.textContent = source.getAttribute("data-def");
    parties.ex.textContent = "";
    parties.ex.hidden = !ex;
    if (ex) {
      parties.ex.appendChild(creer("b", "", "Exemple : "));
      parties.ex.appendChild(doc.createTextNode(ex));
    }
    parties.ecouter.hidden = !son;
    parties.ecouter.setAttribute("data-src", son || "");
    fiche.setAttribute("aria-label", "Définition : " + mot);
  }

  function ecouter() {
    var src = parties.ecouter.getAttribute("data-src");
    if (!src) return;
    if (audio) { audio.pause(); audio = null; }
    try {
      audio = new Audio(src);
      audio.addEventListener("error", function () { parties.ecouter.hidden = true; });
      var lecture = audio.play();
      if (lecture && lecture.catch) lecture.catch(function () { parties.ecouter.hidden = true; });
    } catch (e) { parties.ecouter.hidden = true; }
  }

  function placer() {
    attente = 0;
    if (!ouvertPar || !fiche) return;
    var r = ouvertPar.getBoundingClientRect();
    var largeur = doc.documentElement.clientWidth, hauteur = window.innerHeight, marge = 8;
    if ((!r.width && !r.height) || r.bottom < 0 || r.top > hauteur) { fermer(false); return; }
    var fw = fiche.offsetWidth, fh = fiche.offsetHeight;
    var x = Math.max(marge, Math.min(r.left, largeur - fw - marge));
    var dessous = r.bottom + marge, dessus = r.top - fh - marge;
    var y = (dessous + fh <= hauteur - marge || dessus < marge) ? dessous : dessus;
    y = Math.max(marge, Math.min(y, hauteur - fh - marge));
    fiche.style.left = Math.round(x) + "px";
    fiche.style.top = Math.round(y) + "px";
  }
  function replacer() {
    if (ouvertPar && !attente) attente = window.requestAnimationFrame(placer);
  }

  function ouvrir(el, auClavier) {
    if (!fiche) creerFiche();
    if (ouvertPar) fermer(false);
    remplir(el);
    /* dans un <dialog> ouvert en modal, le reste de la page est inerte : la fiche loge dans le dialogue */
    var hote = el.closest("dialog[open]") || doc.body;
    if (fiche.parentNode !== hote) hote.appendChild(fiche);
    ouvertPar = el;
    parSurvol = false;
    el.setAttribute("aria-expanded", "true");
    el.setAttribute("aria-controls", fiche.id);
    fiche.classList.add("relief-ouverte");
    if (popover) {
      try { fiche.showPopover(); } catch (e) { popover = false; fiche.removeAttribute("popover"); }
    }
    placer();
    if (auClavier) fiche.focus({ preventScroll: true });
  }

  function fermer(rendreLeFocus) {
    annulerMinuterie();
    if (!ouvertPar) return;
    var el = ouvertPar;
    ouvertPar = null;
    parSurvol = false;
    el.setAttribute("aria-expanded", "false");
    if (audio) { audio.pause(); audio = null; }
    fiche.classList.remove("relief-ouverte");
    if (popover) { try { fiche.hidePopover(); } catch (e) { /* déjà fermée */ } }
    if (rendreLeFocus && el.focus) el.focus({ preventScroll: true });
  }

  /* ---------- 2. La légende ---------- */

  function poserLegendes(racine) {
    var places = racine.querySelectorAll ? racine.querySelectorAll("[data-relief-legende]:not([data-relief-pret])") : [];
    for (var i = 0; i < places.length; i++) {
      var place = places[i];
      place.setAttribute("data-relief-pret", "");
      var volet = creer("details", "relief-legende");
      if (place.getAttribute("data-relief-legende") === "ouverte") volet.open = true;
      volet.appendChild(creer("summary", "", "🔎 Les mots en relief"));
      var liste = creer("ul");
      for (var j = 0; j < LEGENDE.length; j++) {
        var code = LEGENDE[j][0];
        if (!doc.querySelector('[data-relief="' + code + '"]')) continue;
        var ligne = creer("li");
        var exemple = creer("span", "", LEGENDE[j][1]);
        exemple.setAttribute("data-relief", code);
        ligne.appendChild(exemple);
        ligne.appendChild(creer("span", "", LEGENDE[j][2]));
        liste.appendChild(ligne);
      }
      if (!liste.children.length) continue;
      volet.appendChild(liste);
      place.appendChild(volet);
    }
  }

  /* ---------- 3. Les mots cachés ---------- */

  function notionsDe(zone) {
    return zone.querySelectorAll(NOTION);
  }
  function estCachee(el) {
    return !!el.closest(".relief-masque") && !el.classList.contains("relief-revele");
  }
  function compter(zone) {
    var mots = notionsDe(zone), trouves = 0;
    for (var i = 0; i < mots.length; i++) if (mots[i].classList.contains("relief-revele")) trouves++;
    var compte = zone.reliefBarre.querySelector(".relief-cache-compte");
    if (!zone.classList.contains("relief-masque")) compte.textContent = "";
    else if (trouves === mots.length) compte.textContent = "Tous les mots sont retrouvés : " + trouves + " sur " + mots.length + ".";
    else compte.textContent = trouves + (trouves > 1 ? " mots retrouvés" : " mot retrouvé") + " sur " + mots.length;
  }
  function liberer(el) {
    el.removeAttribute("aria-label");
    if (el.hasAttribute("data-relief-prete")) {
      el.removeAttribute("data-relief-prete");
      el.removeAttribute("data-relief-pret");
      el.removeAttribute("tabindex");
      el.removeAttribute("role");
      if (el.hasAttribute("data-def") && el.parentNode) preparer(el.parentNode);
    }
  }
  function basculer(zone) {
    var cacher = !zone.classList.contains("relief-masque");
    var mots = notionsDe(zone), barre = zone.reliefBarre;
    if (ouvertPar) fermer(false);
    zone.classList.toggle("relief-masque", cacher);
    for (var i = 0; i < mots.length; i++) {
      var el = mots[i];
      el.classList.remove("relief-revele");
      if (cacher) {
        if (!el.hasAttribute("data-relief-pret") && !dansUneCommande(el)) {
          rendreTouchable(el);
          el.setAttribute("data-relief-prete", "");
        }
        el.setAttribute("aria-label", "mot caché");
      } else liberer(el);
    }
    var bouton = barre.querySelector(".relief-cache-bouton");
    bouton.textContent = cacher ? "👁 Montrer tous les mots" : "🙈 Cacher les mots à retenir";
    bouton.setAttribute("aria-pressed", cacher ? "true" : "false");
    barre.querySelector(".relief-cache-aide").hidden = !cacher;
    compter(zone);
  }
  function reveler(el) {
    var zone = el.closest(".relief-masque");
    el.classList.add("relief-revele");
    liberer(el);
    if (zone && zone.reliefBarre) compter(zone);
  }
  function poserCaches(racine) {
    var zones = racine.querySelectorAll ? racine.querySelectorAll("[data-relief-cache]:not([data-relief-pret])") : [];
    for (var i = 0; i < zones.length; i++) {
      var zone = zones[i];
      if (!notionsDe(zone).length || zoneEteinte(zone) || !zone.parentNode) continue;
      zone.setAttribute("data-relief-pret", "");
      var barre = creer("div", "relief-cache-barre");
      var bouton = creer("button", "relief-cache-bouton", "🙈 Cacher les mots à retenir");
      bouton.type = "button";
      bouton.setAttribute("aria-pressed", "false");
      var compte = creer("span", "relief-cache-compte");
      compte.setAttribute("aria-live", "polite");
      var aide = creer("p", "relief-cache-aide",
        "Retrouve chaque mot dans ta tête, ou écris-le sur une feuille de brouillon. Puis touche le trou pour vérifier.");
      aide.hidden = true;
      barre.appendChild(bouton);
      barre.appendChild(compte);
      barre.appendChild(aide);
      zone.parentNode.insertBefore(barre, zone);
      zone.reliefBarre = barre;
      bouton.addEventListener("click", basculer.bind(null, zone));
    }
  }

  /* ---------- Écoutes : une seule de chaque, pour toute la page (un écran recopié par le mode mission marche aussi) ---------- */

  doc.addEventListener("click", function (e) {
    var cible = e.target;
    if (!cible || !cible.closest) return;
    var notion = cible.closest(NOTION);
    if (notion && estCachee(notion)) { e.preventDefault(); reveler(notion); return; }
    if (fiche && fiche.contains(cible)) {
      if (cible.closest(".relief-fiche-fermer")) fermer(true);
      return;
    }
    if (notion && notion.hasAttribute("data-relief-pret") && !zoneEteinte(notion) && sourceDe(notion)) {
      e.preventDefault(); /* un lien vers le lexique reste le repli sans script ; avec le script, la fiche suffit */
      annulerMinuterie();
      /* ouverte par le survol : le clic la garde ouverte (elle ne se fermera plus quand la souris s'éloigne) */
      if (ouvertPar === notion && parSurvol) { parSurvol = false; return; }
      if (ouvertPar === notion) fermer(false); else ouvrir(notion, false);
      return;
    }
    if (ouvertPar) fermer(false);
  });

  doc.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && ouvertPar) { fermer(true); return; }
    if (e.key !== "Enter" && e.key !== " ") return;
    var cible = e.target;
    if (!cible || !cible.matches || !cible.matches(NOTION) || estNatif(cible)) return;
    if (estCachee(cible)) { e.preventDefault(); reveler(cible); return; }
    if (!cible.hasAttribute("data-relief-pret") || !sourceDe(cible)) return;
    e.preventDefault();
    annulerMinuterie();
    if (ouvertPar === cible && !parSurvol) fermer(true); else { ouvrir(cible, true); parSurvol = false; }
  });

  /* À la souris seulement (un écran tactile n'a pas de survol) : la définition s'ouvre quand le pointeur s'arrête sur
     le mot, et se referme quand il le quitte — sauf s'il passe sur la fiche, ou si un clic l'a gardée ouverte. */
  doc.addEventListener("mouseover", function (e) {
    if (!SURVOL || !SURVOL.matches) return;
    var cible = e.target;
    if (!cible || !cible.closest) return;
    if (fiche && fiche.contains(cible)) { annulerMinuterie(); return; }
    var notion = cible.closest(NOTION);
    if (!notion || !notion.hasAttribute("data-relief-pret") || zoneEteinte(notion) || estCachee(notion) || !sourceDe(notion)) return;
    annulerMinuterie();
    if (ouvertPar === notion) return;
    if (ouvertPar && !parSurvol) return; /* une fiche gardée ouverte par un clic ne se remplace pas au passage */
    minuterie = setTimeout(function () {
      minuterie = 0;
      if (ouvertPar && !parSurvol) return;
      ouvrir(notion, false);
      parSurvol = true;
    }, 180);
  });
  doc.addEventListener("mouseout", function (e) {
    if (!SURVOL || !SURVOL.matches) return;
    var cible = e.target, vers = e.relatedTarget;
    if (!cible || !cible.closest) return;
    if (!cible.closest(NOTION) && !(fiche && fiche.contains(cible))) return;
    if (vers && ((fiche && fiche.contains(vers)) || (ouvertPar && ouvertPar.contains(vers)))) return;
    annulerMinuterie();
    if (ouvertPar && parSurvol) minuterie = setTimeout(function () { minuterie = 0; if (parSurvol) fermer(false); }, 260);
  });

  window.addEventListener("scroll", replacer, true);
  window.addEventListener("resize", replacer);

  function appliquer(racine) {
    racine = racine || doc;
    preparer(racine);
    poserLegendes(racine);
    poserCaches(racine);
  }

  function demarrer() {
    appliquer(doc);
    /* ce qu'un autre script ajoute plus tard (écran de mission recopié, correction dépliée) est préparé à son tour */
    if (window.MutationObserver && doc.body) {
      new MutationObserver(function (lots) {
        for (var i = 0; i < lots.length; i++) {
          var ajouts = lots[i].addedNodes;
          for (var j = 0; j < ajouts.length; j++) {
            var noeud = ajouts[j];
            if (noeud.nodeType !== 1 || noeud === fiche || (fiche && fiche.contains(noeud))) continue;
            if (noeud.matches && noeud.matches(NOTION_DEFINIE)) preparer(noeud.parentNode || doc);
            appliquer(noeud);
          }
        }
      }).observe(doc.body, { childList: true, subtree: true });
    }
  }

  window.Relief = { version: "2", appliquer: appliquer, fermer: function () { fermer(false); } };
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", demarrer); else demarrer();
})();
