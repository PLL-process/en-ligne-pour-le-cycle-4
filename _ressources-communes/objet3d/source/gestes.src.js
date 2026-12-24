// Les trois gestes de la vue réaliste (24/12/2026) : S'APPROCHER d'une pièce (toucher son numéro, ou sa ligne dans la légende), se faire
// INTERROGER (« Touche : la pompe »), et ZOOMER tout près, vers ce qui est sous le doigt ou la souris. Rien ne bouge seul (n°175) : la vue ne
// glisse qu'après un toucher, et d'un coup si l'élève a demandé moins de mouvement ou si le poste est lent.
// Le nom d'un numéro reste l'affaire du bloc « film_reperes » de la page (n°392) : ici on l'écoute, on ne le redit pas. Les noms de
// l'interrogation se lisent dans la légende écrite sous la figure ; rien n'est noté, rien n'est enregistré.
import * as THREE from 'three';

// « Pompe dans le réservoir » → « la pompe dans le réservoir » : l'article vient de cette liste ; un mot inconnu s'en passe
const GENRES = {
  la: 'antenne bague batterie béquille borne caisse carte chaîne coque courroie fente fourche girouette hélice lampe led lentille moulure pédale photorésistance pièce pile plaque plinthe poignée pompe prise puce résistance roue selle sonde terre tige trappe vanne vis',
  le: 'bac bloc boîtier bouton buzzer câble cadre capteur circuit clavier coffret connecteur contrôleur couvercle dé détecteur disque frein fusible guidon haut-parleur lecteur mât module moteur moyeu panneau pied plateau porte-bagages poteau régulateur relais réservoir ressort rouleau socle support tube tuyau ventilateur verrou voyant',
  'l’': 'accumulateur afficheur aimant alimentation ampoule anémomètre antivol arbre axe eau écran électroaimant embase engrenage étrier imprimante interrupteur',
  les: 'boutons capteurs câbles coupelles fils led leds moteurs pales pattes pédales piles pistes plants roues vis',
};
const articleDe = (mot) => { const m = mot.toLowerCase(); for (const a of ['la', 'le', 'l’', 'les']) if (GENRES[a].split(' ').includes(m)) return a === 'l’' ? a : a + ' '; return ''; };
export function nomCourt(li) {
  const gras = li.querySelector(':scope > b, :scope > strong');
  let t = (gras || li).textContent.replace(/\s+/g, ' ').trim().split(/\s*[(:;,]|\s+[—–]\s|\s+qui\s|\.(\s|$)/)[0].trim();
  const bas = (s) => s.replace(/^\S+/, (m) => (/^[A-ZÀ-Ý](['’][A-ZÀ-Ý]?)?[^A-ZÀ-Ý]*$/.test(m) && m.length > 1 ? m.toLowerCase() : m));      // LED, CyberPi gardent leurs capitales
  if (/^(l['’]|(le|la|les|un|une|des)\s)/i.test(t)) return bas(t);
  const bouts = t.split(' et ').map(bas), articles = bouts.map(b => articleDe(b.split(' ')[0]));
  return articles.every(Boolean) ? bouts.map((b, i) => articles[i] + b).join(' et ') : bas(t);
}
// la légende numérotée qui suit la figure (même recherche que film_reperes)
function legendeDe(fig) {
  for (let x = fig; x && x !== document.body; x = x.parentNode) {
    for (let y = x.nextElementSibling; y; y = y.nextElementSibling) {
      if (y.tagName === 'OL') return y;
      const o = y.querySelector && y.querySelector('ol'); if (o) return o;
      if (/^(SECTION|H2|H3)$/.test(y.tagName)) return null;
    }
    if (x.tagName === 'DETAILS' || x.tagName === 'SECTION') return null;
  }
  return null;
}
const creer = (tag, classe, texte) => { const e = document.createElement(tag); if (classe) e.className = classe; if (texte) e.textContent = texte; return e; };
const bouton = (classe, texte) => { const b = creer('button', classe, texte); b.type = 'button'; return b; };

/** v : {boite, camera, controles, scene, modele, etiquettes [{numero, piece, objet, cache, pastille, vue}], dessiner, remettre, calme, lent(), depart} */
export function brancherGestes(v) {
  const {boite, camera, controles, scene, modele, etiquettes, dessiner, remettre, calme} = v;
  const toile = boite.querySelector('canvas'), DEPART = v.depart, PROCHE = 0.05 * DEPART, LOIN = 0.28 * DEPART, pivot = controles.target.clone();
  const versDepart = camera.position.clone().sub(pivot).normalize(), parNumero = new Map(etiquettes.map(e => [e.numero, e]));
  const ol = legendeDe(boite), lignes = new Map(), noms = new Map();
  if (ol) { let rang = 0; for (const li of ol.children) { if (li.tagName !== 'LI') continue; const a = li.getAttribute('value'); rang = a ? parseInt(a, 10) : rang + 1; if (parNumero.has(rang)) { lignes.set(rang, li); noms.set(rang, nomCourt(li)); } } }
  let ici = null, glisse = 0, interne = false, rayonVu = DEPART, jeu = null;

  /* ── ce qui est sous le doigt ── */
  const lanceur = new THREE.Raycaster(), ndc = new THREE.Vector2(), clair = o => [].concat(o.material).some(m => m.userData && m.userData.clair);
  const nette = q => { const p = [].concat(q.object.material)[0].clippingPlanes; return !p || !p.length || p.every(c => c.distanceToPoint(q.point) >= 0); };      // la moitié retirée par la coupe ne se touche plus
  const lancer = (x, y) => { const R = toile.getBoundingClientRect(); ndc.set((x - R.left) / R.width * 2 - 1, 1 - (y - R.top) / R.height * 2); camera.updateMatrixWorld(); lanceur.setFromCamera(ndc, camera); return lanceur.intersectObject(modele, true).filter(nette); };
  const numeroDe = o => { while (o && o.parent !== modele) o = o.parent; const e = o && etiquettes.find(q => q.piece === o); return e ? e.numero : null; };
  /** les pièces touchées : la première opaque, et les transparentes qui sont devant (la cuve devant la pompe) */
  const touchees = (x, y) => { const vues = [], t = lancer(x, y); for (const q of t) { const n = numeroDe(q.object); if (!vues.includes(n)) vues.push(n); if (!clair(q.object)) return {vues, fond: n, plein: true}; } return {vues, fond: vues.length ? vues[0] : null, plein: false}; };
  const pastilleSous = (x, y) => { let vu = null, mieux = 1e9; for (const e of etiquettes) { const R = e.pastille.getBoundingClientRect(), d = (x - R.left - R.width / 2) ** 2 + (y - R.top - R.height / 2) ** 2, r = R.width / 2 + 8; if (R.width && d < r * r && d < mieux) { mieux = d; vu = e; } } return vu; };

  /* ── la vue glisse d'un point de vue à un autre ── */
  const arreter = () => { cancelAnimationFrame(glisse); glisse = 0; };
  const figer = () => { const i = controles.enableDamping; controles.enableDamping = false; controles.update(); controles.enableDamping = i; };      // l'inertie d'un glisser récent s'arrête là
  const aller = (cible, vers, distance, apres) => {
    arreter(); figer(); controles.minDistance = Math.min(PROCHE, distance);
    const t0 = controles.target.clone(), o0 = camera.position.clone().sub(t0), a = new THREE.Spherical().setFromVector3(o0), b = new THREE.Spherical().setFromVector3(vers.clone().multiplyScalar(distance));
    let tour = (b.theta - a.theta) % (2 * Math.PI); if (tour > Math.PI) tour -= 2 * Math.PI; if (tour < -Math.PI) tour += 2 * Math.PI;
    const poser = k => { const s = new THREE.Spherical(a.radius * Math.pow(b.radius / a.radius, k), a.phi + (b.phi - a.phi) * k, a.theta + tour * k); controles.target.lerpVectors(t0, cible, k); camera.position.setFromSpherical(s).add(controles.target); camera.lookAt(controles.target); rayonVu = s.radius; };
    const finir = () => { poser(1); if (apres) apres(); controles.update(); rayonVu = camera.position.distanceTo(controles.target); dessiner(); };
    if (calme || v.lent()) return finir();
    const debut = performance.now(), DUREE = 650, pas = () => { const k = Math.min(1, (performance.now() - debut) / DUREE); if (k >= 1) { glisse = 0; return finir(); } poser(k * k * (3 - 2 * k)); dessiner(); glisse = requestAnimationFrame(pas); };
    glisse = requestAnimationFrame(pas);
  };
  controles.addEventListener('start', arreter);

  /* ── s'approcher ── */
  const libre = e => { if (!e.cache || !e.cache(versDepart)) return versDepart.clone(); let mieux = versDepart, d = -2; const w = new THREE.Vector3(); for (let i = 1; i <= 5; i++) for (let j = 0; j < 24; j++) { const h = i * 0.24, a = j / 24 * 2 * Math.PI; w.set(Math.cos(h) * Math.cos(a), Math.sin(h), Math.cos(h) * Math.sin(a)); if (!e.cache(w) && w.dot(versDepart) > d) { d = w.dot(versDepart); mieux = w.clone(); } } return mieux.clone(); };
  const approcher = n => {
    const e = parNumero.get(n), b = new THREE.Box3().setFromObject(e.piece), c = b.getCenter(new THREE.Vector3()), u = Array.isArray(e.vue) ? {de: e.vue, k: e.vue[3]} : e.vue || {}, dir = u.de ? new THREE.Vector3(u.de[0], u.de[1], u.de[2]).normalize() : libre(e);
    const avant = dir.clone().negate(), droite = new THREE.Vector3().crossVectors(avant, new THREE.Vector3(0, 1, 0)).normalize(), haut = new THREE.Vector3().crossVectors(droite, avant), t = Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2), nom = (boite.clientWidth < 330 ? 34 : 44) / Math.max(150, boite.clientHeight), tV = t * 0.84 * (1 - nom), tH = t * 0.84 * camera.aspect, w = new THREE.Vector3(); let d = 0;      // `nom` : la part de l'image que prend le nom, rangé en bas
    for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) { w.set(x, y, z).sub(c); d = Math.max(d, w.dot(dir) + Math.abs(w.dot(droite)) / tH, w.dot(dir) + Math.abs(w.dot(haut)) / tV); }
    if (u.vers) c.set(...u.vers); d *= u.k || 1;
    if (d > 0.9 * DEPART) { c.lerp(e.objet.position, 0.8); d = 0.45 * DEPART; } else if (d > 0.66 * DEPART) { c.lerp(e.objet.position, 0.15); d = 0.66 * DEPART; }      // une pièce qui traverse tout l'objet (un tuyau) : on regarde son numéro
    d = Math.max(1.4 * PROCHE, d); c.addScaledVector(haut, -0.8 * nom * d * t); ici = n; aller(c, dir, d); montrerLigne();
  };
  const revenir = () => { const loin = ici !== null; ici = null; montrerLigne(); arreter(); if (!loin) { remettre(); controles.minDistance = LOIN; rayonVu = DEPART; dessiner(); } else aller(pivot, versDepart, DEPART, () => { remettre(); controles.minDistance = LOIN; }); accorder(); };
  const montrerLigne = () => { for (const [n, li] of lignes) { li.classList.toggle('o3d-ici', n === ici); const b = li.querySelector('.o3d-voir'); if (b) b.setAttribute('aria-pressed', n === ici ? 'true' : 'false'); } };

  /* ── le nom du numéro (film_reperes) suit : ouvert sur la pièce dont on s'est approché, fermé sinon ── */
  const presser = p => { interne = true; p.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter', cancelable: true})); interne = false; };
  const accorder = () => { const n = jeu ? null : ici; for (const e of etiquettes) { const p = e.pastille; if (!p.hasAttribute('data-fr')) continue; const ouvert = p.getAttribute('aria-expanded') === 'true'; if (ouvert !== (e.numero === n)) { presser(p); if (e.numero === n) break; } } };
  const toucher = n => { if (jeu) jeu.repondre(n); else if (ici === n) return revenir(); else approcher(n); accorder(); };

  let pose = null;
  boite.addEventListener('pointerdown', ev => { pose = [ev.clientX, ev.clientY]; }, true);
  boite.addEventListener('click', ev => {
    if (!pose || Math.abs(ev.clientX - pose[0]) + Math.abs(ev.clientY - pose[1]) > 8) return;                                   // un glisser a tourné l'objet
    const e = pastilleSous(ev.clientX, ev.clientY); if (e) return toucher(e.numero); if (jeu) jeu.piece(ev.clientX, ev.clientY);
  });
  boite.addEventListener('keydown', ev => {
    if (interne) return; const p = ev.target.closest && ev.target.closest('.o3d-pastille'), e = p && etiquettes.find(q => q.pastille === p);
    if (e && (ev.key === 'Enter' || ev.key === ' ')) { ev.preventDefault(); setTimeout(() => toucher(e.numero), 0); }           // après film_reperes, qui ouvre ou ferme le nom
  }, true);

  /* ── la légende : une ligne vaut son numéro ── */
  for (const [n, li] of lignes) {
    li.classList.add('o3d-ligne'); const b = bouton('o3d-voir'); b.setAttribute('aria-label', 'Voir de près : ' + noms.get(n)); b.setAttribute('aria-pressed', 'false'); li.appendChild(b); b.addEventListener('keydown', ev => { if (ev.key === '0' && ici !== null) revenir(); });
    li.addEventListener('click', ev => { const a = ev.target.closest('a, button, summary, input, label, [role="button"], [tabindex]'); if (jeu || (a && a !== b && li.contains(a)) || String(getSelection())) return; setTimeout(() => toucher(n), 0); boite.scrollIntoView({block: 'nearest', behavior: calme ? 'auto' : 'smooth'}); });      // une fois le toucher fini : film_reperes ferme le nom quand on touche hors de la figure
  }

  /* ── zoomer vers ce qu'on montre, sans entrer dedans : la distance se compte depuis la surface touchée ── */
  controles.zoomToCursor = true; controles.minDistance = LOIN;
  const ancrer = (x, y) => {
    const t = lancer(x, y), h = t.find(q => !clair(q.object)) || t[0], axe = controles.target.clone().sub(camera.position), r = axe.length(); axe.divideScalar(r);
    if (h) { const s = Math.max(PROCHE, h.point.clone().sub(camera.position).dot(axe)); controles.target.copy(camera.position).addScaledVector(axe, s); controles.minDistance = PROCHE; rayonVu = s; } else controles.minDistance = Math.min(LOIN, r);
  };
  let roue = null; const doigts = new Map();
  boite.addEventListener('wheel', ev => { arreter(); if (!roue || ev.timeStamp - roue.t > 400 || Math.abs(ev.clientX - roue.x) + Math.abs(ev.clientY - roue.y) > 8) { ancrer(ev.clientX, ev.clientY); roue = {x: ev.clientX, y: ev.clientY}; } roue.t = ev.timeStamp; }, {capture: true, passive: true});
  boite.addEventListener('pointerdown', ev => { if (ev.pointerType !== 'touch') return; doigts.set(ev.pointerId, [ev.clientX, ev.clientY]); if (doigts.size === 2) { const [a, b] = [...doigts.values()]; ancrer((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); pose = null; } }, true);
  for (const nom of ['pointerup', 'pointercancel']) boite.addEventListener(nom, ev => doigts.delete(ev.pointerId), true);
  const auClavier = plus => { arreter(); const R = toile.getBoundingClientRect(); if (plus) ancrer(R.left + R.width / 2, R.top + R.height / 2); };
  /** à chaque image : le nom ouvert suit son numéro ; de près, il se range en bas, pour ne pas couvrir la pièce */
  const suivre = () => { const p = boite.querySelector('.o3d-pastille[aria-expanded="true"]'), b = p && boite.querySelector(':scope > .fr-bulle:not([hidden])'); if (!b) return; const F = boite.getBoundingClientRect(), R = p.getBoundingClientRect(), cx = R.left + R.width / 2 - F.left, cy = R.top + R.height / 2 - F.top, rr = R.width / 2, W = boite.clientWidth, H = boite.clientHeight, w = b.offsetWidth, h = b.offsetHeight, pres = ici !== null; b.style.left = Math.max(4, Math.min(W - w - 4, (pres ? W / 2 : cx) - w / 2)) + 'px'; b.style.top = Math.max(4, Math.min(H - h - (pres ? 10 : 4), pres ? H : cy + rr + 6 + h < H ? cy + rr + 6 : cy - rr - 6 - h)) + 'px'; };
  // en s'éloignant, la vue se recentre sur l'objet entier
  const recentrer = () => { if (glisse) return; const r = camera.position.distanceTo(controles.target); if (ici !== null) { if (r < 0.85 * DEPART || r < rayonVu * 1.001) { rayonVu = r; return; } ici = null; montrerLigne(); setTimeout(accorder, 0); }      // très reculé : l'élève a quitté la pièce
    if (r > rayonVu * 1.001) { const k = THREE.MathUtils.smoothstep(r / DEPART, 0.6, 0.97), d = pivot.clone().sub(controles.target).multiplyScalar(k); if (k > 0) { controles.target.add(d); camera.position.add(d); } } rayonVu = r; };

  /* ── « Interroge-moi » ── */
  const eclat = new THREE.MeshBasicMaterial({color: '#ffcf4d', transparent: true, opacity: 0.45, blending: THREE.AdditiveBlending, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, toneMapped: false}), lumiere = new THREE.Group(); lumiere.renderOrder = 50; scene.add(lumiere);
  const eclairer = n => { lumiere.clear(); if (n === null) return; parNumero.get(n).piece.traverse(o => { if (!o.isMesh) return; const m = new THREE.Mesh(o.geometry, eclat); m.matrixAutoUpdate = false; m.matrix.copy(o.matrixWorld); m.renderOrder = 50; lumiere.add(m); eclat.clippingPlanes = [].concat(o.material)[0].clippingPlanes; }); lumiere.updateMatrixWorld(true); };
  const btn = boite.id ? document.querySelector('.o3d-btn[aria-controls="' + boite.id + '"]') : null;
  if (noms.size >= 3) {
    const bloc = creer('div', 'o3d-jeu'), lancerJeu = bouton('o3d-btn', '🎯 Interroge-moi'), panneau = creer('div', 'o3d-panneau'), dit = creer('div', 'o3d-dit'), retour = creer('p', 'o3d-retour'), demande = creer('p', 'o3d-demande'), pied = creer('div', 'o3d-pied'), rang = creer('span', 'o3d-rang'), fin = bouton('o3d-btn', '✕ Arrêter');
    bloc.appendChild(lancerJeu); (btn || boite).insertAdjacentElement('afterend', bloc); dit.setAttribute('role', 'status'); dit.setAttribute('aria-atomic', 'true'); dit.append(retour, demande); pied.append(rang, fin); panneau.append(dit, pied); panneau.hidden = true; boite.insertAdjacentElement('afterend', panneau);
    const marquer = (n, classe) => { for (const e of etiquettes) e.pastille.classList.remove('o3d-juste', 'o3d-faux'); if (n) parNumero.get(n).pastille.classList.add(classe); };
    const noter = (e, cache) => { const p = e.pastille; if (cache) { p.dataset.o3dDit = p.getAttribute('aria-label') || ''; p.setAttribute('aria-label', 'Numéro ' + e.numero); if (!p.hasAttribute('data-fr')) { p.removeAttribute('aria-hidden'); p.setAttribute('role', 'button'); p.tabIndex = 0; } } else if (p.dataset.o3dDit !== undefined) { if (p.dataset.o3dDit) p.setAttribute('aria-label', p.dataset.o3dDit); else p.removeAttribute('aria-label'); delete p.dataset.o3dDit; } };
    const poser = (t, question) => { retour.textContent = t; retour.hidden = !t; demande.textContent = question ? 'Touche : ' : ''; if (question) demande.appendChild(creer('b', '', question)); demande.hidden = !question; };
    const quitter = () => { if (!jeu) return; jeu = null; boite.classList.remove('o3d-interroge'); ol.classList.remove('o3d-noms-caches'); etiquettes.forEach(e => noter(e, false)); lancerJeu.hidden = false; };
    const fermer = () => { quitter(); panneau.hidden = true; eclairer(null); marquer(null); dessiner(); lancerJeu.textContent = '🎯 Interroge-moi'; };
    const commencer = () => {
      const file = [...noms.keys()]; for (let i = file.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [file[i], file[j]] = [file[j], file[i]]; }
      const total = file.length; let i = 0, rate = 0, coups = 0; const dire = () => { rang.textContent = 'Question ' + (i + 1) + ' sur ' + total; };
      if (ici !== null) revenir(); eclairer(null); marquer(null);
      jeu = {
        repondre(n) {
          if (!noms.has(n)) return;
          if (n !== file[i]) { rate++; marquer(n, 'o3d-faux'); eclairer(null); poser('✘ Non, c’est ' + noms.get(n) + '. Cherche encore.' + (rate > 1 ? ' Tourne l’objet pour mieux voir.' : ''), noms.get(file[i])); return dessiner(); }
          if (!rate) coups++; rate = 0; marquer(n, 'o3d-juste'); eclairer(n); i++; const oui = '✔ Oui, c’est ' + noms.get(n) + '.';
          if (i < total) { poser(oui, noms.get(file[i])); dire(); } else { quitter(); poser(oui, ''); demande.append('Fini : ', creer('b', '', coups + ' sur ' + total), ' du premier coup.'); demande.hidden = false; rang.textContent = 'Les noms sont revenus dans la légende.'; fin.textContent = '✕ Fermer'; lancerJeu.textContent = '🎯 Recommencer'; }
          dessiner();
        },
        // la pièce elle-même : juste si celle qu'on demande est sous le doigt, même derrière une paroi transparente
        piece(x, y) {
          let t = touchees(x, y); const compte = q => q.vues.some(n => n !== null && noms.has(n));
          if (!compte(t)) { const autour = [[9, 0], [-9, 0], [0, 9], [0, -9], [7, 7], [-7, 7], [7, -7], [-7, -7]].map(([a, b]) => touchees(x + a, y + b)); t = autour.find(q => q.vues.includes(file[i])) || autour.find(compte) || t; }      // un doigt est plus large qu'un fil
          if (t.vues.includes(file[i])) return this.repondre(file[i]); const n = t.fond !== null && noms.has(t.fond) ? t.fond : t.vues.find(q => q !== null && noms.has(q));
          if (n) this.repondre(n); else if (t.vues.length) { marquer(null); poser('Cette pièce n’a pas de numéro. Cherche encore.', noms.get(file[i])); }
        },
      };
      boite.classList.add('o3d-interroge'); ol.classList.add('o3d-noms-caches'); etiquettes.forEach(e => noter(e, true)); accorder(); panneau.hidden = false; lancerJeu.hidden = true; fin.textContent = '✕ Arrêter';
      poser('', noms.get(file[0])); dire(); dessiner(); boite.focus({preventScroll: true}); boite.scrollIntoView({block: 'nearest', behavior: calme ? 'auto' : 'smooth'});
    };
    lancerJeu.addEventListener('click', commencer); fin.addEventListener('click', () => { fermer(); lancerJeu.focus({preventScroll: true}); });
    for (const e of [boite, panneau]) e.addEventListener('keydown', ev => { if (ev.key === 'Escape' && jeu) { ev.stopPropagation(); fermer(); lancerJeu.focus({preventScroll: true}); } });
  }
  const aide = document.getElementById(boite.getAttribute('data-o3d-aide') || ''); if (aide && !aide.querySelector('.o3d-aide-pres')) aide.appendChild(creer('span', 'o3d-aide-pres', ' Touche un numéro' + (lignes.size ? ' ou sa ligne dans la légende' : '') + ' : la vue s’approche. Touche-le encore pour revenir.'));
  /* pour le banc (_outils/objet3d/banc_vue.py) : un point de l'écran où la pièce n se touche elle-même, loin de tout numéro ; la distance de la surface sous un point */
  const ouEst = n => { const R = toile.getBoundingClientRect(), q = new THREE.Vector3(); let vu = null; parNumero.get(n).piece.traverse(o => { if (!o.isMesh) return; const p = o.geometry.attributes.position, pas = Math.max(1, Math.floor(p.count / 80)); for (let i = 0; i < p.count && !vu; i += pas) { q.fromBufferAttribute(p, i).applyMatrix4(o.matrixWorld).project(camera); const x = Math.round(R.left + (q.x + 1) / 2 * R.width), y = Math.round(R.top + (1 - q.y) / 2 * R.height); if (Math.abs(q.x) < 0.97 && Math.abs(q.y) < 0.97 && !pastilleSous(x, y) && touchees(x, y).fond === n) vu = [x, y]; } }); return vu; };
  const devant = (x, y) => { const t = lancer(x, y).find(q => !clair(q.object)); return t ? t.distance : null; };
  return {approcher, revenir, toucher, suivre, recentrer, auClavier, ouEst, devant, ici: () => ici};
}
