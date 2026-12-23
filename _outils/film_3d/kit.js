/* kit.js — l'atelier commun des films « comment ça marche » (three.js, rendu image par image, sans carte graphique).
   Un film = un dossier avec `film.json` (les phrases, les pièces) et `film.js` (`export function construire(K)`).
   Le temps du film vient de la voix : K.T[i] = { a, b } = début et fin de la phrase i, en secondes.
   Rendu : chaque image est la moyenne de N passes ; d'une passe à l'autre, la lumière, le point de vue et l'instant bougent un peu
   → ombres douces, bords nets, flou de mouvement (comme une vraie caméra) et, si `S.ouverture` > 0, arrière-plan flou (très gros plan).
   Donc `film.maj(t)` doit ne dépendre que de t : on l'appelle dans le désordre.
   Unités : 1 = 10 cm environ ; y vers le haut. Couleurs du site (n°381) : information cyan, énergie orange, eau bleue. */
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { THREE };

export const C = { fond0: '#2b5796', fond1: '#0b2350', info: '#61dafb', energie: '#ffb454', eau: '#4aa3ff', ok: '#81fba1', alerte: '#ff7b82',
  texte: '#e4eaf5', panneau: '#0d2347', bord: '#274a8a', titre: '#81aaff', metal: '#c9d3e3', sombre: '#2a3448', bois: '#b9793f', terre: '#7a5233' };

/* ── le temps ── */
export const borne = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lisse = (x) => { x = borne(x); return x * x * x * (x * (6 * x - 15) + 10); };
/** 0 avant a, 1 après b, en douceur */
export const va = (t, a, b) => lisse((t - a) / Math.max(1e-6, b - a));
/** monte de a à a+d, redescend de b-d à b */
export const pendant = (t, a, b, d = 0.4) => va(t, a, a + d) * (1 - va(t, b - d, b));
export const mix = (a, b, k) => a + (b - a) * k;
export const rebond = (x) => { x = borne(x); const c = 1.4; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };

