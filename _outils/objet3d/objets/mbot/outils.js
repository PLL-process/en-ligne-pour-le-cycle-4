/* outils.js — l'établi de cet objet. Le même fichier sert à `composants` et à `mbot` (l'exporteur ne sert que le dossier de l'objet) : le modifier aux deux endroits.
   1. `atelier()` : le moule, la plume et les petits composants de pieces_vraies.js. Ce fichier ne les exporte pas : on le relit et on les lui demande,
      sans en recopier une ligne (le jour où il les exporte, un `import` suffit).
   2. des solides FERMÉS (anneaux, revolution, prisme, boyau) : la vue sait alors les boucher et les hachurer quand on coupe.
      Leurs normales cassent aux arêtes vives et glissent sur les arrondis : rien à régler pièce par pièce. */
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const PI = Math.PI;
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
/** met en place ; ne touche à l'orientation que si on en donne une */
export const pose = (o, x = 0, y = 0, z = 0, ...t) => { o.position.set(x, y, z); if (t.length) o.rotation.set(t[0] || 0, t[1] || 0, t[2] || 0); return o; };
export const groupe = (...l) => { const g = new THREE.Group(); l.flat(9).forEach((x) => x && g.add(x)); return g; };
export const maille = (g, m) => { const o = new THREE.Mesh(g, m); o.castShadow = !m.transparent; o.receiveShadow = true; return o; };
/** une matière par réglage : la même demande rend le même objet */
export const garde = (f) => { const m = {}; return (...a) => m[JSON.stringify(a)] || (m[JSON.stringify(a)] = f(...a)); };

const PRETES = ['VERNIS', 'RELIEF', 'Moule', 'Piece', 'Planche', 'M', 'lueur', 'tiroir', 'filet', 'cercle', 'rect', 'profil', 'sansDouble', 'ecrire', 'toile', 'texture', 'router', 'faceCircuit', 'plaque', 'femelle', 'males', 'broche', 'boitier', 'cadran', 'tqfp', 'soic', 'quartz', 'condo', 'bouton', 'conge', 'cms', 'soudures', 'prise4', 'glissiere', 'sot23', 'tete', 'dessinFiche'];
let _atelier;
export const atelier = () => _atelier || (_atelier = (async () => { const lu = await (await fetch('/pieces_vraies.js')).text(), u = URL.createObjectURL(new Blob([lu.replace("from './kit.js'", `from '${location.origin}/kit.js'`), `\nexport { ${PRETES.join(', ')} };\n`], { type: 'text/javascript' })); return import(u); })());

/** normales : lisses tant que deux faces voisines font moins de `degres`, cassées au-delà ; chaque face pèse selon son angle au sommet */
export function aretes(g, degres = 38) {
  const q = g.index ? g.toNonIndexed() : g, p = q.attributes.position, n = p.count, cos = Math.cos(degres * PI / 180), F = [], par = new Map(), A = V(), B = V(), C = V(), cle = (i) => `${Math.round(p.getX(i) * 2e4)},${Math.round(p.getY(i) * 2e4)},${Math.round(p.getZ(i) * 2e4)}`;
  for (let i = 0; i < n; i += 3) { A.fromBufferAttribute(p, i); B.fromBufferAttribute(p, i + 1); C.fromBufferAttribute(p, i + 2); const f = B.clone().sub(A).cross(C.clone().sub(A)).normalize(), S = [A, B, C]; F.push(f); for (let j = 0; j < 3; j++) { const u = S[(j + 1) % 3].clone().sub(S[j]).normalize(), v = S[(j + 2) % 3].clone().sub(S[j]).normalize(), k = cle(i + j); let l = par.get(k); if (!l) par.set(k, l = []); l.push([f, Math.acos(Math.min(1, Math.max(-1, u.dot(v))))]); } }
  const N = new Float32Array(n * 3), s = V(); for (let i = 0; i < n; i++) { const f = F[(i / 3) | 0]; s.set(0, 0, 0); for (const [g_, a] of par.get(cle(i))) if (f.dot(g_) > cos) s.addScaledVector(g_, a); if (s.lengthSq() < 1e-12) s.copy(f); s.normalize().toArray(N, i * 3); }
  q.setAttribute('normal', new THREE.BufferAttribute(N, 3)); return q;
}

