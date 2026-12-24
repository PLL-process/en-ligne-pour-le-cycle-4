// Objet 3D manipulable (28/11/2026 ; premier usage : le vélo-cargo de 5e_C3.1). Source de ../objet3d.js : ne pas modifier
// objet3d.js à la main, relancer construire.sh. Un seul script classique (IIFE, construit par esbuild) : il marche aussi
// en file:// (clé USB, réseau du collège), où les modules ES et fetch() sont refusés par le navigateur.
import * as THREE from 'three';
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {CSS2DRenderer, CSS2DObject} from 'three/examples/jsm/renderers/CSS2DRenderer.js';
import {creerRealiste, lireCache} from './realiste.src.js';
import {brancherGestes} from './gestes.src.js';

// La limite de la coupe se lit au dedans du triangle, même sur un bord adouci, dans toutes les matières (et dans le pochoir des bouchons) :
// sans cela, des points restent là où une pièce est partie.
for (const k of ['clipping_planes_pars_vertex', 'clipping_planes_pars_fragment']) THREE.ShaderChunk[k] = THREE.ShaderChunk[k].replace('varying vec3 vClipPosition', 'centroid varying vec3 vClipPosition');

function versOctets(b64) {
  const bin = atob(b64); const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out.buffer;
}

function webglDispo() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return false; }
}

