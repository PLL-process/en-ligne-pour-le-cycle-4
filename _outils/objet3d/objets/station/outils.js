/* outils.js — l'établi de deux objets, la station et le lampadaire (le même fichier dans les deux dossiers : un objet se suffit à lui-même).
   Des formes FERMÉES — la vue les bouche et les hachure quand elle coupe —, aux arêtes douces, avec leurs coordonnées d'image ; de vraies
   petites pièces (vis, écrous filetés, cordons de soudure, presse-étoupes, colliers), un acier galvanisé, un béton. 1 unité = 10 cm. */
import * as THREE from 'three';
import { mat, hasard } from '/kit.js';
export { THREE, mat, hasard };
export const PI = Math.PI, TAU = 2 * PI, { cos, sin, hypot, abs, min, max, round, sqrt, atan2 } = Math, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);

/* ───────── les matières : une seule de chaque ───────── */
const garde = (f) => { const m = {}; return (...a) => m[a.join()] || (m[a.join()] = f(...a)); };
export const plast = garde((c, r) => mat.plastique(c, r)), mate = garde((c, r) => mat.mat(c, r)), metal = garde((c, r) => mat.metal(c, r)), gomme = garde((c) => mat.caoutchouc(c)), peint = garde((c, r) => mat.peint(c, r));
/** un aplat : sa couleur telle quelle, dedans comme dehors ; une coupe qui le traverse montre un trait plein, sans hachures */
export const aplat = garde((c, i = 1) => { const m = mat.lueur(c, i); m.side = THREE.DoubleSide; return m; });
/** un plastique clair, une vitre : `centre` et `bord` = ce qu'on en voit de face, et sur la tranche */
export const clair = garde((c, centre, bord, p = 2.4, r = 0.05, double = false) => { const m = mat.coque(c, 0.3, r); m.side = double ? THREE.DoubleSide : THREE.FrontSide; m.userData.reglage = { centre, bord, p }; return m; });

/* ───────── poser, grouper ───────── */
export const maille = (g, m) => { const o = new THREE.Mesh(g, m); o.castShadow = !m.transparent; o.receiveShadow = true; return o; };
export const pose = (o, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => { o.position.set(x, y, z); o.rotation.set(rx, ry, rz); return o; };
export const groupe = (...l) => { const g = new THREE.Group(); l.flat(9).forEach((x) => x && g.add(x)); return g; };
const geo = (P, N, U, I) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I); return g; };
const tourner = (g, axe) => (axe === 'y' ? g.rotateX(-PI / 2) : axe === 'x' ? g.rotateY(PI / 2) : g);
/** tourne un objet pour que son axe z regarde vers `d` */
export const vers = (o, d, haut) => { const z = V(...d).normalize(), h = haut ? V(...haut) : abs(z.y) > 0.95 ? V(0, 0, -1) : V(0, 1, 0), x = h.clone().cross(z).normalize(), y = z.clone().cross(x); o.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); return o; };

/* ───────── les contours : [x, y, nx, ny, r, bx, by, k], dans le sens direct ───────── */
export const rondC = (n = 32, r = 0) => Array.from({ length: n }, (_, i) => { const a = i / n * TAU; return [cos(a) * r, sin(a) * r, cos(a), sin(a)]; });
/** un polygone aux coins arrondis (r : un rayon, ou un par sommet en troisième valeur) */
export function poly(pts, r = 0, n = 4) {
  const o = [], N = pts.length; pts.forEach((p, i) => { const a = pts[(i - 1 + N) % N], b = pts[(i + 1) % N], la = hypot(p[0] - a[0], p[1] - a[1]), lb = hypot(b[0] - p[0], b[1] - p[1]), u = [(p[0] - a[0]) / la, (p[1] - a[1]) / la], v = [(b[0] - p[0]) / lb, (b[1] - p[1]) / lb], an = atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1]), n1 = [u[1], -u[0]], n2 = [v[1], -v[0]], R = p[2] ?? r;
    if (abs(an) < 1e-4) { o.push([p[0], p[1], ...n1]); return; } const l2 = hypot(n1[0] + n2[0], n1[1] + n2[1]) || 1, coin = [(n1[0] + n2[0]) / l2, (n1[1] + n2[1]) / l2, 1 / max(0.05, cos(an / 2))];
    if (!R) { o.push([p[0], p[1], ...n1, 0, ...coin], [p[0], p[1], ...n2, 0, ...coin]); return; }
    const k = Math.tan(abs(an) / 2), l = min(R * k, 0.495 * la, 0.495 * lb), q = l / k * Math.sign(an), c = [p[0] - u[0] * l - n1[0] * q, p[1] - u[1] * l - n1[1] * q], a0 = atan2(n1[1], n1[0]);
    for (let j = 0; j <= n; j++) { const t = a0 + an * j / n; o.push([c[0] + cos(t) * q, c[1] + sin(t) * q, cos(t), sin(t), ...(q > 0 ? [q, ...coin] : [])]); } }); return o;
}
export const rectC = (w, h, r = 0, n = 5) => poly([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], r, n);
/** l'élastique tendu autour de ronds [[x, y, r], …] : un collier autour d'un mât et de ses câbles */
export const elastique = (ronds, n = 40) => Array.from({ length: n }, (_, i) => { const a = i / n * TAU, u = [cos(a), sin(a)]; let m = -1e9, q = null; for (const [x, y, r] of ronds) { const s = x * u[0] + y * u[1] + r; if (s > m) { m = s; q = [x + r * u[0], y + r * u[1], ...u]; } } return q; });
/* un point de contour poussé de `a` ; rentré de plus que son rayon, un coin se referme en pointe au lieu de se croiser */
const pousser = ([x, y, nx, ny, r, bx, by, k], a) => (r !== undefined && r + a < 0 ? [x - nx * r + bx * (r + a) * k, y - ny * r + by * (r + a) * k] : [x + nx * a, y + ny * a]);
const net = (l) => l.filter((p, i) => { const q = l[(i + l.length - 1) % l.length]; return hypot(p[0] - q[0], p[1] - q[1]) > 1e-6; }), v2 = (p) => new THREE.Vector2(p[0], p[1]);