/** un solide fait d'anneaux qui se suivent, chacun une boucle de points [x, y, z] (ou un seul point : une pointe) ; les deux bouts se ferment à plat.
    `couleurs` : une couleur par anneau (deux anneaux au même endroit : la couleur change net) ; `ouvert` : ne ferme pas les bouts ; `boucle` : le dernier rejoint le premier */
export function anneaux(l, m, { casse = 38, couleurs = null, ouvert = false, boucle = false, envers = false } = {}) {
  const P = [], C = [], I = [], deb = [], pareil = (a, b) => a.length === b.length && a.every((p, i) => Math.abs(p[0] - b[i][0]) + Math.abs(p[1] - b[i][1]) + Math.abs(p[2] - b[i][2]) < 1e-7), co = new THREE.Color();
  l.forEach((a, k) => { deb.push(P.length / 3); a.forEach((p) => { P.push(...p); if (couleurs) { co.set(couleurs[k]); C.push(co.r, co.g, co.b); } }); });
  const lier = (j, k) => { const a = l[j], b = l[k], x = deb[j], y = deb[k]; if (pareil(a, b)) return; const n = Math.max(a.length, b.length); for (let i = 0; i < n; i++) { const e = (i + 1) % n; if (a.length === 1) I.push(x, y + e, y + i); else if (b.length === 1) I.push(x + i, x + e, y); else I.push(x + i, x + e, y + e, x + i, y + e, y + i); } };
  for (let j = 1; j < l.length; j++) lier(j - 1, j); if (boucle) lier(l.length - 1, 0);
  if (!ouvert && !boucle) for (const [j, s] of [[0, 1], [l.length - 1, -1]]) { const a = l[j]; if (a.length < 3) continue; const c = a.reduce((o, p) => o.add(V(...p)), V()).divideScalar(a.length), nn = V(); a.forEach((p, i) => { const q = a[(i + 1) % a.length]; nn.add(V(...p).sub(c).cross(V(...q).sub(c))); }); nn.normalize(); const u = V(...a[0]).sub(c); u.addScaledVector(nn, -u.dot(nn)).normalize(); const w = nn.clone().cross(u), d = a.map((p) => { const q = V(...p).sub(c); return new THREE.Vector2(q.dot(u), q.dot(w)); });
    for (const t of THREE.ShapeUtils.triangulateShape(d, [])) I.push(...(s > 0 ? [t[0], t[2], t[1]] : t).map((i) => deb[j] + i)); }
  /* tourné vers le dehors : le volume signé, compté depuis le milieu, doit être positif (`envers` : le contraire, pour une surface ouverte creuse) */
  { let vol = 0; const o = V(), a = V(), b = V(), c = V(); for (let i = 0; i < P.length; i += 3) o.add(a.fromArray(P, i)); o.divideScalar(P.length / 3); for (let i = 0; i < I.length; i += 3) { a.fromArray(P, I[i] * 3).sub(o); b.fromArray(P, I[i + 1] * 3).sub(o); c.fromArray(P, I[i + 2] * 3).sub(o); vol += a.dot(b.cross(c)); } if (vol < 0 !== envers) for (let i = 0; i < I.length; i += 3) [I[i + 1], I[i + 2]] = [I[i + 2], I[i + 1]]; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); if (couleurs) g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); return maille(aretes(g, casse), m);
}
/** un profil [[r, h, couleur], …] tourné autour d'un axe ; r = 0 aux deux bouts : un solide plein ; `boucle` : le profil est un tour complet (un tube, une bague) ;
    `rayon(r, h, a)` déforme le rayon selon l'angle, `onde(a, j)` décale l'anneau j le long de l'axe (un bord de peinture n'est jamais tout à fait droit) */