// ── La coupe (05/12/2026, presse-papier de l'atelier CAO) ─────────────────────────────────────────────────────────
// options.coupe = {normale [x, y, z] (vers la caméra : la moitié de ce côté s'en va), libelle, fermer, curseur, aide}.
// Un plan coupe l'objet ; la matière coupée est BOUCHÉE et HACHURÉE, comme sur un dessin technique — sans bouchon, un
// solide coupé se lirait comme une coque vide (« le socle est creux ? »). Technique du pochoir (stencil) de l'exemple
// three.js webgl_clipping_stencil : pour chaque pièce, ses faces arrière ajoutent 1, ses faces avant retirent 1 ; là
// où le compte n'est pas nul, on est DANS la matière, et le bouchon s'y dessine. Une pièce = la réunion de ses
// maillages (le dé en a deux : le corps et le fond des points), sinon le compte serait faux.
// sens = 1 ou −1 : deux pièces voisines se hachurent dans deux sens, comme sur un dessin technique ; les maillages
// d'une même pièce (même couleur : la plinthe et la moulure, soudées en un socle) gardent le même sens.
function hachures(hexa, sens) {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d');
  g.fillStyle = hexa; g.fillRect(0, 0, 64, 64);
  g.strokeStyle = 'rgba(20,24,36,.8)'; g.lineWidth = 9;
  for (let k = -64; k <= 128; k += 32) {
    g.beginPath();
    if (sens < 0) { g.moveTo(k - 16, -16); g.lineTo(k + 80, 80); } else { g.moveTo(k - 16, 80); g.lineTo(k + 80, -16); }      // plus loin que le carreau : le trait ne s'interrompt pas d'un carreau à l'autre
    g.stroke();
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace;
  t.generateMipmaps = false; t.minFilter = THREE.LinearFilter;     // des traits nets, même petits
  return t;
}

// pxParUnite() : combien de pixels de l'écran fait une unité du modèle, là où regarde la caméra — les hachures gardent
// le même écart À L'ÉCRAN (un trait tous les 12 px), sur un téléphone comme sur un grand écran, quel que soit le zoom.
function preparerCoupe(scene, modele, opt, pxParUnite, solides) {
  const n = new THREE.Vector3(...(opt.normale || [0, 0, 1])).normalize();
  const plan = new THREE.Plane(n.clone().negate(), 0);            // garde n·p ≤ c : la moitié côté caméra s'en va
  const boite = new THREE.Box3().setFromObject(modele);
  const coins = [];
  for (const x of [boite.min.x, boite.max.x]) for (const y of [boite.min.y, boite.max.y]) for (const z of [boite.min.z, boite.max.z]) coins.push(n.dot(new THREE.Vector3(x, y, z)));
  const bas = Math.min(...coins), hautN = Math.max(...coins), milieu = boite.getCenter(new THREE.Vector3());
  const taille = boite.getSize(new THREE.Vector3()).length() * 1.2;
  const pieces = [], visibles = [];
  // rendu réaliste : une pièce a aussi des faces ouvertes (étiquettes, feuilles) ; le modèle apporte à part ses morceaux fermés
  if (solides && solides.length) { solides.forEach(s => pieces.push(s)); modele.traverse(o => { if (o.isMesh) visibles.push(o); }); }
  else modele.children.forEach(piece => {
    const parts = [];
    piece.traverse(o => { if (o.isMesh) parts.push(o); });
    if (!parts.length) return;
    // la géométrie de la pièce entière, en coordonnées du monde (l'objet ne bouge pas : seule la caméra tourne)
    const tableaux = parts.map(m => { const g = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone();
      g.applyMatrix4(m.matrixWorld); return g.attributes.position.array; });
    const tout = new Float32Array(tableaux.reduce((s, a) => s + a.length, 0));
    let k = 0; for (const a of tableaux) { tout.set(a, k); k += a.length; }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(tout, 3));
    const couleur = '#' + (parts[0].material.color ? parts[0].material.color.getHexString(THREE.SRGBColorSpace) : 'c0c0c0');
    pieces.push({geo, couleur});
    parts.forEach(m => visibles.push(m));
  });
  const groupe = new THREE.Group(); groupe.visible = false; scene.add(groupe);
  const bouchons = [], textures = [], sensDe = {};
  pieces.forEach(({geo, couleur}, i) => {
    const base = {depthWrite: false, depthTest: false, colorWrite: false, stencilWrite: true,
      stencilFunc: THREE.AlwaysStencilFunc, clippingPlanes: [plan]};
    const arr = new THREE.MeshBasicMaterial(Object.assign({}, base, {side: THREE.BackSide,
      stencilFail: THREE.IncrementWrapStencilOp, stencilZFail: THREE.IncrementWrapStencilOp, stencilZPass: THREE.IncrementWrapStencilOp}));
    const av = new THREE.MeshBasicMaterial(Object.assign({}, base, {side: THREE.FrontSide,
      stencilFail: THREE.DecrementWrapStencilOp, stencilZFail: THREE.DecrementWrapStencilOp, stencilZPass: THREE.DecrementWrapStencilOp}));
    const m0 = new THREE.Mesh(geo, arr), m1 = new THREE.Mesh(geo, av);
    m0.renderOrder = m1.renderOrder = i + 1;
    groupe.add(m0, m1);
    if (!(couleur in sensDe)) sensDe[couleur] = Object.keys(sensDe).length % 2 ? -1 : 1;
    const tex = hachures(couleur, sensDe[couleur]); textures.push(tex);
    const bouchon = new THREE.Mesh(new THREE.PlaneGeometry(taille, taille), new THREE.MeshBasicMaterial({map: tex, side: THREE.DoubleSide,
      stencilWrite: true, stencilRef: 0, stencilFunc: THREE.NotEqualStencilFunc,
      stencilFail: THREE.ReplaceStencilOp, stencilZFail: THREE.ReplaceStencilOp, stencilZPass: THREE.ReplaceStencilOp}));
    bouchon.renderOrder = i + 1.1;
    bouchon.onAfterRender = r => r.clearStencil();
    groupe.add(bouchon); bouchons.push(bouchon);
  });
  const sol = scene.getObjectByName('_sol'); if (sol) visibles.push(sol);      // l'ombre au sol se coupe aussi : sous la moitié retirée, elle ferait une tache noire
  visibles.forEach(m => { m.renderOrder += pieces.length + 2; });
  let actif = false, t = 0.5;
  const regler = () => {                          // la texture fait deux traits : un carreau = 24 px à l'écran
    const r = taille * (pxParUnite() || 1) / 24;
    textures.forEach(x => x.repeat.set(r, r));
  };
  // une face plate exactement dans le plan ne laisse que des miettes (points, bouts de bord) : le plan s'en écarte d'un rien, du côté où il est
  let plats = null; const RIEN = (hautN - bas) * 0.0015;
  const facesPlates = () => {
    const vues = new Set(), v = new THREE.Vector3();
    pieces.forEach(({geo}) => { const q = geo.attributes.position, ix = geo.index, nb = ix ? ix.count : q.count, h = (i) => n.dot(v.fromBufferAttribute(q, ix ? ix.getX(i) : i));
      for (let i = 0; i + 2 < nb; i += 3) { const a = h(i); if (Math.abs(h(i + 1) - a) < RIEN / 20 && Math.abs(h(i + 2) - a) < RIEN / 20) vues.add(Math.round(a / RIEN * 8)); } });
    return [...vues].map(k => k * RIEN / 8).sort((a, b) => a - b);
  };
  const ecarter = (c) => {
    if (!actif) return c;
    if (!plats) plats = facesPlates();
    for (let k = 0; k < 4; k++) { let f = null; for (const x of plats) if (Math.abs(x - c) < RIEN && (f === null || Math.abs(x - c) < Math.abs(f - c))) f = x; if (f === null) break; c = f + (c < f ? -1.02 : 1.02) * RIEN; }
    return c;
  };
  const poser = () => {
    regler();
    plan.constant = ecarter(bas + (hautN - bas) * t);
    const p = plan.projectPoint(milieu, new THREE.Vector3());      // au droit de l'objet, pas de l'origine : le bouchon le couvre en entier
    bouchons.forEach(b => { b.position.copy(p); b.lookAt(p.clone().sub(plan.normal)); });   // face au côté retiré, donc à la caméra
  };
  const activer = (oui) => {
    actif = !!oui; groupe.visible = actif;
    visibles.forEach(m => [].concat(m.material).forEach(q => { q.clippingPlanes = actif ? [plan] : []; q.clipShadows = true; q.needsUpdate = true; }));
    poser();
  };
  // une pastille dont le repère est parti avec la moitié retirée ne désigne plus rien : on la retire aussi
  const retiree = (point) => actif && n.dot(point) > plan.constant + 1e-6;
  poser();
  return {activer, placer: (v) => { t = Math.min(1, Math.max(0, v)); poser(); }, retiree, actif: () => actif, regler};
}