/* ── hasard reproductible (deux rendus identiques) ── */
export function hasard(g = 7) { return () => { g |= 0; g = g + 0x6D2B79F5 | 0; let t = Math.imul(g ^ g >>> 15, 1 | g); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

/* ── matières ── */
const bruit = (() => { const m = {}; return (nom, W, dessiner) => { if (m[nom]) return m[nom]; const c = document.createElement('canvas'); c.width = c.height = W; dessiner(c.getContext('2d'), W, hasard(nom.length * 13 + 5)); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return m[nom] = t; }; })();
export const grain = (n = 1) => { const t = bruit('grain', 256, (g, W, r) => { const d = g.createImageData(W, W); for (let i = 0; i < d.data.length; i += 4) { const v = 110 + r() * 90; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); }).clone(); t.repeat.set(n, n); t.needsUpdate = true; return t; };
/* `genre` dit de quoi la pièce est faite : realiste.py en tire une vraie matière (grain, usure, reflets) */
const M = (o, genre) => { const m = new THREE.MeshPhysicalMaterial(o); if (genre) m.userData.genre = genre; return m; };
export const genre = (m, g, reglage) => { m.userData.genre = g; if (reglage) m.userData.reglage = reglage; return m; };
export const mat = {
  plastique: (c, r = 0.42) => M({ color: c, roughness: r, clearcoat: 0.35, clearcoatRoughness: 0.35 }, 'plastique'),
  mat: (c, r = 0.85) => M({ color: c, roughness: r }, 'mat'),
  metal: (c = C.metal, r = 0.28) => M({ color: c, roughness: r, metalness: 0.92 }, 'metal'),
  peint: (c, r = 0.35) => M({ color: c, roughness: r, metalness: 0.15, clearcoat: 0.6, clearcoatRoughness: 0.25 }, 'peint'),
  caoutchouc: (c = '#1b2130') => M({ color: c, roughness: 0.92 }, 'caoutchouc'),
  verre: (c = '#cfe6ff', o = 0.18) => M({ color: c, roughness: 0.06, transparent: true, opacity: o, depthWrite: false, side: THREE.DoubleSide, clearcoat: 1 }, 'verre'),
  bois: (c = C.bois) => { const t = bruit('bois', 512, (g, W, r) => { g.fillStyle = '#d8d8d8'; g.fillRect(0, 0, W, W); for (let i = 0; i < 120; i++) { g.strokeStyle = `rgba(60,40,20,${0.05 + r() * 0.16})`; g.lineWidth = 1 + r() * 3; const y = r() * W; g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= W; x += 32) g.lineTo(x, y + Math.sin(x / 70 + i) * 5 + r() * 3); g.stroke(); } }).clone(); t.needsUpdate = true; return M({ color: c, roughness: 0.72, map: t, bumpMap: t, bumpScale: 0.6 }, 'bois'); },
  terre: (c = C.terre) => { const t = bruit('terre', 512, (g, W, r) => { g.fillStyle = '#9a9a9a'; g.fillRect(0, 0, W, W); for (let i = 0; i < 5200; i++) { const v = 70 + r() * 170; g.fillStyle = `rgba(${v},${v},${v},.65)`; const s = 1 + r() * 7; g.beginPath(); g.arc(r() * W, r() * W, s, 0, 7); g.fill(); } }).clone(); t.repeat.set(2, 2); t.needsUpdate = true; return M({ color: c, roughness: 0.98, map: t, bumpMap: t, bumpScale: 5 }, 'terre'); },
  eau: (o = 0.62) => M({ color: C.eau, roughness: 0.08, transparent: true, opacity: o, clearcoat: 1, depthWrite: false }, 'eau'),
  lueur: (c, i = 2.2) => M({ color: '#000', emissive: c, emissiveIntensity: i, roughness: 0.6 }, 'lueur'),
  anodise: (c, r = 0.36) => M({ color: c, roughness: r, metalness: 0.9 }, 'anodise'),                         // aluminium coloré, sablé
  coque: (c = '#9aa3ad', o = 0.3, r = 0.05) => M({ color: c, roughness: r, transparent: true, opacity: o, depthWrite: false, clearcoat: 1, side: THREE.DoubleSide }, 'coque'),      // paroi mince transparente
  carton: (c = '#b98a5a') => M({ color: c, roughness: 0.9 }, 'carton'),
  pcb: (c = '#1f7a4a') => M({ color: c, roughness: 0.5, clearcoat: 0.5 }, 'pcb'),
};

/* ── formes : chaque fonction rend un Mesh prêt (ombres portées et reçues) ── */
export function pose(m, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) { m.position.set(x, y, z); m.rotation.set(rx, ry, rz); return m; }
const maille = (g, m) => { const o = new THREE.Mesh(g, m); o.castShadow = !m.transparent; o.receiveShadow = true; return o; };
export const boite = (w, h, d, m, r = 0.04) => { const q = Math.min(r, w / 2.01, h / 2.01, d / 2.01); return maille(new RoundedBoxGeometry(w, h, d, q < 0.012 ? 1 : q < 0.05 ? 2 : 4, q), m); };
export const cyl = (r, h, m, r2 = r, n = 48, ouvert = false) => maille(new THREE.CylinderGeometry(r2, r, h, n, 1, ouvert), m);
export const sphere = (r, m, n = 32) => maille(new THREE.SphereGeometry(r, n, n / 2), m);
export const tore = (R, r, m, arc = Math.PI * 2) => maille(new THREE.TorusGeometry(R, r, 20, 72, arc), m);
export const disque = (r, m) => maille(new THREE.CircleGeometry(r, 64), m);
export const tour = (pts, m, n = 72) => maille(new THREE.LatheGeometry(pts.map((p) => new THREE.Vector2(p[0], p[1])), n), m);
export const courbe = (pts, tension = 0.4) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), false, 'catmullrom', tension);
export const tube = (pts, r, m, tension = 0.4) => maille(new THREE.TubeGeometry(Array.isArray(pts) ? courbe(pts, tension) : pts, 90, r, 14), m);
export const extrude = (contour, ep, m, biseau = 0.02, trous = []) => { const f = (l) => { const s = new THREE.Shape(); l.forEach((p, i) => i ? s.lineTo(...p) : s.moveTo(...p)); return s; }; const s = f(contour); trous.forEach((h) => s.holes.push(new THREE.Path(h.map((p) => new THREE.Vector2(...p))))); return maille(new THREE.ExtrudeGeometry(s, { depth: ep, bevelEnabled: biseau > 0, bevelSize: biseau, bevelThickness: biseau, bevelSegments: 3, curveSegments: 24 }), m); };
/** contours de trous pour extrude() : un rond, une fente arrondie */
export const rond = (x, y, r, n = 22) => Array.from({ length: n }, (_, i) => [x + Math.cos(i / n * Math.PI * 2) * r, y + Math.sin(i / n * Math.PI * 2) * r]);
export const fente = (x, y, w, h, n = 9) => { const r = Math.min(w, h) / 2, l = []; const c = w > h ? [[x + w / 2 - r, y, -Math.PI / 2], [x - w / 2 + r, y, Math.PI / 2]] : [[x, y + h / 2 - r, 0], [x, y - h / 2 + r, Math.PI]]; for (const [a, b, d] of c) for (let i = 0; i <= n; i++) l.push([a + Math.cos(d + i / n * Math.PI) * r, b + Math.sin(d + i / n * Math.PI) * r]); return l; };
/** un rectangle aux coins arrondis (contour) ; r : un rayon, ou un par coin [bas gauche, bas droite, haut droite, haut gauche] */
export const cadre = (x0, y0, x1, y1, r, n = 8) => { const R = Array.isArray(r) ? r : [r, r, r, r], l = []; [[x0 + R[0], y0 + R[0], Math.PI, R[0]], [x1 - R[1], y0 + R[1], 1.5 * Math.PI, R[1]], [x1 - R[2], y1 - R[2], 0, R[2]], [x0 + R[3], y1 - R[3], 0.5 * Math.PI, R[3]]].forEach(([a, b, d, q]) => { for (let i = 0; i <= n; i++) l.push([a + Math.cos(d + i / n * Math.PI / 2) * q, b + Math.sin(d + i / n * Math.PI / 2) * q]); }); return l; };
/** la même petite pièce, beaucoup de fois : places = [[x, y, z, ry, sx, sy, sz], …] */
export function semis(g, m, places) { const o = new THREE.InstancedMesh(g, m, places.length), d = new THREE.Object3D(); places.forEach(([x, y, z, ry = 0, sx = 1, sy = 1, sz = 1], i) => { d.position.set(x, y, z); d.rotation.set(0, ry, 0); d.scale.set(sx, sy, sz); d.updateMatrix(); o.setMatrixAt(i, d.matrix); }); o.castShadow = o.receiveShadow = true; o.frustumCulled = false; return o; }
export const groupe = (...e) => { const g = new THREE.Group(); e.flat().forEach((x) => g.add(x)); return g; };
export const vis = (r = 0.05) => groupe(pose(cyl(r, r * 0.7, mat.metal('#aab4c5', 0.35)), 0, 0, 0), pose(boite(r * 1.5, r * 0.2, r * 0.3, mat.mat('#39435a'), 0.002), 0, r * 0.32, 0));
/** une carte électronique : vernis, pistes, pastilles, puces à pattes, petits composants, condensateurs, connecteurs ; à plat dans le plan xz */
export function carte(w = 1, d = 0.7, c = '#1f7a4a', g = 3, { prises = 2, puce = 0.26, condos = 2, texte = '' } = {}) { const r = hasard(g * 7 + 1), o = new THREE.Group(), px = 1024, W = Math.round(px * Math.min(1, w / d)), H = Math.round(W * d / w), cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d'), k = W / w, X = (a) => (a + w / 2) * k, Y = (b) => (b + d / 2) * k, co = new THREE.Color(c), clair = '#' + co.clone().lerp(new THREE.Color('#ffffff'), 0.16).getHexString();
  x.fillStyle = c; x.fillRect(0, 0, W, H); const pris = [[-w * puce / 2 - 0.02, -w * puce / 2 - 0.02, w * puce / 2 + 0.02, w * puce / 2 + 0.02]], libre = (a, b, l, h) => a - l / 2 > -w / 2 + 0.03 && a + l / 2 < w / 2 - 0.03 && b - h / 2 > -d / 2 + 0.03 && b + h / 2 < d / 2 - 0.03 && !pris.some((q) => a + l / 2 > q[0] && a - l / 2 < q[2] && b + h / 2 > q[1] && b - h / 2 < q[3]), prend = (a, b, l, h) => { pris.push([a - l / 2 - 0.012, b - h / 2 - 0.012, a + l / 2 + 0.012, b + h / 2 + 0.012]); };
  x.strokeStyle = clair; x.lineCap = 'round'; x.lineJoin = 'round'; for (let i = 0; i < 70; i++) { x.lineWidth = (0.006 + r() * 0.012) * k * 0.6; let a = (r() - 0.5) * w, b = (r() - 0.5) * d; x.beginPath(); x.moveTo(X(a), Y(b)); for (let j = 0; j < 4; j++) { const q = Math.floor(r() * 8) * Math.PI / 4, l = 0.04 + r() * 0.22; a += Math.cos(q) * l; b += Math.sin(q) * l; x.lineTo(X(a), Y(b)); } x.stroke(); x.fillStyle = '#d9b562'; x.beginPath(); x.arc(X(a), Y(b), 0.011 * k, 0, 7); x.fill(); x.fillStyle = '#1a1a1a'; x.beginPath(); x.arc(X(a), Y(b), 0.005 * k, 0, 7); x.fill(); }
  const cx = w * puce, noirs = mat.plastique('#15181d', 0.42), etain = mat.metal('#cfd4da', 0.32), corps = [], bouts = [], bruns = []; o.add(pose(boite(cx, 0.05, cx, noirs, 0.012), 0, 0.062, 0)); { const n = 14, l = []; for (let i = 0; i < n; i++) for (const s of [-1, 1]) { const q = (i - (n - 1) / 2) * cx * 0.86 / n; l.push([q, 0.042, s * (cx / 2 + 0.014), 0, cx * 0.028, 0.02, 0.034], [s * (cx / 2 + 0.014), 0.042, q, 0, 0.034, 0.02, cx * 0.028]); } o.add(semis(new THREE.BoxGeometry(1, 1, 1), etain, l)); x.fillStyle = '#c9ccd0'; }
  for (let i = 0; i < condos; i++) { for (let e = 0; e < 40; e++) { const a = (r() - 0.5) * w * 0.86, b = (r() - 0.5) * d * 0.8, q = 0.05 + r() * 0.025; if (!libre(a, b, q * 2.2, q * 2.2)) continue; prend(a, b, q * 2.2, q * 2.2); o.add(pose(boite(q * 2.1, 0.03, q * 2.1, noirs, 0.008), a, 0.045, b), pose(cyl(q, 0.12, mat.metal('#c4c9d1', 0.3)), a, 0.115, b), pose(cyl(q * 0.98, 0.004, mat.mat('#1b1e24', 0.5), q * 0.98, 32), a, 0.176, b)); break; } }
  for (let i = 0; i < prises; i++) { const l = 0.2, h = 0.11, a = -w / 2 + 0.16 + i * (w - 0.32) / Math.max(1, prises - 1), b = -d / 2 + 0.08; prend(a, b, l, h); o.add(pose(boite(l, 0.1, h, mat.plastique('#eceae2', 0.45), 0.01), a, 0.08, b), pose(boite(l * 0.8, 0.07, 0.02, mat.mat('#2a2a28'), 0.003), a, 0.085, b - h / 2)); }
  for (let i = 0; i < 260 && corps.length + bruns.length < 64; i++) { const a = (r() - 0.5) * w * 0.94, b = (r() - 0.5) * d * 0.92, q = r() > 0.5 ? Math.PI / 2 : 0, t = 0.7 + r() * 0.8, L = 0.034 * t, h = 0.017 * t; if (!libre(a, b, q ? h * 1.6 : L * 1.4, q ? L * 1.4 : h * 1.6)) continue; prend(a, b, q ? h * 1.6 : L * 1.4, q ? L * 1.4 : h * 1.6); (r() > 0.45 ? corps : bruns).push([a, 0.042, b, q, L * 0.72, 0.016 * t, h]); for (const s of [-1, 1]) bouts.push([a + (q ? 0 : s * L * 0.42), 0.0415, b + (q ? s * L * 0.42 : 0), q, L * 0.24, 0.0165 * t, h * 1.03]); x.fillStyle = '#d5d8dc'; x.fillRect(X(a) - (q ? h : L) * 0.8 * k, Y(b) - (q ? L : h) * 0.8 * k, (q ? h : L) * 1.6 * k, (q ? L : h) * 1.6 * k); x.fillStyle = c; x.fillRect(X(a) - (q ? h : L) * 0.7 * k, Y(b) - (q ? L : h) * 0.7 * k, (q ? h : L) * 1.4 * k, (q ? L : h) * 1.4 * k); }
  const cube = new THREE.BoxGeometry(1, 1, 1); if (corps.length) o.add(semis(cube, noirs, corps)); if (bruns.length) o.add(semis(cube, mat.plastique('#a8855c', 0.5), bruns)); o.add(semis(cube, etain, bouts));
  x.fillStyle = '#dfe3e6'; x.font = `600 ${0.036 * k}px "DejaVu Sans Mono",monospace`; ['C1', 'R4', 'U2', 'R7', 'C5', 'D3', 'J1', 'L2', 'C8', 'Q1'].forEach((t) => { const a = (r() - 0.5) * w * 0.8, b = (r() - 0.5) * d * 0.8; if (libre(a, b, 0.07, 0.04)) x.fillText(t, X(a), Y(b)); }); if (texte) { x.font = `700 ${0.06 * k}px Inter,sans-serif`; x.fillText(texte, X(-w * 0.44), Y(d * 0.42)); }
  for (const s of [-1, 1]) for (const q of [-1, 1]) { x.fillStyle = '#d9b562'; x.beginPath(); x.arc(X(s * (w / 2 - 0.06)), Y(q * (d / 2 - 0.06)), 0.036 * k, 0, 7); x.fill(); x.fillStyle = '#0a0a0a'; x.beginPath(); x.arc(X(s * (w / 2 - 0.06)), Y(q * (d / 2 - 0.06)), 0.022 * k, 0, 7); x.fill(); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const m = mat.pcb('#ffffff'); m.map = t; const dessus = pose(new THREE.Mesh(new THREE.PlaneGeometry(w, d), m), 0, 0.0305, 0, -Math.PI / 2); dessus.receiveShadow = true; o.add(boite(w, 0.06, d, mat.pcb(c), 0.008), dessus); return o; }
/** une personne réaliste (MakeHuman, CC0 ; marche captée, base CMU), fabriquée par personnes.mjs ; elle regarde vers +z. `hauteur` : en unités du film.
    os : ses os par nom ; jouer(nom, u) : pose le geste `nom` à la part u (0 à 1) de son cycle ; duree(nom) en secondes */
export async function personne(nom, hauteur) { const { GLTFLoader } = await import('three/addons/loaders/GLTFLoader.js'), g = await new GLTFLoader().loadAsync(`/actifs/glb/personnes/${nom}.glb`), o = g.scene, os = {}, b = new THREE.Box3(); o.updateMatrixWorld(true);
  o.traverse((x) => { if (x.isBone) os[x.name] = x; if (x.isMesh) { x.castShadow = x.receiveShadow = true; x.frustumCulled = false; if (x.isSkinnedMesh) { x.computeBoundingBox(); b.union(x.boundingBox); } } }); const ech = hauteur / (b.max.y - Math.min(0, b.min.y)); o.scale.setScalar(ech);
  const mx = new THREE.AnimationMixer(o), act = {}; g.animations.forEach((c) => { c.tracks = c.tracks.filter((t) => !t.name.includes('morph')); act[c.name] = { a: mx.clipAction(c), d: c.duration }; }); let en = null;
  /** le chemin parcouru en un cycle de marche : la vitesse du pied posé, pour qu'il ne glisse pas sur le sol */
  const foulee = (n, os_ = 'LeftFoot') => { const l = [], v = new THREE.Vector3(), N = 80; for (let i = 0; i <= N; i++) { moi.jouer(n, i / N * 0.9999); o.updateMatrixWorld(true); os[os_].getWorldPosition(v); o.worldToLocal(v); l.push([v.y * ech, v.z * ech]); } const bas = Math.min(...l.map((q) => q[0])), w = []; for (let i = 1; i < N; i++) { const d = (l[i - 1][1] - l[i + 1][1]) * N / 2; if (d > 0 && l[i][0] < bas + 0.03 * hauteur) w.push(d); } w.sort((a, c) => a - c); return w[w.length >> 1]; };
  const moi = { scene: o, os, ech, foulee, duree: (n) => act[n].d, jouer(n, u) { if (en !== n) { mx.stopAllAction(); act[n].a.play(); en = n; } mx.setTime(((u % 1) + 1) % 1 * act[n].d * 0.99999); } }; return moi; }
/** tourne un os pour que son enfant pointe vers `cible` (coordonnées du monde), puis met à jour la suite du corps */
export function viser(os, enfant, cible) { const a = os.getWorldPosition(new THREE.Vector3()), u = enfant.getWorldPosition(new THREE.Vector3()).sub(a).normalize(), v = cible.clone().sub(a).normalize(), q = new THREE.Quaternion().setFromUnitVectors(u, v).multiply(os.getWorldQuaternion(new THREE.Quaternion())); os.quaternion.copy(os.parent.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(q)); os.updateMatrixWorld(true); }
/** donne à un os une orientation du monde */
export function orienter(os, q) { os.quaternion.copy(os.parent.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(q)); os.updateMatrixWorld(true); }
/** le coude ou le genou : le point à l1 de A et l2 de B, du côté de `sens` */
export function plier(A, B, l1, l2, sens) { const u = B.clone().sub(A), d = Math.min(u.length(), l1 + l2 - 0.002); u.normalize(); const a = (l1 * l1 - l2 * l2 + d * d) / (2 * d), w = sens.clone().addScaledVector(u, -sens.dot(u)).normalize(); return A.clone().addScaledVector(u, a).addScaledVector(w, Math.sqrt(Math.max(0, l1 * l1 - a * a))); }
/** un meuble ou un objet photographié (Poly Haven, CC0), pour habiller l'arrière-plan : 1 m = `echelle` unités */
export async function meuble(nom, echelle = 20) { const [{ GLTFLoader }, { MeshoptDecoder }] = await Promise.all([import('three/addons/loaders/GLTFLoader.js'), import('three/addons/libs/meshopt_decoder.module.js')]), l = new GLTFLoader(); l.setMeshoptDecoder(MeshoptDecoder); const g = (await l.loadAsync(`/actifs/glb/${nom}.glb`)).scene; g.scale.setScalar(echelle); g.traverse((o) => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); return g; }

/* ── image dessinée (écran, étiquette) : g = contexte 2D ; rendre maj() pour redessiner ── */
export function ecran(w, h, dessiner, px = 512) { const c = document.createElement('canvas'); c.width = px; c.height = Math.round(px * h / w); const g = c.getContext('2d'), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, toneMapped: false })); m.maj = (...a) => { g.save(); g.clearRect(0, 0, c.width, c.height); dessiner(g, c.width, c.height, ...a); g.restore(); t.needsUpdate = true; }; m.maj(); m.userData.nom = 'ecran'; m.material.userData.genre = 'ecran'; return m; }