export function revolution(pf, m, { n = 48, axe = 'y', boucle = false, ouvert = false, envers = false, casse = 38, rayon = null, tour = 0, onde = null } = {}) {
  const pt = (r, h, a) => { const c = Math.cos(a) * r, s = Math.sin(a) * r; return axe === 'x' ? [h, s, c] : axe === 'z' ? [c, s, h] : [c, h, s]; };
  const l = pf.map(([r, h], j) => r < 1e-6 ? [pt(0, h, 0)] : Array.from({ length: n }, (_, i) => { const a = tour + i / n * 2 * PI, d = onde ? onde(a, j) : 0; return pt(rayon ? rayon(r, h, a) : r, h + d, a); }));
  return anneaux(l, m, { casse, boucle, ouvert, envers, couleurs: pf[0].length > 2 ? pf.map((p) => p[2]) : null });
}
/** un contour sans points doubles ni points alignés : sinon le dessus et le bord ne se rejoignent pas, et le solide n'est plus fermé */
const propre = (ct, e = 2e-4) => { let l = ct.filter((p, i) => { const q = ct[(i + ct.length - 1) % ct.length]; return Math.hypot(p[0] - q[0], p[1] - q[1]) > e; }); for (let t = 0; t < 3; t++) l = l.filter((p, i) => { const a = l[(i + l.length - 1) % l.length], b = l[(i + 1) % l.length], u = [p[0] - a[0], p[1] - a[1]], v = [b[0] - p[0], b[1] - p[1]]; return Math.abs(u[0] * v[1] - u[1] * v[0]) > 1e-6 * Math.hypot(...u) * Math.hypot(...v) || u[0] * v[0] + u[1] * v[1] < 0; }); return l; };
/** un contour plan [[x, y], …] monté de z0 à z1, ses arêtes adoucies de `b` (le contour reste la plus grande taille) ; `trous` : des contours */
export function prisme(ct, z0, z1, m, { b = 0, trous = [], casse = 38, n = 2 } = {}) {
  const s = new THREE.Shape(propre(ct).map((p) => new THREE.Vector2(p[0], p[1]))); trous.forEach((h) => s.holes.push(new THREE.Path(propre(h).map((p) => new THREE.Vector2(p[0], p[1])))));
  const g = new THREE.ExtrudeGeometry(s, { depth: z1 - z0 - 2 * b, bevelEnabled: b > 0, bevelSize: b, bevelThickness: b, bevelOffset: -b, bevelSegments: n, steps: 1 }); g.translate(0, 0, z0 + b); g.deleteAttribute('uv'); return maille(aretes(g, casse), m);
}
/** coupe les arêtes plus longues que `pas` (la même arête se coupe pareil des deux côtés : le solide reste fermé). Pour une grande face qu'on ne découvre qu'à la coupe :
    cuire.py ne la découpe pas de lui-même, et sa lumière s'étirerait en triangles */