/* ───────── courir : un profil [[écart, z], …] fait le tour d'un contour ─────────
   fond, bout : on ferme le début, la fin (percée des `trous`) · ferme : le profil est une boucle (un tube épais, un cadre) · envers : la matière est de l'autre côté
   tuile : [u, v], la taille d'un carreau d'image · axe : 'z' (l'axe du profil), 'y' ou 'x' · seuil : au-dessus, l'angle s'adoucit */
export function courir(ct, pf, m, { fond = false, bout = false, ferme = false, envers = false, tuile = null, axe = 'z', seuil = 0.8, brut = false, trous = [] } = {}) {
  const P = [], N = [], U = [], I = [], w = ct.length, s = envers ? -1 : 1, W = w + 1; let q = pf.filter((p, i) => !i || hypot(p[0] - pf[i - 1][0], p[1] - pf[i - 1][1]) > 1e-7);
  if (ferme) { if (hypot(q[0][0] - q[q.length - 1][0], q[0][1] - q[q.length - 1][1]) < 1e-7) q.pop(); const d = q.map((p, i) => { const b = q[(i + 1) % q.length]; const l = hypot(b[0] - p[0], b[1] - p[1]); return [(b[0] - p[0]) / l, (b[1] - p[1]) / l]; }); let i0 = d.findIndex((e, i) => { const a = d[(i - 1 + d.length) % d.length]; return a[0] * e[0] + a[1] * e[1] < seuil; }); if (i0 < 0) i0 = 0; q = [...q.slice(i0), ...q.slice(0, i0)]; q.push(q[0]); }
  const dir = q.slice(1).map((p, i) => { const a = p[0] - q[i][0], b = p[1] - q[i][1], l = hypot(a, b); return [b / l, -a / l, l]; }), bandes = []; let deb = 0; dir.forEach((d, i) => { if (i && d[0] * dir[i - 1][0] + d[1] * dir[i - 1][1] < seuil) { bandes.push([deb, i]); deb = i; } }); bandes.push([deb, dir.length]);
  const rot = ferme && bandes.length === 1;                                   // une boucle toute ronde : pas de couture au départ
  const grand = max(...q.map((p) => p[0])), tour = [0]; for (let i = 0; i < w; i++) { const a = pousser(ct[i], grand), b = pousser(ct[(i + 1) % w], grand); tour.push(tour[i] + hypot(a[0] - b[0], a[1] - b[1])); } const haut = [0]; dir.forEach((d) => haut.push(haut[haut.length - 1] + d[2]));
  for (const [a, b] of bandes) { const base = P.length / 3;
    for (let j = a; j <= b; j++) { const d0 = j > a ? dir[j - 1] : rot ? dir[dir.length - 1] : dir[a], d1 = j < b ? dir[j] : rot ? dir[0] : dir[b - 1], na = d0[0] + d1[0], nz = d0[1] + d1[1], l = hypot(na, nz) || 1;
      for (let i = 0; i <= w; i++) { const c = ct[i % w], [x, y] = pousser(c, q[j][0]); P.push(x, y, q[j][1]); N.push(s * c[2] * na / l, s * c[3] * na / l, s * nz / l); U.push(tuile ? tour[i] / tuile[0] : 0, tuile ? haut[j] / tuile[1] : 0); } }
    for (let j = 0; j < b - a; j++) for (let i = 0; i < w; i++) { const e = base + j * W + i, f = e + 1, g = e + W, h = g + 1; if (envers) I.push(e, h, f, e, g, h); else I.push(e, f, h, e, h, g); } }
  for (const [oui, j, z] of [[fond, 0, -1], [bout, q.length - 1, 1]]) { if (!oui) continue; const c = net(ct.map((p) => pousser(p, q[j][0]))), t = j ? trous.map((h) => net(h.map((p) => [p[0], p[1]]))) : [], l = [c, ...t].flat(), base = P.length / 3, zz = z * s; l.forEach((p) => { P.push(p[0], p[1], q[j][1]); N.push(0, 0, zz); U.push(tuile ? p[0] / tuile[0] : 0, tuile ? p[1] / tuile[1] : 0); });
    for (const t3 of THREE.ShapeUtils.triangulateShape(c.map(v2), t.map((h) => h.map(v2)))) I.push(...(zz > 0 ? t3 : [t3[0], t3[2], t3[1]]).map((k) => base + k)); }
  const g = tourner(geo(P, N, U, I), axe); return brut ? g : maille(g, m);
}
/** un tour (lathe) : profil [[rayon, hauteur], …] autour de `axe` ('y' d'habitude) ; fermé s'il part de l'axe et y revient */
export const tour = (pf, m, n = 40, o = {}) => courir(rondC(n), pf, m, { axe: 'y', ...o });
/** un quart de rond, de (0, 0) à (−r, r) */
export const arrondi = (r, n = 4) => Array.from({ length: n + 1 }, (_, i) => { const a = i / n * PI / 2; return [cos(a) * r - r, sin(a) * r]; });
/** un pavé aux coins ronds (r) et aux arêtes douces (a), posé sur z = 0, haut de e */
export const pave = (w, h, e, m, { r = 0.02, a = 0.008, n = 4, tuile = null, dessous = 0 } = {}) => courir(rectC(w, h, r, n), [...(dessous ? arrondi(dessous, 2).map(([x, z]) => [x, dessous - z]).reverse() : [[0, 0]]), ...arrondi(a, 2).map(([x, z]) => [x, e - a + z])], m, { fond: true, bout: true, tuile });
/** une plaque de contour libre, percée de trous (des contours, dans le sens direct), de z = 0 à e ; les bords et les trous adoucis de a */
export function plaque(ct, trous, e, m, { a = 0.006, tuile = null } = {}) {
  const pf = [[-a, 0], [0, a], [0, e - a], [-a, e]], g = groupe(courir(ct, pf, m, { tuile, seuil: 0.95 })), T = trous.map((t) => t.map((p) => [p[0], p[1], p[2], p[3]]));
  T.forEach((t) => g.add(courir(t, [[a, 0], [0, a], [0, e - a], [a, e]], m, { envers: true, tuile, seuil: 0.95 })));
  for (const [z, s] of [[0, -1], [e, 1]]) { const c = net(ct.map((p) => pousser(p, -a))), tr = T.map((t) => net(t.map((p) => pousser(p, a)))), l = [c, ...tr].flat(), P = [], N = [], U = [], I = []; l.forEach((p) => { P.push(p[0], p[1], z); N.push(0, 0, s); U.push(tuile ? p[0] / tuile[0] : 0, tuile ? p[1] / tuile[1] : 0); }); for (const t of THREE.ShapeUtils.triangulateShape(c.map(v2), tr.map((h) => h.map(v2)))) I.push(...(s > 0 ? t : [t[0], t[2], t[1]])); g.add(maille(geo(P, N, U, I), m)); }
  return g;
}
export const trouRond = (x, y, r, n = 20) => rondC(n, r).map(([a, b, c, d]) => [a + x, b + y, c, d]);
export const trouRect = (x, y, w, h, r = 0.01, n = 3) => rectC(w, h, r, n).map(([a, b, c, d]) => [a + x, b + y, c, d]);
/** une boîte aux arêtes adoucies (44 triangles), centrée : la normale glisse d'une face à l'autre, l'arête accroche la lumière */
export function bloc(w, h, d, m, r = 0.006) {
  const T = [w, h, d], q = min(r, w / 2.01, h / 2.01, d / 2.01), P = [], N = [], U = [], I = [], id = {}, S = [-1, 1]; for (let a = 0; a < 3; a++) for (const i of S) for (const j of S) for (const k of S) { const s = [i, j, k], n = [0, 0, 0]; n[a] = s[a]; id[a + '' + i + j + k] = P.length / 3; P.push(...s.map((v, c) => v * (T[c] / 2 - (c === a ? 0 : q)))); N.push(...n); U.push(0, 0); }
  const g = (a, s) => id[a + '' + s.join('')], tri = (a, b, c) => { const p = (i) => V(...P.slice(i * 3, i * 3 + 3)), n = (i) => V(...N.slice(i * 3, i * 3 + 3)), A = p(a), k = p(b).sub(A).cross(p(c).sub(A)); k.dot(n(a).add(n(b)).add(n(c))) >= 0 ? I.push(a, b, c) : I.push(a, c, b); }, quad = (a, b, c, e) => { tri(a, b, c); tri(a, c, e); };
  for (let a = 0; a < 3; a++) { const b = (a + 1) % 3, c = (a + 2) % 3; for (const s of S) { const e = (u, v) => { const l = [0, 0, 0]; l[a] = s; l[b] = u; l[c] = v; return g(a, l); }; quad(e(-1, -1), e(1, -1), e(1, 1), e(-1, 1)); } }
  for (let c = 0; c < 3; c++) { const a = (c + 1) % 3, b = (c + 2) % 3; for (const s of S) for (const t of S) { const e = (u, v) => { const l = [0, 0, 0]; l[a] = s; l[b] = t; l[c] = v; return g(u, l); }; quad(e(a, -1), e(a, 1), e(b, 1), e(b, -1)); } } for (const i of S) for (const j of S) for (const k of S) tri(g(0, [i, j, k]), g(1, [i, j, k]), g(2, [i, j, k]));
  return maille(geo(P, N, U, I), m);
}