/* ── lueur : un halo additif, toujours face à la caméra ── */
let _halo; const texHalo = () => { if (_halo) return _halo; const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), d = g.createRadialGradient(64, 64, 0, 64, 64, 64); d.addColorStop(0, 'rgba(255,255,255,.9)'); d.addColorStop(0.18, 'rgba(255,255,255,.42)'); d.addColorStop(0.45, 'rgba(255,255,255,.12)'); d.addColorStop(0.75, 'rgba(255,255,255,.025)'); d.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = d; g.fillRect(0, 0, 128, 128); return _halo = new THREE.CanvasTexture(c); };
export function halo(c, taille = 1, force = 0.8) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texHalo(), color: c, blending: THREE.AdditiveBlending, transparent: true, opacity: force, depthWrite: false })); s.scale.setScalar(taille); s.userData.graphique = true; s.force = (k) => { s.material.opacity = force * k; s.visible = k > 0.002; }; return s; }

/** Un flux le long d'un chemin : des perles qui avancent. maj(t, k) : k = 0 éteint, 1 plein. */
export function flux(pts, c = C.info, { n = 9, r = 0.045, vitesse = 0.9, tension = 0.4, halos = true, travers = false } = {}) { const cu = Array.isArray(pts) ? courbe(pts, tension) : pts, L = cu.getLength(), g = new THREE.Group(), perles = []; g.userData.graphique = true;
  for (let i = 0; i < n; i++) { const p = new THREE.Mesh(new THREE.SphereGeometry(r, 14, 10), new THREE.MeshBasicMaterial({ color: c, transparent: true, toneMapped: false })); const h = halo(c, r * 7, 0.55); p.add(h); if (!halos) h.visible = false; if (travers) { p.material.depthTest = h.material.depthTest = false; p.renderOrder = 30; h.renderOrder = 29; } g.add(p); perles.push(p); }
  g.maj = (t, k = 1) => { g.visible = k > 0.003; perles.forEach((p, i) => { const u = ((t * vitesse / L + i / n) % 1 + 1) % 1; p.position.copy(cu.getPointAt(u)); const bord = Math.min(1, u / 0.06, (1 - u) / 0.06); p.material.opacity = k * bord; p.children[0].material.opacity = 0.55 * k * bord; p.scale.setScalar(0.6 + 0.4 * bord); }); }; g.courbe = cu; return g; }