export function resserrer(o, pas) {
  let p = Array.from(o.geometry.attributes.position.array), n = Array.from(o.geometry.attributes.normal.array); const v = (a, i) => a.slice(i * 3, i * 3 + 3), mil = (a, b) => a.map((x, k) => (x + b[k]) / 2), long = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) > pas * 1.0001;
  for (let tour = 0; tour < 8; tour++) { const P = [], N = []; let coupe = 0; const met = (...l) => l.forEach(([a, b]) => { P.push(...a); N.push(...b); });
    for (let i = 0; i < p.length / 3; i += 3) { let S = [0, 1, 2].map((j) => [v(p, i + j), v(n, i + j)]), c = [0, 1, 2].map((j) => long(S[j][0], S[(j + 1) % 3][0])), nb = c.filter(Boolean).length; const m = (j) => [mil(S[j][0], S[(j + 1) % 3][0]), mil(S[j][1], S[(j + 1) % 3][1])], tourne = (k) => { S = [0, 1, 2].map((j) => S[(j + k) % 3]); };
      if (!nb) { met(...S); continue; } coupe++; if (nb === 3) { const [a, b, q] = [m(0), m(1), m(2)]; met(S[0], a, q, a, S[1], b, q, b, S[2], a, b, q); } else if (nb === 1) { tourne(c.indexOf(true)); const a = m(0); met(S[0], a, S[2], a, S[1], S[2]); } else { tourne((c.indexOf(false) + 1) % 3); const a = m(0), b = m(1); met(a, S[1], b, S[0], a, b, S[0], b, S[2]); } }
    p = P; n = N; if (!coupe) break; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); o.geometry = g; return o;
}
/** une ligne brisée aux coins arrondis de `r` */
export function arrondi(pts, r = 0.1, n = 5) {
  const P = pts.map((p) => V(...p)), o = [P[0]]; for (let i = 1; i < P.length - 1; i++) { const u = P[i - 1].clone().sub(P[i]), v = P[i + 1].clone().sub(P[i]), lu = u.length(), lv = v.length(); u.divideScalar(lu); v.divideScalar(lv); const an = Math.acos(Math.min(1, Math.max(-1, u.dot(v)))); if (an > PI - 0.02) { o.push(P[i]); continue; } let t = r / Math.tan(an / 2); t = Math.min(t, 0.4999 * lu, 0.4999 * lv); const R = t * Math.tan(an / 2), bis = u.clone().add(v).normalize(), c = P[i].clone().addScaledVector(bis, R / Math.sin(an / 2)), a = P[i].clone().addScaledVector(u, t).sub(c), b = P[i].clone().addScaledVector(v, t).sub(c), th = a.angleTo(b), ax = a.clone().cross(b).normalize(); for (let j = 0; j <= n; j++) o.push(a.clone().applyAxisAngle(ax, th * j / n).add(c)); }
  o.push(P[P.length - 1]); return o.filter((p, i) => !i || p.distanceTo(o[i - 1]) > 4e-4);
}
export const courbe = (pts, n = 24, tension = 0.5) => new THREE.CatmullRomCurve3(pts.map((p) => p.isVector3 ? p : V(...p)), false, 'catmullrom', tension).getSpacedPoints(n);
/** un fil plein le long de points ; `cotes` : 4 pour une broche carrée (tournée de 45°) ; `plat` : [largeur, épaisseur] d'un ruban ; r peut dépendre de la place (0 → 1) */
export function boyau(pts, r, m, { cotes = 12, casse = 50, plat = null, haut = null, tour = 0 } = {}) {
  const P = pts.map((p) => p.isVector3 ? p : V(...p)), N = P.length, T = P.map((p, i) => P[Math.min(N - 1, i + 1)].clone().sub(P[Math.max(0, i - 1)]).normalize()); let u = haut ? V(...haut) : Math.abs(T[0].y) > 0.9 ? V(1, 0, 0) : V(0, 1, 0); u.addScaledVector(T[0], -u.dot(T[0])).normalize(); const R = typeof r === 'function' ? r : () => r;
  const l = P.map((p, i) => { if (i) { u.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(T[i - 1], T[i])); u.addScaledVector(T[i], -u.dot(T[i])).normalize(); } const w = T[i].clone().cross(u), q = R(N > 1 ? i / (N - 1) : 0); return Array.from({ length: cotes }, (_, j) => { const b = tour + (cotes === 4 ? PI / 4 : 0) + j / cotes * 2 * PI, k = cotes === 4 ? Math.SQRT2 : 1, [x, y] = plat ? [plat[0] / 2, plat[1] / 2] : [q, q]; return p.clone().addScaledVector(u, Math.cos(b) * x * k).addScaledVector(w, Math.sin(b) * y * k).toArray(); }); });
  return anneaux(l, m, { casse });
}
/** un ruban plat le long d'une ligne brisée [[x, y], …] : son contour, bouts ronds (une piste de circuit imprimé) */
export function ruban(pts, l, n = 5) {
  const N = pts.length, d = pts.slice(1).map((p, i) => { const a = p[0] - pts[i][0], b = p[1] - pts[i][1], q = Math.hypot(a, b); return [a / q, b / q]; }), G = [], D = [];
  pts.forEach((p, i) => { const a = d[Math.max(0, i - 1)], b = d[Math.min(N - 2, i)], nx = -(a[1] + b[1]), ny = a[0] + b[0], q = Math.hypot(nx, ny) || 1, k = l / 2 / Math.max(0.3, (nx / q) * -a[1] + (ny / q) * a[0]); G.push([p[0] + nx / q * k, p[1] + ny / q * k]); D.push([p[0] - nx / q * k, p[1] - ny / q * k]); });
  const bout = (p, [x, y], s) => Array.from({ length: n - 1 }, (_, i) => { const t = (i + 1) / n * PI, nx = -y * s, ny = x * s; return [p[0] + (nx * Math.cos(t) + x * s * Math.sin(t)) * l / 2, p[1] + (ny * Math.cos(t) + y * s * Math.sin(t)) * l / 2]; });
  return [...G, ...bout(pts[N - 1], d[N - 2], 1), ...D.reverse(), ...bout(pts[0], d[0], -1)];
}
/** un polygone fermé aux coins ronds : r, un rayon ou un par coin */
export const poly = (pts, r = 0.05, n = 4) => { const N = pts.length, o = []; pts.forEach((p, i) => { const a = pts[(i + N - 1) % N], b = pts[(i + 1) % N], R = Array.isArray(r) ? r[i] : r, m = (q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 0]; arrondi([m(a), [p[0], p[1], 0], m(b)], R, n).slice(1, -1).forEach((q) => o.push([q.x, q.y])); }); return o; };
/** une fente aux bouts ronds, centrée en (x, y), longue de l, large de w, couchée ou debout */
export const fente = (x, y, l, w, debout = false, n = 6) => cadre(x - (debout ? w : l) / 2, y - (debout ? l : w) / 2, x + (debout ? w : l) / 2, y + (debout ? l : w) / 2, w / 2 * 0.999, n);
export const rond = (r, n = 32, x = 0, y = 0, a0 = 0) => Array.from({ length: n }, (_, i) => { const a = a0 + i / n * 2 * PI; return [x + Math.cos(a) * r, y + Math.sin(a) * r]; });
/** un rectangle aux coins ronds ; r : un rayon ou quatre [bas gauche, bas droite, haut droite, haut gauche] */
export const cadre = (x0, y0, x1, y1, r = 0.05, n = 6) => { const R = Array.isArray(r) ? r : [r, r, r, r], l = []; [[x0 + R[0], y0 + R[0], PI, R[0]], [x1 - R[1], y0 + R[1], 1.5 * PI, R[1]], [x1 - R[2], y1 - R[2], 0, R[2]], [x0 + R[3], y1 - R[3], 0.5 * PI, R[3]]].forEach(([a, b, d, q]) => { if (q < 1e-6) return l.push([a, b]); for (let i = 0; i <= n; i++) l.push([a + Math.cos(d + i / n * PI / 2) * q, b + Math.sin(d + i / n * PI / 2) * q]); }); return l; };
export const boite = (w, h, d, m, r = 0.02, n = 2) => maille(new RoundedBoxGeometry(w, h, d, n, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), m);
/** une image dessinée, à plat, tournée vers +z ; le dessin se fait en unités × 100 */
export function etiquette(w, h, px, dessin, { rug = 0.5, clair = false, genre = null, lueur = 0 } = {}) {
  const c = document.createElement('canvas'); c.width = px; c.height = Math.round(px * h / w); const g = c.getContext('2d'), k = px / w / 100; g.scale(k, k); dessin(g, w * 100, h * 100); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = lueur ? new THREE.MeshBasicMaterial({ map: t, toneMapped: false }) : new THREE.MeshPhysicalMaterial({ map: t, roughness: rug, transparent: clair, depthWrite: !clair }); m.userData.genre = genre || (lueur ? 'ecran' : clair ? 'autocollant' : 'etiquette'); if (lueur) m.userData.reglage = { gain: lueur }; return maille(new THREE.PlaneGeometry(w, h), m);
}
export const police = (g, t, x, y, h, gras = 600, cote = 'left', famille = 'Inter,"DejaVu Sans",sans-serif') => { g.font = `${gras} ${h}px ${famille}`; g.textAlign = cote; g.textBaseline = 'middle'; g.fillText(t, x, y); };