/* ───────── tige : un rond qui suit un chemin, bouts fermés ───────── */
export const chemin = (pts, n = 60, tension = 'centripetal') => { const c = new THREE.CatmullRomCurve3(pts.map((p) => (p.isVector3 ? p : V(...p))), false, tension); return c.getSpacedPoints(n); };
/** pts : des points (lissés, sauf `droit`) ; r : un rayon, ou une fonction de la part de chemin (0 à 1) ; bouts : 'plat', 'rond' ou rien */
export function tige(pts, r, m, { n = 60, cotes = 12, bouts = 'plat', droit = false, tuile = null, brut = false } = {}) {
  const C = droit ? pts.map((p) => (p.isVector3 ? p : V(...p))) : chemin(pts, n), L = C.length, T = C.map((p, i) => C[min(L - 1, i + 1)].clone().sub(C[max(0, i - 1)]).normalize()), R = typeof r === 'function' ? r : () => r, P = [], N = [], U = [], I = []; let u = abs(T[0].y) > 0.9 ? V(1, 0, 0) : V(0, 1, 0); u.addScaledVector(T[0], -u.dot(T[0])).normalize(); let s = 0; const W = cotes + 1;
  const anneaux = C.map((p, i) => { if (i) { u.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(T[i - 1], T[i])); u.addScaledVector(T[i], -u.dot(T[i])).normalize(); s += p.distanceTo(C[i - 1]); } const w = T[i].clone().cross(u); return { p, t: T[i], u: u.clone(), w, r: R(i / (L - 1)), s }; });
  anneaux.forEach((a) => { for (let j = 0; j <= cotes; j++) { const f = j / cotes * TAU, d = a.u.clone().multiplyScalar(cos(f)).addScaledVector(a.w, sin(f)); P.push(a.p.x + d.x * a.r, a.p.y + d.y * a.r, a.p.z + d.z * a.r); N.push(d.x, d.y, d.z); U.push(tuile ? j / cotes * TAU * a.r / tuile[0] : 0, tuile ? a.s / tuile[1] : 0); } });
  for (let i = 0; i < L - 1; i++) for (let j = 0; j < cotes; j++) { const e = i * W + j, f = e + 1, g = e + W, h = g + 1; I.push(e, f, h, e, h, g); }
  if (bouts) for (const [a, sens] of [[anneaux[0], -1], [anneaux[L - 1], 1]]) { const bagues = bouts === 'rond' ? [[1, 0], [0.8, 0.6], [0.45, 0.9]] : [[1, 0]], n0 = P.length / 3; bagues.forEach(([k, h], b) => { for (let j = 0; j < cotes; j++) { const f = j / cotes * TAU, d = a.u.clone().multiplyScalar(cos(f)).addScaledVector(a.w, sin(f)), q = a.p.clone().addScaledVector(d, a.r * k).addScaledVector(a.t, sens * a.r * h), nn = bouts === 'rond' ? d.clone().multiplyScalar(k).addScaledVector(a.t, sens * h).normalize() : a.t.clone().multiplyScalar(sens); P.push(q.x, q.y, q.z); N.push(nn.x, nn.y, nn.z); U.push(0, 0); } }); const c = P.length / 3, q = a.p.clone().addScaledVector(a.t, bouts === 'rond' ? sens * a.r : 0); P.push(q.x, q.y, q.z); N.push(a.t.x * sens, a.t.y * sens, a.t.z * sens); U.push(0, 0);
    for (let b = 0; b < bagues.length; b++) for (let j = 0; j < cotes; j++) { const k = (j + 1) % cotes, e = n0 + b * cotes + j, f = n0 + b * cotes + k; if (b === bagues.length - 1) { sens > 0 ? I.push(e, f, c) : I.push(f, e, c); } else { const g = e + cotes, h = f + cotes; sens > 0 ? I.push(e, f, h, e, h, g) : I.push(f, e, h, h, e, g); } } }
  const g = geo(P, N, U, I); return brut ? g : maille(g, m);
}
/** un tuyau courbe, creux et fermé : rayon dehors R, dedans r */
export function tuyau(pts, R, r, m, { n = 40, cotes = 20, tuile = null } = {}) {
  const C = chemin(pts, n), dehors = tige(C, R, m, { droit: true, cotes, bouts: null, tuile, brut: true }), dedans = tige(C, r, m, { droit: true, cotes, bouts: null, tuile, brut: true }), g = groupe(maille(dehors, m)); { const N = dedans.attributes.normal, I = dedans.index.array; for (let i = 0; i < N.array.length; i++) N.array[i] *= -1; for (let i = 0; i < I.length; i += 3) [I[i + 1], I[i + 2]] = [I[i + 2], I[i + 1]]; g.add(maille(dedans, m)); }
  const W = cotes + 1, L = C.length, a = dehors.attributes.position, b = dedans.attributes.position; for (const [k, s] of [[0, -1], [L - 1, 1]]) { const t = C[k ? L - 1 : 1].clone().sub(C[k ? L - 2 : 0]).normalize().multiplyScalar(s), P = [], N = [], U = [], I = []; for (let j = 0; j <= cotes; j++) for (const q of [a, b]) { P.push(q.getX(k * W + j), q.getY(k * W + j), q.getZ(k * W + j)); N.push(t.x, t.y, t.z); U.push(0, 0); } for (let j = 0; j < cotes; j++) { const e = j * 2; s > 0 ? I.push(e, e + 2, e + 3, e, e + 3, e + 1) : I.push(e, e + 3, e + 2, e, e + 1, e + 3); } g.add(maille(geo(P, N, U, I), m)); } return g;
}
/** le même contour, rentré (ou sorti) de `a` */
export const rentrer = (ct, a) => ct.map((p) => [...pousser(p, a), p[2], p[3]]);
/** un cadre fait de quatre barres coupées d'onglet : l × h dehors ; profil [[vers le dedans, hauteur], …], tourné dans le sens des aiguilles d'une montre */
export function cadreOnglet(l, h, pf, m) {
  const barre = (L, D) => { const P = [], N = [], U = [], I = [], q = pf.length, bout = (a, s) => s * (L / 2 - a - 0.0009); for (let i = 0; i < q; i++) { const a = pf[i], b = pf[(i + 1) % q], dy = b[0] - a[0], dz = b[1] - a[1], k = hypot(dy, dz) || 1, e = P.length / 3; for (const [p, s] of [[a, -1], [a, 1], [b, 1], [b, -1]]) { P.push(bout(p[0], s), -D / 2 + p[0], p[1]); N.push(0, -dz / k, dy / k); U.push(0, 0); } I.push(e, e + 1, e + 2, e, e + 2, e + 3); }
    for (const s of [-1, 1]) { const e = P.length / 3, u = Math.SQRT1_2; pf.forEach((p) => { P.push(bout(p[0], s), -D / 2 + p[0], p[1]); N.push(s * u, u, 0); U.push(0, 0); }); for (const t of THREE.ShapeUtils.triangulateShape(pf.map(v2), [])) I.push(...(s > 0 ? t : [t[0], t[2], t[1]]).map((x) => e + x)); } return maille(geo(P, N, U, I), m); };
  return groupe(barre(l, h), pose(barre(l, h), 0, 0, 0, 0, 0, PI), pose(barre(h, l), 0, 0, 0, 0, 0, PI / 2), pose(barre(h, l), 0, 0, 0, 0, 0, -PI / 2));
}
/** un bornier à vis : n contacts au pas `pas` le long de x ; les vis regardent +z, les fils entrent par le bas (−y) ; l'origine au milieu du dos */
export const bornes = (n, pas, m, { h = 0.10, e = 0.085, r = 0.030 } = {}) => { const g = groupe(bloc(n * pas, h, e, m, 0.004)); g.children[0].position.z = e / 2; for (let i = 0; i < n; i++) { const x = (i - (n - 1) / 2) * pas; g.add(pose(courir(rondC(18), [[r * 1.12, 0], [r * 1.12, 0.0012]], creux(), { bout: true }), x, h * 0.12, e - 0.0004), pose(courir(rondC(18), [[r, 0], [r, 0.004], [r * 0.85, 0.007]], INOX(), { bout: true }), x, h * 0.12, e), pose(maille(new THREE.BoxGeometry(r * 1.7, r * 0.26, 0.002), creux()), x, h * 0.12, e + 0.0072, 0, 0, 0.4 + i * 1.1), pose(maille(new THREE.BoxGeometry(pas * 0.62, 0.002, e * 0.55), creux()), x, -h / 2 - 0.0004, e * 0.5)); if (i) g.add(pose(maille(new THREE.BoxGeometry(0.0022, h * 0.96, 0.0012), creux()), x - pas / 2, 0, e)); } return g; };
/** la lentille d'un détecteur de passage : une demi-boule de facettes, chacune une petite loupe ; le dôme regarde vers −y */
export function facettes(R, m, detail = 3, limite = 0.10) {
  const g0 = new THREE.IcosahedronGeometry(1, detail), p = g0.attributes.position, S = [], cle = new Map(), id = (i) => { const k = [p.getX(i), p.getY(i), p.getZ(i)].map((v) => round(v * 1e4)).join(); if (!cle.has(k)) { cle.set(k, S.length); S.push({ v: V(p.getX(i), p.getY(i), p.getZ(i)).normalize(), c: [] }); } return cle.get(k); };
  for (let i = 0; i < p.count; i += 3) { const l = [id(i), id(i + 1), id(i + 2)], c = l.reduce((s, k) => s.add(S[k].v), V()).normalize(); l.forEach((k) => S[k].c.push(c)); }
  const P = [], N = [], U = [], I = [], pt = (q, n) => { P.push(q.x, q.y, q.z); N.push(n.x, n.y, n.z); U.push(0, 0); return P.length / 3 - 1; };
  for (const { v, c } of S) { if (v.y > limite) continue; const u = V(1, 0, 0).addScaledVector(v, -v.x).normalize(), w = v.clone().cross(u), l = c.map((q) => [atan2(q.dot(w), q.dot(u)), q]).sort((a, b) => a[0] - b[0]).map((x) => x[1]), n = l.length, bas = l.map((q) => q.clone().multiplyScalar(R * 0.972)), haut = l.map((q) => q.clone().lerp(v, 0.17).multiplyScalar(R * 0.996));
    const e = pt(v.clone().multiplyScalar(R * 1.004), v), h = haut.map((q, i) => pt(q, v.clone().lerp(l[i], 0.55).normalize())); for (let i = 0; i < n; i++) I.push(e, h[i], h[(i + 1) % n]);
    for (let i = 0; i < n; i++) { const j = (i + 1) % n, d = l[i].clone().add(l[j]).normalize().sub(v).normalize().multiplyScalar(0.8).add(v).normalize(), a = pt(haut[i], d), b = pt(haut[j], d), f = pt(bas[j], d), k = pt(bas[i], d); I.push(a, k, f, a, f, b); } }
  return maille(geo(P, N, U, I), m);
}
/** des fils côte à côte : l = [[écart en travers, écart vers le haut, matière, rayon], …] ; `travers` : le sens de la nappe au départ */
export const nappe = (pts, l, { n = 60, cotes = 8, travers = [1, 0, 0] } = {}) => { const C = chemin(pts, n), T = C.map((p, i) => C[min(n, i + 1)].clone().sub(C[max(0, i - 1)]).normalize()); let w = V(...travers); const X = T.map((t, i) => { if (i) w.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(T[i - 1], t)); w.addScaledVector(t, -w.dot(t)).normalize(); return w.clone(); }); return groupe(l.map(([e, h, m, r]) => tige(C.map((p, i) => p.clone().addScaledVector(X[i], e).addScaledVector(T[i].clone().cross(X[i]), h)), r, m, { droit: true, cotes }))); };
/** un cordon de soudure : une suite d'écailles */
export const cordon = (pts, r, { m = metal('#9aa1a9', 0.5), pas = 0.024, droit = false } = {}) => { const C = droit ? pts.map((p) => (p.isVector3 ? p : V(...p))) : pts.map((p) => V(...p)); let L = 0; C.forEach((p, i) => { if (i) L += p.distanceTo(C[i - 1]); }); const n = max(4, round(L / pas) * 3), q = droit ? new THREE.CatmullRomCurve3(C, false, 'centripetal').getSpacedPoints(n) : C.length === 2 ? Array.from({ length: n + 1 }, (_, i) => C[0].clone().lerp(C[1], i / n)) : chemin(C, n); return tige(q, (u) => r * (0.86 + 0.22 * (((u * n) % 3) / 3)), m, { droit: true, cotes: 7 }); };