/** Des ondes (anneaux) qui partent d'un point dans une direction. maj(t, k, sens) : sens -1 = elles reviennent. */
export function ondes(dir, c = C.info, { n = 4, portee = 3, r0 = 0.15, r1 = 0.9, vitesse = 1.4 } = {}) { const g = new THREE.Group(), an = [], q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), new THREE.Vector3(...dir).normalize()); g.quaternion.copy(q); g.userData.graphique = true;
  for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.TorusGeometry(1, 0.022, 10, 64), new THREE.MeshBasicMaterial({ color: c, transparent: true, toneMapped: false, depthWrite: false })); g.add(m); an.push(m); }
  g.maj = (t, k = 1, sens = 1, P = portee) => { g.visible = k > 0.003; an.forEach((m, i) => { let u = ((t * vitesse / portee + i / n) % 1 + 1) % 1; if (sens < 0) u = 1 - u; m.position.z = u * P; const r = mix(r0, r1, u); m.scale.set(r, r, 1); m.material.opacity = k * Math.sin(Math.PI * borne(u * 0.98 + 0.02)) * 0.95; }); }; return g; }

/* ── la scène ── */
export function scene({ canvas, W, H, passes = 6, calque = 0 }) {                                 // calque = 2 : un calque transparent, deux fois plus fin (voir pont.js)
  const rendu = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: calque > 0, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  rendu.setSize(W * (calque || 1), H * (calque || 1), false); rendu.shadowMap.enabled = true; rendu.shadowMap.type = THREE.PCFSoftShadowMap; rendu.toneMapping = THREE.NoToneMapping; rendu.outputColorSpace = THREE.LinearSRGBColorSpace;
  const sc = new THREE.Scene(), pm = new THREE.PMREMGenerator(rendu); sc.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; sc.environmentIntensity = 0.55;
  const cam = new THREE.PerspectiveCamera(30, W / H, 0.1, 200);
  const cle = new THREE.DirectionalLight('#fff3df', 2.6); cle.castShadow = true; cle.shadow.mapSize.set(2048, 2048); cle.shadow.bias = -0.0004; cle.shadow.normalBias = 0.02; cle.shadow.radius = 3; const base = new THREE.Vector3(5, 9, 6); sc.add(cle, cle.target);
  const contre = new THREE.DirectionalLight('#7fb6ff', 1.5); contre.position.set(-6, 5, -7); const doux = new THREE.HemisphereLight('#bcd4ff', '#1a2a4a', 0.75); sc.add(contre, doux);
  /* le sol : un disque qui se fond dans le décor, et qui reçoit l'ombre */
  const cs = document.createElement('canvas'); cs.width = cs.height = 512; const gs = cs.getContext('2d'), ds = gs.createRadialGradient(256, 256, 20, 256, 256, 256); ds.addColorStop(0, 'rgba(66,112,180,.95)'); ds.addColorStop(0.55, 'rgba(34,68,122,.7)'); ds.addColorStop(1, 'rgba(7,22,51,0)'); gs.fillStyle = ds; gs.fillRect(0, 0, 512, 512); const ts = new THREE.CanvasTexture(cs); ts.colorSpace = THREE.SRGBColorSpace;
  const sol = new THREE.Mesh(new THREE.CircleGeometry(1, 96), new THREE.MeshStandardMaterial({ map: ts, transparent: true, roughness: 0.75, metalness: 0 })); sol.rotation.x = -Math.PI / 2; sol.receiveShadow = true; sol.scale.setScalar(11); sc.add(sol);
  /* le décor : dégradé rond, dessiné derrière tout */
  const decor = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { a: { value: new THREE.Color(C.fond0) }, b: { value: new THREE.Color(C.fond1) }, c: { value: new THREE.Vector2(0.5, 0.56) }, r: { value: W / H } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,1.,1.);}', fragmentShader: 'varying vec2 u;uniform vec3 a,b;uniform vec2 c;uniform float r;void main(){float d=length((u-c)*vec2(r,1.))/.85;gl_FragColor=vec4(mix(a,b,smoothstep(0.,1.,d)),1.);}' })); decor.renderOrder = -1000; decor.frustumCulled = false; sc.add(decor);
  /* accumulation */
  const opt = { type: THREE.HalfFloatType, colorSpace: THREE.LinearSRGBColorSpace }, rt = new THREE.WebGLRenderTarget(W, H, { ...opt, samples: 0 }), acc = new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType, colorSpace: THREE.LinearSRGBColorSpace, depthBuffer: false });
  const quad = (fs, u, extra = {}) => { const s = new THREE.Scene(), m = new THREE.ShaderMaterial({ uniforms: u, depthTest: false, depthWrite: false, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: fs, ...extra }); s.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m)); s.m = m; return s; }, oc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  const plus = quad('varying vec2 u;uniform sampler2D t;uniform float k;void main(){gl_FragColor=vec4(min(texture2D(t,u).rgb,vec3(12.))*k,1.);}', { t: { value: rt.texture }, k: { value: 1 / passes } }, { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation, transparent: true });
  const fin = quad(`varying vec2 u;uniform sampler2D t;vec3 f(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);} vec3 s(vec3 c){return mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));}
    void main(){vec3 c=texture2D(t,u).rgb*.82;c=mix(c,f(c*1.05),smoothstep(.55,1.2,max(c.r,max(c.g,c.b)))*.0+1.);vec2 v=u-.5;c*=1.-dot(v,v)*.22;gl_FragColor=vec4(s(c),1.);}`, { t: { value: acc.texture } });
  const suite = [[0, 0], [0.5, -0.33], [-0.5, 0.33], [0.25, 0.44], [-0.25, -0.44], [0.4, 0.1], [-0.4, -0.1], [0.05, -0.5], [-0.1, 0.48], [0.33, -0.05], [-0.33, 0.12], [0.15, 0.3]];
  const S = { rendu, sc, cam, cle, contre, doux, sol, decor, base, vise: new THREE.Vector3(0, 1, 0), oeil: new THREE.Vector3(6, 4, 8), champ: 30, ampleur: 5, lumiere: 1.6,
    ouverture: 0,
    /** place la caméra d'après S.oeil, S.vise, S.champ ; dx, dy : décalage de l'œil sur l'ouverture */
    cadrer(dx = 0, dy = 0) { cam.fov = S.champ; cam.position.copy(S.oeil); cam.lookAt(S.vise); if (dx || dy) { cam.updateMatrixWorld(); const e = cam.matrixWorld.elements; cam.position.x += e[0] * dx + e[4] * dy; cam.position.y += e[1] * dx + e[5] * dy; cam.position.z += e[2] * dx + e[6] * dy; cam.lookAt(S.vise); } cam.updateProjectionMatrix(); cam.updateMatrixWorld(); },
    /** avant(k) : appelé avant chaque passe, k de -0,5 à 0,5 = la place de la passe dans l'image */
    dessiner(avant, n = passes) { plus.m.uniforms.k.value = 1 / n; const o = cle.shadow.camera, a = S.ampleur; o.left = o.bottom = -a; o.right = o.top = a; o.near = 0.5; o.far = 40; o.updateProjectionMatrix();
      rendu.setRenderTarget(acc); rendu.setClearColor(0, 1); rendu.clear();
      for (let i = 0; i < n; i++) { if (avant) avant((i + 0.5) / n - 0.5); const j = suite[i % suite.length], an = i / n * Math.PI * 2, d = S.lumiere * Math.sqrt((i + 0.5) / n), w = i * 2.39996, q = S.ouverture * Math.sqrt((i + 0.5) / n); S.cadrer(Math.cos(w) * q, Math.sin(w) * q); sc.updateMatrixWorld(true); cle.target.position.copy(S.vise); cle.target.updateMatrixWorld(); cle.position.set(S.vise.x + base.x + Math.cos(an * 1.618 * 2) * d, S.vise.y + base.y, S.vise.z + base.z + Math.sin(an * 1.618 * 2) * d);
        cam.setViewOffset(W, H, j[0], j[1], W, H); rendu.setRenderTarget(rt); rendu.autoClear = true; rendu.render(sc, cam); rendu.autoClear = false; rendu.setRenderTarget(acc); rendu.render(plus, oc); cam.clearViewOffset(); }
      rendu.setRenderTarget(null); rendu.autoClear = true; rendu.render(fin, oc); } };
  return S;
}

