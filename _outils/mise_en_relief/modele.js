(function () {
  "use strict";
  var D = document, mots = [].slice.call(D.querySelectorAll(".retenir .mr-mot")), barre = D.querySelector(".mr-barre"), outils = D.querySelector(".toolbar"); if (!mots.length || !barre || !outils) return;
  function cle(s) { return s.toLowerCase().replace(/[\s\u00a0]+/g, " ").trim(); }
  function el(b, c, t) { var x = D.createElement(b); if (c) x.className = c; if (t) x.textContent = t; return x; }
  var actif = false, etat = [], cases = [], aussi = [], pieds = [];

  /* le même mot, au lexique et dans le titre de la partie, se cache et revient en même temps : sinon la case ne teste rien */
  function dansTitre(h, k) {
    var L = []; if (!h) return L;
    [].slice.call(h.childNodes).forEach(function (n) {
      if (n.nodeType !== 3) return; var t = n.nodeValue.replace(/\u00a0/g, " "), j = t.toLowerCase().indexOf(k); if (j < 0) return;
      var s = el("span", "", n.nodeValue.substr(j, k.length)); h.insertBefore(D.createTextNode(n.nodeValue.slice(0, j)), n); h.insertBefore(s, n); n.nodeValue = n.nodeValue.slice(j + k.length); L.push(s);
    });
    return L;
  }
  mots.forEach(function (m, i) {
    var k = cle(m.getAttribute("data-mot") || m.textContent); aussi[i] = dansTitre(m.closest(".bloc").querySelector("h2"), cle(m.textContent));
    [].forEach.call(D.querySelectorAll("dl.lexique dt"), function (dt) { var n = dt.firstChild; if (n && n.nodeType === 3 && cle(n.nodeValue) === k) aussi[i].push(dt); });
  });
  var reponses = [].slice.call(D.querySelectorAll(".cartes .r"));

  function compte() { var s = 0, r = 0; etat.forEach(function (e) { if (e === "su") s++; if (e === "revoir") r++; }); return { su: s, revoir: r, reste: etat.filter(function (e) { return e === "cache" || e === "vu"; }).length }; }
  function peindre() {
    var c = compte();
    mots.forEach(function (m, i) {
      var cache = actif && etat[i] === "cache"; m.classList.toggle("mr-cache", cache); cases[i].hidden = !cache; cases[i].style.display = cache ? "" : "none";
      m.classList.toggle("mr-su", actif && etat[i] === "su"); m.classList.toggle("mr-arevoir", actif && etat[i] === "revoir");
      aussi[i].forEach(function (x) { x.classList.toggle("mr-voile", cache); if (cache) x.setAttribute("aria-hidden", "true"); else x.removeAttribute("aria-hidden"); });
    });
    reponses.forEach(function (r) { r.classList.toggle("mr-cache", actif && c.reste > 0); });
    pieds.forEach(function (p) { p.hidden = !actif; if (!actif || !p.mr_fini()) p.mr_relu = false; p.mr_reste.forEach(function (x) { x.classList.toggle("mr-replie", actif && !p.mr_relu); }); });
  }
  function dire(pied, i, dernier) {
    pied.textContent = ""; var c = compte();
    if (i >= 0) {
      pied.appendChild(D.createTextNode("« ")); pied.appendChild(el("b", "", mots[i].textContent)); pied.appendChild(D.createTextNode(" » : tu l'avais ?"));
      [["mr-oui", "✔ Oui", "su"], ["mr-non", "↻ Pas encore", "revoir"]].forEach(function (x) { var b = el("button", x[0], x[1]); b.type = "button"; b.addEventListener("click", function () { etat[i] = x[2]; peindre(); suite(i); }); pied.appendChild(b); });
    } else if (c.reste || !dernier) pied.appendChild(D.createTextNode(pied.mr_fini() ? "Partie terminée." : "Dis le mot dans ta tête, puis touche la case pour vérifier."));
    else {
      pied.appendChild(D.createTextNode(c.revoir ? "Tu as tout vérifié. Il reste " + c.revoir + (c.revoir > 1 ? " mots" : " mot") + " à revoir : relis " + (c.revoir > 1 ? "leur partie" : "sa partie") + ", puis recommence." : "Tu retrouves tous les mots. Explique maintenant une partie à voix haute, sans lire."));
      if (c.revoir) { var b = el("button", "mr-refaire", "↻ Refaire " + (c.revoir > 1 ? "ces " + c.revoir + " mots" : "ce mot")); b.type = "button"; b.addEventListener("click", function () { var p = -1; etat = etat.map(function (e, k) { if (e === "revoir" && p < 0) p = k; return e === "revoir" ? "cache" : e; }); peindre(); pieds.forEach(function (x) { dire(x, -1); }); if (p >= 0) cases[p].focus(); }); pied.appendChild(b); }
    }
    if (i < 0 && pied.mr_fini() && !pied.mr_relu) { var l = el("button", "mr-relire", "👁 Relire l'exemple et le piège"); l.type = "button"; l.addEventListener("click", function () { pied.mr_relu = true; peindre(); dire(pied, -1, dernier); var x = pied.mr_reste[0]; if (x) { x.tabIndex = -1; x.focus({ preventScroll: true }); } }); pied.appendChild(l); }
    pied.appendChild(el("span", "mr-compte", "✔ " + c.su + " su" + (c.su > 1 ? "s" : "") + " · ↻ " + c.revoir + " à revoir · " + mots.length + " mots"));
  }
  function suite(i) {
    pieds.forEach(function (p) { dire(p, -1, p === pieds[mots[i].mr_pied]); });
    var k, n = mots.length; for (k = 1; k <= n; k++) { var j = (i + k) % n; if (etat[j] === "cache" && cases[j].offsetParent) { cases[j].focus({ preventScroll: cases[j].closest(".bloc") === mots[i].closest(".bloc") }); return; } }
    var r = pieds[mots[i].mr_pied].querySelector(".mr-refaire,.mr-relire"); if (r) r.focus({ preventScroll: true });
  }
  mots.forEach(function (m, i) {
    var c = el("button", "mr-case", "?"); c.type = "button"; c.setAttribute("aria-label", "Mot caché " + (i + 1) + " sur " + mots.length + " : dis-le, puis touche pour vérifier"); c.style.display = "none"; m.parentNode.insertBefore(c, m); cases[i] = c; etat[i] = "clair";
    var boite = m.closest(".retenir"), p = boite.nextElementSibling; if (!p || !p.classList.contains("mr-suite")) { p = el("p", "mr-suite"); p.setAttribute("aria-live", "polite"); p.hidden = true; p.mr_reste = [].filter.call(boite.parentNode.children, function (x) { return x !== boite && !/^(H2|A)$/.test(x.tagName); }); boite.parentNode.insertBefore(p, boite.nextSibling); p.mr_mots = []; p.mr_fini = function () { return this.mr_mots.every(function (k) { return etat[k] === "su" || etat[k] === "revoir"; }); }; pieds.push(p); }
    p.mr_mots.push(i); m.mr_pied = pieds.indexOf(p);
    c.addEventListener("click", function () { etat[i] = "vu"; peindre(); dire(p, i); var o = p.querySelector(".mr-oui"); if (o) o.focus({ preventScroll: true }); });
  });
  var bouton = el("button", "btn mr-bouton", "🙈 Je me teste : cacher les mots à savoir"); bouton.type = "button"; bouton.setAttribute("aria-pressed", "false"); outils.insertBefore(D.createTextNode(" "), barre); outils.insertBefore(bouton, barre);
  bouton.addEventListener("click", function () {
    actif = !actif; D.body.classList.toggle("mr-actif", actif); etat = mots.map(function () { return actif ? "cache" : "clair"; }); bouton.setAttribute("aria-pressed", String(actif)); bouton.textContent = actif ? "👁 Montrer tous les mots" : "🙈 Je me teste : cacher les mots à savoir";
    barre.textContent = actif ? mots.length + " mots sont cachés. Lis la phrase, dis le mot, touche la case. Rien n'est noté ni enregistré ; tu peux aussi imprimer la fiche à trous." : ""; peindre(); pieds.forEach(function (p) { dire(p, -1); });
  });
})();