/* ───────── la visserie (l'axe vers +z, posée sur z = 0) ───────── */
const INOX = () => metal('#c3c8cf', 0.3), creux = () => mate('#14171c', 0.95);
/** vis à tête cylindrique, six pans creux */
export const visCHC = (r, m = INOX()) => { const h = r * 1.05, hex = poly(Array.from({ length: 6 }, (_, i) => [cos(i * PI / 3) * r * 0.56, sin(i * PI / 3) * r * 0.56]), 0), g = courir(rondC(20), [[r, 0], [r, h - r * 0.16], [r * 0.94, h - r * 0.04], [r * 0.86, h]], m, { fond: true, bout: true, trous: [hex] }); return groupe(g, courir(hex, [[0, h], [0, h * 0.4]], m, { bout: true }), pose(courir(hex, [[0, 0], [0, h * 0.42]], creux(), { fond: false, bout: true }), 0, 0, 0)); };
/** vis à tête bombée, empreinte en croix */
export const visX = (r, m = INOX(), a = 0.5) => groupe(courir(rondC(18), [[r, 0], [r, r * 0.3], [r * 0.9, r * 0.48], [r * 0.6, r * 0.62], [r * 0.22, r * 0.68]], m, { fond: true, bout: true }), [a, a + PI / 2].map((b) => pose(maille(new THREE.BoxGeometry(r * 1.05, r * 0.2, r * 0.07), creux()), 0, 0, r * 0.655, 0, 0, b)));
const hexC = (r) => poly(Array.from({ length: 6 }, (_, i) => [cos(i * PI / 3 + 0.2) * r / 0.866, sin(i * PI / 3 + 0.2) * r / 0.866]), r * 0.1, 2);
export const ecrou = (r, h, m = INOX()) => courir(hexC(r), [[-r * 0.09, 0], [0, r * 0.08], [0, h - r * 0.08], [-r * 0.09, h]], m, { fond: true, bout: true, seuil: 0.95 });
export const rondelle = (r, e, m = INOX()) => courir(rondC(24), [[r - e * 0.25, 0], [r, e * 0.3], [r, e * 0.7], [r - e * 0.25, e]], m, { fond: true, bout: true });
/** un bout de tige filetée, de z = 0 à L */
export const filetage = (r, L, pas = 0.026, m = metal('#aeb5bd', 0.42), n = 12) => { const p = [[r * 0.86, 0]], k = max(2, round(L / pas)); for (let i = 0; i < k; i++) p.push([r, (i + 0.35) * L / k], [r * 0.86, (i + 0.95) * L / k]); p.push([r * 0.7, L]); return courir(rondC(n), p, m, { fond: true, bout: true, seuil: 0.5 }); };
/** écrou, rondelle et bout de tige qui dépasse */
export const boulon = (r, { depasse = 2.2, m = INOX(), re = 1.75, tige: t = true } = {}) => groupe(rondelle(r * re * 1.32, r * 0.35, m), pose(ecrou(r * re, r * 1.6, m), 0, 0, r * 0.35), t ? pose(filetage(r, r * depasse, 0.026), 0, 0, r * 1.9) : null);
/** un étrier : la tige en U qui serre un tube (rayon R, axe z) sur une plaque ; ses branches vont vers +y, longues de L */
export const etrier = (R, L, r, m = metal('#b9c0c7', 0.38)) => { const q = R + r, l = []; for (let i = 0; i <= 3; i++) l.push([q, L * (1 - i / 3), 0]); for (let i = 1; i < 14; i++) { const a = -i / 14 * PI; l.push([cos(a) * q, sin(a) * q, 0]); } for (let i = 0; i <= 3; i++) l.push([-q, L * i / 3, 0]); return tige(l, r, m, { droit: true, cotes: 10 }); };
/** un presse-étoupe, son axe vers +z (dehors) ; le câble passe au centre */
export const presse = (r, m, joint = gomme('#15181d'), long = 1) => { const hexa = poly(Array.from({ length: 6 }, (_, i) => [cos((i + 0.5) * PI / 3) * r * 1.18, sin((i + 0.5) * PI / 3) * r * 1.18]), r * 0.18, 2), g = groupe(courir(rondC(22), [[r * 1.06, 0], [r * 1.06, r * 0.1]], joint, { fond: true, bout: true }), courir(hexa, [[-r * 0.07, r * 0.1], [0, r * 0.17], [0, r * 0.66], [-r * 0.07, r * 0.73]], m, { fond: true, bout: true, seuil: 0.95 }), courir(rondC(26), [[r * 0.86, r * 0.7], [r * 0.86, r * (0.75 + 0.45 * long)], [r * 0.78, r * (0.98 + 0.5 * long)], [r * 0.62, r * (1.2 + 0.5 * long)], [r * 0.5, r * (1.24 + 0.5 * long)]], m, { fond: true, bout: true }), courir(rondC(18), [[r * 0.48, r * (1.1 + 0.5 * long)], [r * 0.48, r * (1.3 + 0.5 * long)], [r * 0.42, r * (1.36 + 0.5 * long)]], joint, { fond: true, bout: true })); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; g.add(pose(bloc(r * 0.08, r * 0.12, r * 0.42 * long, m, 0.002), cos(a) * r * 0.87, sin(a) * r * 0.87, r * (0.74 + 0.22 * long), 0, 0, a)); } return g; };
/** un collier de serrage en nylon autour de `ronds` (dans le plan xy, l'axe z au centre) ; sa tête est tournée vers l'angle a */
export const collier = (ronds, a = 0, m = plast('#dfe3e6', 0.5), l = 0.036) => { const e = 0.010, ct = elastique(ronds.map(([x, y, r]) => [x, y, r + 0.002]), 36), u = [cos(a), sin(a)]; let s = -1e9, p = null; for (const q of ct) { const d = q[0] * u[0] + q[1] * u[1]; if (d > s) { s = d; p = q; } } const an = atan2(p[3], p[2]); return groupe(courir(ct, [[0, -l / 2], [e, -l / 2], [e, l / 2], [0, l / 2]], m, { ferme: true }), pose(bloc(0.045, 0.07, l * 1.5, m, 0.008), p[0] + p[2] * 0.026, p[1] + p[3] * 0.026, 0, 0, 0, an), pose(bloc(0.075, e, l * 0.8, m, 0.003), p[0] + p[2] * 0.075, p[1] + p[3] * 0.075, 0, 0, 0, an)); };