/** Où tombe un point de la scène sur l'image, en pixels. */
export function vers2D(S, p, W, H) { const v = (p.isVector3 ? p.clone() : p.isObject3D ? p.getWorldPosition(new THREE.Vector3()) : new THREE.Vector3(...p)).project(S.cam); return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, devant: v.z < 1 }; }

/* ── ce qui s'écrit par-dessus : pastille numérotée et nom de la pièce, valeur, titre ── */
export function habillage(g, S, W, H) {
  const F = (t, w = 600) => { g.font = `${w} ${t}px Inter, "DejaVu Sans", sans-serif`; }, rond = (x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r); };
  const E = {
    pastilles: [],                                                    // [numéro, x, y] de l'image en cours : les repères à toucher de l'affiche (n°392)
    /** étiquette(n, 'La batterie', point, dx, dy, k) : la pastille au bout d'un trait qui touche la pièce */
    etiquette(n, texte, p, dx, dy, k = 1, c = C.info) { if (k < 0.01) return; const a = vers2D(S, p, W, H), x = a.x + dx * mix(0.7, 1, k), y = a.y + dy * mix(0.7, 1, k); g.save(); g.globalAlpha = borne(k); F(25, 700); const l = texte ? g.measureText(texte).width : 0, R = 21, h = 46, w = texte ? l + R * 2 + 32 : h, droite = dx >= 0, x0 = borne(droite ? x - R - 4 : x - w + R + 4, 8, W - w - 8), y0 = borne(y - h / 2, 84, H - h - 104), px = x0 + R + 3, py = y0 + h / 2;
      g.strokeStyle = 'rgba(5,15,36,.55)'; g.lineWidth = 7; g.beginPath(); g.moveTo(a.x, a.y); const bx = borne(a.x, x0 + 12, x0 + w - 12), by = a.y > y0 + h ? y0 + h : a.y < y0 ? y0 : py, tx = a.y >= y0 && a.y <= y0 + h ? (a.x < x0 ? x0 : x0 + w) : bx; g.lineTo(tx, by); g.stroke(); g.strokeStyle = '#fff'; g.lineWidth = 3; g.stroke(); g.fillStyle = c; g.beginPath(); g.arc(a.x, a.y, 7, 0, 7); g.fill(); g.lineWidth = 2.5; g.stroke();
      g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 14; g.shadowOffsetY = 4; g.fillStyle = 'rgba(9,24,54,.94)'; rond(x0, y0, w, h, 23); g.fill(); g.shadowColor = 'transparent'; g.lineWidth = 2; g.strokeStyle = c; g.stroke(); g.fillStyle = '#fff'; g.beginPath(); g.arc(px, py, R - 3, 0, 7); g.fill(); { const m = g.getTransform(); if (k > 0.98) E.pastilles.push([n, Math.round(m.a * px + m.c * py + m.e), Math.round(m.b * px + m.d * py + m.f)]); } g.fillStyle = '#050f24'; F(23, 800); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(n), px, py + 1.5); if (texte) { g.textAlign = 'left'; g.fillStyle = C.texte; F(25, 700); g.fillText(texte, px + R + 7, py + 1.5); } g.restore(); },
    /** une valeur qui change (humidité, distance…), posée près d'un point */
    valeur(texte, p, dx, dy, k = 1, c = C.info) { if (k < 0.01) return; const a = vers2D(S, p, W, H); g.save(); g.globalAlpha = borne(k); F(34, 800); const w = g.measureText(texte).width + 40, x = borne(a.x + dx - w / 2, 8, W - w - 8), y = borne(a.y + dy - 29, 84, H - 58 - 104); g.shadowColor = 'rgba(0,0,0,.4)'; g.shadowBlur = 14; g.fillStyle = 'rgba(5,15,36,.92)'; rond(x, y, w, 58, 14); g.fill(); g.shadowColor = 'transparent'; g.lineWidth = 3; g.strokeStyle = c; g.stroke(); g.fillStyle = c; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(texte, x + w / 2, y + 31); g.restore(); },
    titre(texte, k = 1) { if (k < 0.01) return; g.save(); g.globalAlpha = borne(k); F(30, 800); const w = g.measureText(texte).width + 48; g.fillStyle = 'rgba(9,24,54,.9)'; rond(24, 22, w, 54, 27); g.fill(); g.lineWidth = 2; g.strokeStyle = C.titre; g.stroke(); g.fillStyle = C.titre; g.textBaseline = 'middle'; g.fillText(texte, 48, 51); g.restore(); },
    g, F, rond, W, H,
  };
  return E;
}