// boite : l'élément qui reçoit la vue ; options : {modele (base64 d'un .glb), etiquettes [{piece, numero}] (la
// pastille se pose sur l'objet vide « repere_<piece> » s'il existe),
// direction [x, y, z] : d'où l'on regarde au départ (le cadrage et la distance se calculent),
// coupe {normale, hachures} : un plan que l'élève active et déplace (voir preparerCoupe),
// rendu « realiste » : vraies matières, studio, ombres (realiste.src.js ; le modèle vient de _outils/objet3d/realiste/)}.
// Rend une promesse ; rejetée si WebGL manque (la page garde son image fixe).
function monter(boite, options) {
  if (!webglDispo()) return Promise.reject(new Error('WebGL indisponible'));
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(options.rendu === 'realiste' ? 24 : 35, 1, 0.01, 200);      // réaliste : de plus loin, comme un objet photographié
  const reel = options.rendu === 'realiste' ? creerRealiste(boite, scene, camera, options) : null;
  const rendu = reel ? reel.rendu : new THREE.WebGLRenderer({antialias: true, alpha: true, stencil: !!options.coupe});
  if (options.coupe) rendu.localClippingEnabled = true;
  if (!reel) rendu.setPixelRatio(Math.min(devicePixelRatio || 1, 2));        // au-delà de 2, un téléphone chauffe pour rien
  rendu.outputColorSpace = THREE.SRGBColorSpace;
  boite.appendChild(rendu.domElement);
  const etiq = new CSS2DRenderer();
  etiq.domElement.className = 'o3d-etiquettes';
  boite.appendChild(etiq.domElement);
  if (!reel) {
    scene.add(new THREE.HemisphereLight(0xffffff, 0x223355, 2.2));
    const soleil = new THREE.DirectionalLight(0xffffff, 1.6); soleil.position.set(4, 8, 5); scene.add(soleil);
  }
  const controles = new OrbitControls(camera, rendu.domElement);
  // cadrage : la vue tourne autour du CENTRE de l'objet ; la distance de départ fait tenir TOUS ses points dans l'image,
  // vus depuis options.direction, avec 12 % de marge pour les pastilles (la sphère englobante, puis les coins de la
  // boîte, laissaient un vélo long au milieu d'un grand vide : la moitié de la largeur). Posé après le chargement.
  const cadrer = (objet) => {
    const boite3d = new THREE.Box3().setFromObject(objet);
    const centre = boite3d.getCenter(new THREE.Vector3());
    const dir = new THREE.Vector3(...(options.direction || [1, 0.45, 1.1])).normalize();
    const aspect = (boite.clientWidth || 4) / (boite.clientHeight || 3);
    const tanV = Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2) * 0.88, tanH = tanV * aspect;
    // repère de la caméra : avant = -dir, haut = Y du monde redressé, droite = avant × haut
    const avant = dir.clone().negate();
    const droite = new THREE.Vector3().crossVectors(avant, new THREE.Vector3(0, 1, 0)).normalize();
    const haut = new THREE.Vector3().crossVectors(droite, avant);
    let distance = 0; const c = new THREE.Vector3();
    objet.traverse(o => {
      if (!o.isMesh) return;
      const pos = o.geometry.attributes.position;
      for (let i = 0; i < pos.count; i++) {
        c.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld).sub(centre);
        const prof = c.dot(dir);                     // > 0 : le point est du côté de la caméra
        distance = Math.max(distance, prof + Math.abs(c.dot(droite)) / tanH, prof + Math.abs(c.dot(haut)) / tanV);
      }
    });
    if (reel) { const c = reel.cadrer(objet, dir, aspect); centre.copy(c.centre); distance = c.distance; }
    camera.position.copy(centre).addScaledVector(dir, distance);
    controles.target.copy(centre);
    controles.minDistance = distance * (reel ? 0.28 : 0.4); controles.maxDistance = distance * 2;      // un objet réaliste mérite qu'on s'approche
    controles.update();
    controles.saveState();                     // « 0 » ou Origine y ramène
  };
  controles.enableDamping = !calme;                                 // moins de mouvement : pas d'inertie
  controles.enablePan = false;                                      // l'élève tourne et zoome, il ne perd pas l'objet
  // une pastille dont la pièce est cachée par une autre (le bac, vu de face) s'estompe : elle ne désigne plus la
  // mauvaise pièce ; quatre rayons par image, seulement quand l'élève bouge la vue
  const etiquettes = [], rayon = new THREE.Raycaster(); let modele = null, coupe = null, gestes = null;      // gestes : s'approcher, se faire interroger, zoomer tout près (réaliste ; gestes.src.js)
  const appartient = (o, piece) => { for (; o; o = o.parent) if (o === piece) return true; return false; };
  const dessiner = () => {
    if (gestes) gestes.recentrer();
    for (const {objet, piece, cache} of etiquettes) {
      const vers = objet.position.clone().sub(camera.position), dist = vers.length();
      if (cache && !(coupe && coupe.actif())) { objet.element.classList.toggle('o3d-cachee', cache(vers.negate())); objet.element.classList.remove('o3d-coupee'); continue; }
      rayon.set(camera.position, vers.normalize()); rayon.far = dist;
      // ce que la coupe a retiré ne cache plus rien, une vitre non plus
      const t = modele ? rayon.intersectObject(modele, true).find(h => !(coupe && coupe.retiree(h.point)) && !(reel && [].concat(h.object.material)[0].transparent)) : null;
      objet.element.classList.toggle('o3d-cachee', !!t && t.distance < dist - 0.03 && !appartient(t.object, piece));
      objet.element.classList.toggle('o3d-coupee', !!coupe && coupe.retiree(objet.position));
    }
    if (coupe && coupe.actif()) coupe.regler();       // le zoom change l'échelle : les hachures gardent leur écart
    if (reel) reel.dessiner(); else rendu.render(scene, camera);
    etiq.render(scene, camera);
    if (gestes) gestes.suivre();
  };
  const taille = () => {
    const l = boite.clientWidth, h = boite.clientHeight;
    camera.aspect = l / h; camera.updateProjectionMatrix();
    if (reel) { reel.taille(l, h); boite.classList.toggle('o3d-petite', l < 330); } else rendu.setSize(l, h);      // sur un petit écran, des numéros plus petits (ils se touchent aussi large)
    etiq.setSize(l, h); dessiner();
  };
  new ResizeObserver(taille).observe(boite);
  // revenir à la vue de départ : l'inertie d'un glisser récent (damping) continuait de tourner après reset() ; sans
  // inertie, update() applique d'un coup ce qui restait et le remet à zéro, puis reset() pose la vue de départ
  const revenir = () => {
    const inertie = controles.enableDamping;
    controles.enableDamping = false; controles.update(); controles.reset(); controles.enableDamping = inertie;
  };
  const retour = () => (gestes ? gestes.revenir() : revenir()), approche = k => { if (gestes) gestes.auClavier(k > 1); if (k > 1) controles.dollyOut(k); else controles.dollyIn(1 / k); };
  // au clavier (la vue reçoit le focus quand elle s'ouvre) : flèches pour tourner, + et − pour zoomer, 0 pour revenir
  boite.addEventListener('keydown', e => {
    const pas = Math.PI / 12;
    const gestes = {ArrowLeft: () => controles.rotateLeft(pas), ArrowRight: () => controles.rotateLeft(-pas),
      ArrowUp: () => controles.rotateUp(pas), ArrowDown: () => controles.rotateUp(-pas),
      '+': () => approche(1.15), '=': () => approche(1.15), '-': () => approche(1 / 1.15), '0': retour, Home: retour};
    if (!gestes[e.key] || e.altKey || e.ctrlKey || e.metaKey) return;
    e.preventDefault(); gestes[e.key](); dessiner();
  });
  // rendu à la demande : rien ne tourne quand l'élève ne touche à rien (batterie, n°175)
  let enCours = false;
  controles.addEventListener('change', () => {
    if (enCours) return; enCours = true;
    requestAnimationFrame(() => { enCours = false; controles.update(); dessiner(); });
  });
  return new Promise((ok, ko) => {
    const chargeur = new GLTFLoader(); if (reel) reel.chargeur(chargeur);
    const placer = gltf => {
      // garde : une matière métallique sans carte d'environnement sort noire ; l'exporter non métallique (Blender :
      // Metallic = 0), et ramener ici ce qui aurait échappé
      if (!reel) gltf.scene.traverse(o => { if (o.isMesh && o.material && o.material.metalness > 0.5 && !o.material.metalnessMap) {
        console.warn('matière métallique ramenée à 0 :', o.name); o.material.metalness = 0; } });
      scene.add(gltf.scene); modele = gltf.scene;
      gltf.scene.updateMatrixWorld(true);
      for (const e of options.etiquettes || []) {
        const piece = gltf.scene.getObjectByName(e.piece);
        if (!piece) { console.warn('pièce absente du modèle :', e.piece); continue; }
        // l'ancre : un repère posé dans le modèle (objet vide « repere_<pièce> », choisi dans Blender sur une face que la
        // vue de départ montre) ; à défaut, le point de la pièce le plus proche du centre de sa boîte (le centre d'un
        // cadre tombe dans le vide, et son point le plus proche peut tomber sous le bac : d'où le repère)
        const ancre = new THREE.Vector3();
        const repere = gltf.scene.getObjectByName('repere_' + e.piece);
        if (repere) repere.getWorldPosition(ancre);
        else {
          const centre = new THREE.Box3().setFromObject(piece).getCenter(new THREE.Vector3());
          let mieux = Infinity; const v = new THREE.Vector3();
          piece.traverse(o => {
            if (!o.isMesh) return;
            const pos = o.geometry.attributes.position;
            for (let i = 0; i < pos.count; i += 3) {
              v.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld);
              const d = v.distanceToSquared(centre); if (d < mieux) { mieux = d; ancre.copy(v); }
            }
          });
        }
        // la pastille se pose À CÔTÉ de la pièce (décalée en haut à droite), pas dessus : la pièce reste visible
        const porteur = document.createElement('div'); porteur.className = 'o3d-ancre';
        const pastille = document.createElement('span');
        pastille.className = 'o3d-pastille'; pastille.textContent = e.numero;
        pastille.setAttribute('aria-hidden', 'true');                // la légende est écrite dans la page
        porteur.appendChild(pastille);
        const o = new CSS2DObject(porteur); o.position.copy(ancre); scene.add(o);
        etiquettes.push({objet: o, piece, numero: e.numero, pastille, vue: repere && repere.userData.vue, cache: reel && repere && repere.userData.cache ? lireCache(repere.userData.cache) : null});
      }
      if (reel && gltf.scene.userData.dessous === 0) controles.maxPolarAngle = THREE.MathUtils.degToRad(87);      // posé au sol, sans rien à voir dessous
      cadrer(gltf.scene);
      if (options.coupe) coupe = preparerCoupe(scene, gltf.scene, options.coupe, () =>
        boite.clientHeight / (2 * camera.position.distanceTo(controles.target) * Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2)), reel && reel.solides);
      if (!reel) taille(); else if (reel.jauger(taille)) controles.enableDamping = false;      // poste lent : l'inertie coûterait des dizaines d'images
      if (reel) gestes = brancherGestes({boite, camera, controles, scene, modele, etiquettes, dessiner, remettre: revenir, calme, lent: () => reel.etat().simple, depart: controles.getDistance()});
      const ombre = () => { if (reel) { reel.refaireOmbre(); reel.ouvrir(coupe.actif()); } };      // la moitié retirée ne fait plus d'ombre, la lumière entre
      ok(boite.objet3d = {dessiner, controles, revenir: () => { retour(); if (!gestes) dessiner(); }, gestes, etat: reel ? reel.etat : null,
        coupe: coupe ? {activer: (oui) => { coupe.activer(oui); ombre(); dessiner(); }, placer: (v) => { coupe.placer(v); ombre(); dessiner(); },
          actif: coupe.actif} : null});
    };
    chargeur.parse(versOctets(options.modele), '', reel ? gltf => reel.preparer(gltf).then(() => placer(gltf)).catch(ko) : placer, ko);
  });
}

window.Objet3D = {monter, webglDispo};