/* ───────── les images : une planche où chaque étiquette a sa place ───────── */
export const police = (g, t, x, y, h, { gras = 600, cote = 'left', c, larg } = {}) => { if (c) g.fillStyle = c; g.font = `${gras} ${h}px Inter,"DejaVu Sans",sans-serif`; g.textAlign = cote; g.textBaseline = 'middle'; if (larg) g.fillText(t, x, y, larg); else g.fillText(t, x, y); };
export class Planche {
  constructor(l = 1024, h = 1024) { this.c = document.createElement('canvas'); this.c.width = l; this.c.height = h; this.g = this.c.getContext('2d'); this.g.fillStyle = '#808488'; this.g.fillRect(0, 0, l, h); this.s = new Uint16Array(l); this.m = {}; }
  /** réserve une place de w × h unités, px points par unité ; `dessin(g, w, h)` dessine en MILLIMÈTRES (× 100), l'origine en haut à gauche */
  zone(w, h, px, dessin) { const W = Math.ceil(w * px), H = Math.ceil(h * px), { g, c } = this; let X = 0, Y = 1e9; for (let x = 0; x + W + 8 <= c.width; x += 2) { let y = 0; for (let i = x; i < x + W + 8; i++) y = max(y, this.s[i]); if (y < Y) { Y = y; X = x; } } if (Y + H + 8 > c.height) { console.error('planche pleine'); Y = 0; } for (let i = X; i < X + W + 8; i++) this.s[i] = Y + H + 8; X += 4; Y += 4; g.save(); g.beginPath(); g.rect(X - 3, Y - 3, W + 6, H + 6); g.clip(); g.translate(X, Y); g.scale(W / (w * 100), H / (h * 100)); dessin(g, w * 100, h * 100); g.restore(); return { u0: X / c.width, u1: (X + W) / c.width, v0: 1 - (Y + H) / c.height, v1: 1 - Y / c.height, w, h }; }
  matiere(genre = 'etiquette', r = 0.5) { const k = genre + r; if (!this.m[k]) { if (!this.t) { this.t = new THREE.CanvasTexture(this.c); this.t.colorSpace = THREE.SRGBColorSpace; } const m = new THREE.MeshPhysicalMaterial({ map: this.t, roughness: r }); m.userData.genre = genre; m.userData.reglage = { px: max(this.c.width, this.c.height) }; this.m[k] = m; } return this.m[k]; }
  /** l'étiquette, à plat vers +z, son milieu à l'origine */
  plan(w, h, px, dessin, genre, r) { return this.poser(this.zone(w, h, px, dessin), genre, r); }
  poser(z, genre, r) { const { w, h, u0, u1, v0, v1 } = z; return maille(geo([-w / 2, -h / 2, 0, w / 2, -h / 2, 0, w / 2, h / 2, 0, -w / 2, h / 2, 0], [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1], [u0, v0, u1, v0, u1, v1, u0, v1], [0, 1, 2, 0, 2, 3]), this.matiere(genre, r)); }
  /** collée sur un cylindre debout (axe y) de rayon R, son milieu à l'angle a (0 : vers +x ; π/2 : vers +z) */
  courbe(R, a, w, h, px, dessin, genre, r) { const z = this.zone(w, h, px, dessin), n = max(3, round(w / R / 0.16)), P = [], N = [], U = [], I = []; for (let i = 0; i <= n; i++) { const t = a + (0.5 - i / n) * w / R; for (const s of [0, 1]) { P.push(cos(t) * R, (s - 0.5) * h, sin(t) * R); N.push(cos(t), 0, sin(t)); U.push(z.u0 + (z.u1 - z.u0) * i / n, s ? z.v1 : z.v0); } if (i) { const k = i * 2; I.push(k - 2, k, k + 1, k - 2, k + 1, k - 1); } } return maille(geo(P, N, U, I), this.matiere(genre, r)); }
}