/** Mouvement de caméra : une liste de vues { t, oeil, vise, champ } ; entre deux vues, un glissement doux. `suivre(t)` ajoute un décalage [x,y,z]. */
export function camera(S, vues, suivre) { return (t) => { let i = 0; while (i < vues.length - 1 && t >= vues[i + 1].t) i++; const a = vues[i], b = vues[Math.min(i + 1, vues.length - 1)], d = b.duree || 1.6, k = b === a ? 0 : lisse((t - (b.t - d)) / d), m = (u, v) => u.map((x, j) => mix(x, v[j], k)), o = suivre ? suivre(t) : [0, 0, 0], O = m(a.oeil, b.oeil), V = m(a.vise, b.vise); S.oeil.set(O[0] + o[0], O[1] + o[1], O[2] + o[2]); S.vise.set(V[0] + o[0], V[1] + o[1], V[2] + o[2]); S.champ = mix(a.champ || 30, b.champ || 30, k); }; }
/** Rend un objet (et ses enfants) plus ou moins transparent : k = 1 plein, 0 invisible. */
export function voile(o, k) { o.traverse((m) => { if (!m.isMesh) return; if (!m.userData.v) { m.material = m.material.clone(); m.userData.v = { t: m.material.transparent, o: m.material.opacity, d: m.material.depthWrite, c: m.castShadow }; } const v = m.userData.v, tr = v.t || k < 0.995; if (m.material.transparent !== tr) { m.material.transparent = tr; m.material.needsUpdate = true; } m.material.opacity = v.o * k; m.material.depthWrite = k > 0.6 ? v.d : false; m.castShadow = v.c && k > 0.5; m.visible = k > 0.004; m.renderOrder = k < 0.995 ? 5 : 0; }); }
/** Fait briller un objet (la pièce dont on parle) : k de 0 à 1. */
export function briller(o, k, c = C.info) { o.traverse((m) => { if (!m.isMesh || !m.material.emissive) return; if (!m.userData.b) { m.material = m.material.clone(); m.userData.b = { e: m.material.emissive.clone(), i: m.material.emissiveIntensity }; } const b = m.userData.b; if (k < 0.003) { m.material.emissive.copy(b.e); m.material.emissiveIntensity = b.i; } else { m.material.emissive.copy(b.e).lerp(new THREE.Color(c), k); m.material.emissiveIntensity = mix(b.i, 0.45, k); } }); }
/** Les instants, entre a et b, où f(t) passe un multiple de `pas` : un tour de roue, un pas du passant… (pour caler un bruit). */
export function passages(f, a, b, pas = 1) { const l = []; let n = Math.floor(f(a) / pas); for (let t = a; t < b; t += 0.01) { const m = Math.floor(f(t) / pas); if (m !== n) { l.push(+t.toFixed(2)); n = m; } } return l; }