/* ───────── la petite batterie étanche de 12 V (97 × 43 × 52 mm) : l'origine au milieu de son pied, son étiquette vers +z ─────────
   `dedans` : ouverte par une coupe, on y voit ses six éléments et leurs plaques. bornes : { plus, moins }, le haut des cosses */
export function batterie(pl, { dedans = false } = {}) {
  const W = 0.97, D = 0.43, H1 = 0.425, H = 0.52, e = 0.032, bac = plast('#33383f', 0.5), couvre = plast('#2a2e34', 0.46), g = new THREE.Group();
  g.add(courir(rectC(W, D, 0.028), [[-0.012, 0], [0, 0.012], [0, H1], ...(dedans ? [[-e, H1], [-e, e]] : [])], bac, { fond: true, bout: true, axe: 'y' }), pose(courir(rectC(W + 0.012, D + 0.012, 0.032), [[-0.02, 0], [0, 0.012], [0, H - H1 - 0.018], [-0.018, H - H1]], couvre, { fond: true, bout: true, axe: 'y' }), 0, H1 + 0.002, 0));
  if (dedans) { const l = (W - 2 * e) / 6, h = H1 - e - 0.012, plus = aplat('#8a4a2c', 0.9), moins = aplat('#7f8890', 0.9), feutre = aplat('#e9e6dc', 0.95), pont = mate('#8d9297', 0.6), cloison = aplat('#4b525a', 0.9);      /* les cloisons, d'un aplat elles aussi : vues par la tranche, des parois hachurées de 1,6 mm laissaient de fins traits par-dessus l'étiquette */ for (let i = 1; i < 6; i++) g.add(pose(maille(new THREE.BoxGeometry(0.016, h, D - 2 * e), cloison), -W / 2 + e + i * l, e + h / 2, 0)); for (let i = 0; i < 6; i++) { const x0 = -W / 2 + e + i * l + 0.012, n = 9, p = (l - 0.024) / n; for (let k = 0; k < n; k++) g.add(pose(maille(new THREE.BoxGeometry(p * 0.92, h * (k % 2 ? 0.88 : 0.82), D - 2 * e - 0.03), k % 2 ? feutre : k % 4 ? plus : moins), x0 + (k + 0.5) * p, e + h * 0.45, 0)); g.add(pose(bloc(l * 0.55, 0.03, 0.05, pont, 0.004), x0 + l * 0.38, e + h * 0.93, i % 2 ? 0.08 : -0.08)); } }
  g.add(pose(pave(0.62, 0.24, 0.012, couvre, { r: 0.02, a: 0.005 }), 0, H, -0.03, -PI / 2)); for (let i = 0; i < 6; i++) g.add(pose(bloc(0.05, 0.003, 0.008, mate('#0d0f12', 0.95), 0.001), -0.25 + i * 0.1, H + 0.0135, -0.03));
  g.add(pose(pl.plan(0.74, 0.27, 620, (c, w, h) => { c.fillStyle = '#e6e9ec'; c.fillRect(0, 0, w, h); c.fillStyle = '#d8812a'; c.fillRect(0, 0, w, 3.4); police(c, '12 V', 3, 11.6, 10.6, { gras: 800, c: '#1b2430' }); c.strokeStyle = '#1b2430'; c.lineWidth = 0.7; c.beginPath(); c.moveTo(30.5, 9.8); c.lineTo(38, 9.8); c.stroke(); c.setLineDash([1.9, 0.9]); c.beginPath(); c.moveTo(30.5, 12.9); c.lineTo(38, 12.9); c.stroke(); c.setLineDash([]); police(c, '1,3 Ah', 41.5, 11.9, 6.4, { gras: 700, c: '#1b2430' }); police(c, 'PLOMB ÉTANCHE  ·  RECHARGEABLE', 3, 19.8, 2.6, { c: '#1b2430' }); police(c, 'NE PAS OUVRIR  ·  À RECYCLER', 3, 23.6, 2.2, { c: '#55606d' }); c.strokeStyle = '#1b2430'; c.lineWidth = 0.45; c.beginPath(); c.moveTo(66, 17.6); c.lineTo(70.4, 17.6); c.lineTo(69.8, 23.4); c.lineTo(66.6, 23.4); c.closePath(); c.moveTo(65.5, 17.4); c.lineTo(70.9, 17.4); c.moveTo(65, 16.6); c.lineTo(71.4, 24.4); c.moveTo(71.4, 16.6); c.lineTo(65, 24.4); c.stroke(); }, 'etiquette', 0.4), 0, 0.225, D / 2 + 0.0012));
  const bornes = {}; for (const [nom, s, c, t] of [['moins', -1, '#17191d', '−'], ['plus', 1, '#c8281f', '+']]) { const x = s * 0.415, z = 0.12; g.add(pose(pave(0.09, 0.10, 0.02, plast(c, 0.42), { r: 0.015, a: 0.005 }), x, H, z, -PI / 2), pose(bloc(0.048, 0.062, 0.008, metal('#d9d3c2', 0.3), 0.002), x, H + 0.045, z), pose(pl.plan(0.07, 0.07, 420, (q, w, h) => { q.fillStyle = '#2a2e34'; q.fillRect(0, 0, w, h); police(q, t, w / 2, h / 2 + 0.2, 7, { gras: 800, cote: 'center', c: s > 0 ? '#ff6a5c' : '#e8edf2' }); }), x - s * 0.095, H + 0.0012, z, -PI / 2)); bornes[nom] = [x, H + 0.07, z]; }
  return Object.assign(g, { bornes });
}
/** une cosse isolée enfilée sur une languette : son manchon, au bout du fil ; le fil part vers +y */
export const cosse = (c) => pose(bloc(0.072, 0.10, 0.034, plast(c, 0.4), 0.012), 0, 0.045, 0);

/* ───────── deux matières dessinées, sans raccord ───────── */
/** un bruit qui se répète : des vagues de plus en plus fines */
const bruit = (W, octaves, graine) => { const r = hasard(graine), o = new Float32Array(W * W); for (const [n, k] of octaves) { const g = Array.from({ length: n * n }, () => r() * 2 - 1), f = (x) => x * x * (3 - 2 * x); for (let y = 0; y < W; y++) { const Y = y / W * n, j = Y | 0, v = f(Y - j); for (let x = 0; x < W; x++) { const X = x / W * n, i = X | 0, u = f(X - i), q = (a, b) => g[((b + n) % n) * n + (a + n) % n]; o[y * W + x] += k * ((q(i, j) * (1 - u) + q(i + 1, j) * u) * (1 - v) + (q(i, j + 1) * (1 - u) + q(i + 1, j + 1) * u) * v); } } } return o; };
const image = (W, f, couleur) => { const c = document.createElement('canvas'); c.width = c.height = W; const g = c.getContext('2d'), d = g.createImageData(W, W); for (let i = 0; i < W * W; i++) { const [r, v, b] = f(i % W, (i / W) | 0, i); d.data[i * 4] = r; d.data[i * 4 + 1] = v; d.data[i * 4 + 2] = b; d.data[i * 4 + 3] = 255; } g.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); if (couleur) t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
/** l'acier galvanisé : des fleurs de zinc, chacune un peu plus claire ou plus sombre, chacune un peu penchée ; un carreau en montre n × n */
export function galva({ n = 8, W = 512, graine = 4, c = [199, 205, 211], r = 0.46, penche = 0.085, ecart = 0.13 } = {}) {
  const h = hasard(graine), S = Array.from({ length: n * n }, (_, i) => ({ x: (i % n + 0.08 + h() * 0.84) / n, y: ((i / n | 0) + 0.08 + h() * 0.84) / n, k: h(), a: h() * TAU, p: h(), f: 1.4 + h() * 1.6 })), de = new Uint16Array(W * W), bord = new Float32Array(W * W), fin = bruit(W, [[64, 0.5], [128, 0.5]], graine + 1), larg = bruit(W, [[3, 0.6], [6, 0.4]], graine + 2);
  for (let y = 0; y < W; y++) for (let x = 0; x < W; x++) { const X = x / W, Y = y / W, I = X * n | 0, J = Y * n | 0; let a = 9, b = 9, q = 0; for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) { const k = ((J + j + n) % n) * n + (I + i + n) % n, s = S[k]; let dx = abs(X - s.x), dy = abs(Y - s.y); dx = min(dx, 1 - dx); dy = min(dy, 1 - dy); const d = hypot(dx, dy); if (d < a) { b = a; a = d; q = k; } else if (d < b) b = d; } de[y * W + x] = q; bord[y * W + x] = min(1, (b - a) * n * 9); }
  const plume = (x, y, s) => { let dx = x / W - s.x, dy = y / W - s.y; dx -= round(dx); dy -= round(dy); const a = atan2(dy, dx) + s.a, d = hypot(dx, dy) * n; return 0.5 + 0.5 * cos(a * 6 + sin(d * 9 + s.a) * 0.7) * cos((d * 26) * s.f * 0.5); };
  const m = metal('#ffffff', r).clone(); m.userData = { genre: 'metal', reglage: { px: W } }; m.map = image(W, (x, y, i) => { const s = S[de[i]], v = 1 + ecart * (s.k - 0.55) + 0.05 * (plume(x, y, s) - 0.5) + 0.035 * fin[i] + 0.05 * larg[i] - 0.05 * (1 - bord[i]); return c.map((q) => max(0, min(255, q * v))); }, true);
  m.normalMap = image(W, (x, y, i) => { const s = S[de[i]], t = penche * (0.35 + s.p), nx = cos(s.a) * t + 0.02 * fin[i], ny = sin(s.a) * t + 0.02 * fin[(i + 37) % (W * W)], l = hypot(nx, ny, 1); return [127.5 * (nx / l + 1), 127.5 * (ny / l + 1), 127.5 * (1 / l + 1)]; }, false); return m;
}
/** le béton : un gris un peu nuagé, du grain, des bulles d'air */
export function beton({ W = 512, graine = 9, c = [166, 167, 166], bulles = 210, r = 0.92 } = {}) {
  const h = hasard(graine), a = bruit(W, [[4, 0.4], [9, 0.3], [21, 0.2], [48, 0.18]], graine), f = bruit(W, [[128, 0.5], [256, 0.5]], graine + 3), t = new Float32Array(W * W), cail = new Float32Array(W * W); const poser = (o, n, r0, r1, k) => { for (let e = 0; e < n; e++) { const x = h() * W, y = h() * W, q = r0 + h() * h() * (r1 - r0), al = 0.7 + h() * 0.6, v = k * (0.5 + h() * 0.5), R = Math.ceil(q * 1.6); for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const d = hypot(i * al, j / al) / q; if (d < 1.15) { const X = ((x + i | 0) + W) % W, Y = ((y + j | 0) + W) % W; o[Y * W + X] = max(o[Y * W + X], v * min(1, (1.15 - d) * 3)); } } } }; poser(t, bulles, 0.8, 4.6, 1); poser(cail, 260, 1.5, 6, 0.35);
  const m = mat.mat('#ffffff', r); m.userData = { genre: 'mat', reglage: { px: W } }; m.map = image(W, (x, y, i) => { const v = 1 + 0.10 * a[i] + 0.075 * f[i] + 0.10 * cail[i] - 0.5 * t[i]; return c.map((q, k) => max(0, min(255, q * v + (k === 0 ? 3 : k === 2 ? -3 : 0) * a[i]))); }, true); m.bumpMap = image(W, (x, y, i) => { const v = 150 + 14 * a[i] + 16 * f[i] - 100 * t[i] + 8 * cail[i]; return [v, v, v]; }, false); m.bumpScale = 0.9; return m;
}
