/* Le presse-papier « Le dé sur sa pointe » (TP 4e, atelier CAO, « ton presse-papier en 3D ») : l'objet que l'élève a dessiné dans Onshape, tel qu'il
   sort de l'imprimante 3D. La page le dit : les deux pièces partent en STL vers l'imprimante, et le jeu de 0,25 mm sert, « une fois imprimés », à poser
   le dé sans forcer. (Le bronze de l'étape 12 ne sert qu'à calculer une masse : les couleurs restent celles de l'apparence, pierre et doré.)
   Ce qu'on voit de près, et qui est vrai d'une pièce imprimée (couches de 0,2 mm, fil de 0,45 mm) :
     le socle est imprimé debout : ses couches sont à plat ; sur les dessus, le tour du bord puis des lignes à 45° ;
     le dé est imprimé posé sur son 6, à part : ses couches penchent avec lui ; le dessus du 1 a ses lignes à 45° ; les points sont peints ;
     les arêtes vives sont adoucies de 0,3 mm : une buse ne fait pas d'angle vif.
   LES COTES SONT CELLES DU TP, calculées comme le Variable Studio de l'élève (tests_objet3d_presse_papier.py les relit dans le maillage) :
     φ = (1 + √5) / 2 · M = 89 mm d'un plat à l'autre · C = M/φ ≈ 55 mm · Hsocle = M/φ⁴ ≈ 13 mm · Rsocle = Hsocle/φ² ≈ 5 mm · Rde = C/φ⁴ ≈ 8 mm
     dessus du socle à 19 mm · penetr = M/φ⁶ ≈ 5 mm · jeu de l'empreinte : 0,25 mm · points : C/φ⁴ de large, C/φ⁷ de creux, à C/φ³ du centre.
   Le dé est tourné comme dans le film et dans le TP : 45° autour de x, puis 35,26° autour de z ; le 1 en haut devant, le 2 à droite, le 4 en bas.
   Trois solides fermés (la coupe les bouche et les hachure) ; plinthe et moulure, de même couleur, se hachurent d'un seul trait : c'est le socle.
   Unité : le MÈTRE, à l'échelle réelle (comme l'ancien .glb) ; y = 0 est le plan Top du TP, le dessus de la plinthe. */
import * as THREE from 'three';

const PHI = (1 + Math.sqrt(5)) / 2, M = 89, C = M / PHI, HS = M / PHI ** 4, RS = HS / PHI ** 2, RD = C / PHI ** 4, PEN = M / PHI ** 6, JEU = 0.25, H2 = 19, DP = C / PHI ** 4, PP = C / PHI ** 7, G = C / PHI ** 3, RC = (DP * DP / 4 + PP * PP) / (2 * PP);
const h = C / 2 - RD, YC = H2 - PEN + h * Math.sqrt(3) + RD, PI = Math.PI, TAU = PI * 2, { cos, sin, hypot, sqrt, abs, min, max } = Math, mix = (a, b, k) => a + (b - a) * k;
const COUCHE = 0.2, FIL = 0.45, RANGS = 64, LONG = 42;                       // l'image des couches : 64 rangs de haut, 42 mm de long
const DOUX = 0.3;                                                            // l'arête adoucie

/** des triangles, en millimètres ; un sommet : place, normale, image (u le long du fil, v en travers : un rang = 1), couleur */
class Moule {
  constructor(mat4 = new THREE.Matrix4()) { this.P = []; this.N = []; this.U = []; this.C = []; this.I = []; this.m = mat4; this.r = new THREE.Matrix3().setFromMatrix4(mat4); }
  s([x, y, z], [a, b, c], u, v, coul = [1, 1, 1]) { const p = new THREE.Vector3(x, y, z).applyMatrix4(this.m), n = new THREE.Vector3(a, b, c).applyMatrix3(this.r).normalize(); this.P.push(p.x / 1000, p.y / 1000, p.z / 1000); this.N.push(n.x, n.y, n.z); this.U.push(u / LONG, v / RANGS); this.C.push(...coul); return this.P.length / 3 - 1; }
  t(a, b, c) { const { P, N } = this, v = (i) => new THREE.Vector3(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]), A = v(a), e = v(b).sub(A), f = v(c).sub(A), n = e.cross(f); if (n.lengthSq() < 1e-22) return; let d = 0; for (const i of [a, b, c]) d += n.x * N[i * 3] + n.y * N[i * 3 + 1] + n.z * N[i * 3 + 2]; if (d >= 0) this.I.push(a, b, c); else this.I.push(a, c, b); }
  /** des rangées de sommets, cousues l'une à l'autre */
  coudre(rangees, boucle = false) { for (let j = 1; j < rangees.length; j++) { const A = rangees[j - 1], B = rangees[j], n = A.length; for (let i = 0; i < (boucle ? n : n - 1); i++) { const k = (i + 1) % n; if ((i + j) % 2) { this.t(A[i], A[k], B[k]); this.t(A[i], B[k], B[i]); } else { this.t(A[i], A[k], B[i]); this.t(A[k], B[k], B[i]); } } } return this; }
  maille(m) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(this.U, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.C, 3)); g.setIndex(this.I); const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = true; return o; }
}
const rangs = (dy, dr) => hypot(dy / COUCHE, dr / FIL);                          // de combien de rangs on avance : une couche tous les 0,2 mm en montant, un fil tous les 0,45 mm à plat
const strie = (x, z, s = 1) => [(x - s * z) * Math.SQRT1_2, (x * s + z) * Math.SQRT1_2 / FIL];      // les lignes à 45° d'un dessus

/* ───────── les images : le relief des couches, les grains de la pierre ───────── */
function images(hasard) {
  const W = 512, H = 512, px = H / RANGS, r = hasard(41), bruit = (n, m) => { const t = Array.from({ length: n * m }, () => r() * 2 - 1); return (u, v) => { u = ((u % 1) + 1) % 1 * n; v = ((v % 1) + 1) % 1 * m; const i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j, f = (x) => x * x * (3 - 2 * x), q = (x, y) => t[(y % m) * n + x % n]; return mix(mix(q(i, j), q(i + 1, j), f(a)), mix(q(i, j + 1), q(i + 1, j + 1), f(a)), f(b)); }; };
  /* chaque couche dépasse un peu plus ou un peu moins que sa voisine : de loin, ces écarts se lisent encore, comme sur une vraie pièce */
  const dec = Array.from({ length: RANGS }, () => (r() * 2 - 1) * 0.30), tremble = bruit(14, RANGS), large = bruit(5, 9), haut = new Float32Array(W * H);
  for (let y = 0; y < H; y++) { const i = Math.floor(y / px), t = Math.abs(((y + 0.5) / px - i) * 2 - 1); for (let x = 0; x < W; x++) haut[y * W + x] = 1.75 * (sqrt(1 - 0.93 * t ** 5) - 1) + dec[i] + 0.20 * tremble(x / W, (i + 0.5) / RANGS) + 0.22 * large(x / W, y / H); }
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d'), d = g.createImageData(W, H), q = (x, y) => haut[((y + H) % H) * W + (x + W) % W];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const a = -(q(x + 1, y) - q(x - 1, y)) * 0.5 * 0.45, b = (q(x, y + 1) - q(x, y - 1)) * 0.5 * 0.85, l = hypot(a, b, 1), k = (y * W + x) * 4; d.data[k] = 127.5 * (a / l + 1); d.data[k + 1] = 127.5 * (b / l + 1); d.data[k + 2] = 127.5 * (1 / l + 1); d.data[k + 3] = 255; }
  g.putImageData(d, 0, 0); const relief = new THREE.CanvasTexture(cv); relief.wrapS = relief.wrapT = THREE.RepeatWrapping;
  /* le fil « effet pierre » : des grains sombres et clairs pris dans le plastique, étirés par la buse */
  const sillon = (g, w, hh) => { const d = g.getImageData(0, 0, w, hh), p = hh / RANGS; for (let y = 0; y < hh; y++) { const i = Math.floor(y / p), t = Math.abs(((y + 0.5) / p - i) * 2 - 1); for (let x = 0; x < w; x++) { const k = (y * w + x) * 4, f = (1 - 0.34 * t ** 6) * (1 + 0.05 * dec[i]); for (let c = 0; c < 3; c++) d.data[k + c] = min(255, d.data[k + c] * f); } } g.putImageData(d, 0, 0); };
  const c3 = document.createElement('canvas'); c3.width = c3.height = 512; { const g = c3.getContext('2d'); g.fillStyle = '#f4f4f4'; g.fillRect(0, 0, 512, 512); sillon(g, 512, 512); } const dore = new THREE.CanvasTexture(c3); dore.colorSpace = THREE.SRGBColorSpace; dore.wrapS = dore.wrapT = THREE.RepeatWrapping;
  const c2 = document.createElement('canvas'); c2.width = 1024; c2.height = 512; const p = c2.getContext('2d'); p.fillStyle = '#f3f1ec'; p.fillRect(0, 0, 1024, 512); const grain = (n, t, l0, l1) => { for (let i = 0; i < n; i++) { const x = r() * 1024, y = r() * 512, a = l0 + r() * (l1 - l0), b = a * (0.55 + 0.5 * r()) * 1.6, w = (r() - 0.5) * 0.5; p.fillStyle = t[Math.floor(r() * t.length)]; for (const X of [x - 1024, x, x + 1024]) for (const Y of [y - 512, y, y + 512]) { if (X < -20 || X > 1044 || Y < -20 || Y > 532) continue; p.beginPath(); p.ellipse(X, Y, a, b, w, 0, 7); p.fill(); } } };
  grain(900, ['rgba(120,108,92,.30)', 'rgba(150,140,126,.32)', 'rgba(255,255,255,.55)'], 1.2, 3.4); grain(300, ['rgba(70,62,54,.55)', 'rgba(96,84,70,.5)'], 1.0, 2.6); grain(70, ['rgba(48,42,38,.7)'], 1.6, 3.4); sillon(p, 1024, 512);
  const pierre = new THREE.CanvasTexture(c2); pierre.colorSpace = THREE.SRGBColorSpace; pierre.wrapS = pierre.wrapT = THREE.RepeatWrapping; return { relief, pierre, dore };
}

export async function objet(K) {
  const { hasard } = K, { relief, pierre, dore } = images(hasard);
  const mat = (o, genre) => { const m = new THREE.MeshPhysicalMaterial({ normalMap: relief, vertexColors: true, ...o }); m.userData.genre = genre; return m; };
  const mPierre = mat({ color: '#cabfad', roughness: 0.62, map: pierre }, 'mat'), mOr = mat({ color: '#ffffff', roughness: 0.36, map: dore }, 'plastique');
  const lin = (hexa) => new THREE.Color(hexa).toArray(), OR = lin('#cb9320'), PEINT = lin('#7a4a12');

  /* ───────── 1 · la plinthe : un octogone de 89 mm d'un plat à l'autre, ses huit angles arrondis (Rsocle) ───────── */
  const NC = 10, NF = 9, tourOcto = []; { let s = 0, av = null; for (let k = 0; k < 8; k++) { const d = (k + 0.5) * TAU / 8, b0 = d - TAU / 16, R0 = (M / 2 - RS) / cos(TAU / 16), suiv = (k + 1.5) * TAU / 8; for (let i = 0; i <= NC; i++) tourOcto.push({ o: [cos(d) * R0, sin(d) * R0], b: b0 + i / NC * TAU / 8 }); const a = [cos(d) * R0, sin(d) * R0], z = [cos(suiv) * R0, sin(suiv) * R0]; for (let i = 1; i < NF; i++) tourOcto.push({ o: [mix(a[0], z[0], i / NF), mix(a[1], z[1], i / NF)], b: d + TAU / 16 }); }
    for (const p of tourOcto) { const x = p.o[0] + cos(p.b) * RS, z = p.o[1] + sin(p.b) * RS; if (av) s += hypot(x - av[0], z - av[1]); p.s = s; av = [x, z]; } tourOcto.push({ ...tourOcto[0], b: tourOcto[0].b, s: s + hypot(tourOcto[0].o[0] + cos(tourOcto[0].b) * RS - av[0], tourOcto[0].o[1] + sin(tourOcto[0].b) * RS - av[1]) }); }
  const octo = (e, p) => [p.o[0] + cos(p.b) * (RS - e), p.o[1] + sin(p.b) * (RS - e)];      // le tour, rentré de e
  const moP = new Moule(), rang = (m, f) => tourOcto.map((p) => m.s(...f(p)));
  { const flanc = (e, y, a) => rang(moP, (p) => { const [x, z] = octo(e, p); return [[x, y, z], [cos(p.b) * cos(a), sin(a), sin(p.b) * cos(a)], p.s, y / COUCHE]; }), l = []; for (let i = 0; i <= 3; i++) { const a = -PI / 2 * (1 - i / 3); l.push(flanc(DOUX * (1 - cos(a)), -HS + DOUX * (1 + sin(a)), a)); } for (let i = 0; i <= 3; i++) { const a = i / 3 * PI / 2; l.push(flanc(DOUX * (1 - cos(a)), -DOUX * (1 - sin(a)), a)); } moP.coudre(l);
    for (const [y, n, s] of [[0, 1, 1], [-HS, -1, -1]]) { const N = [0, n, 0], bord = (e) => rang(moP, (p) => { const [x, z] = octo(e, p); return [[x, y, z], N, p.s, e / FIL]; }), plein = (f) => rang(moP, (p) => { const [x, z] = f(p); return [[x, y, z], N, ...strie(x, z, s)]; }), rond = (R) => (p) => { const [x, z] = octo(DOUX + 2 * FIL, p), a = Math.atan2(z, x); return [cos(a) * R, sin(a) * R]; }; moP.coudre([bord(DOUX), bord(DOUX + 2 * FIL)]).coudre([plein((p) => octo(DOUX + 2 * FIL, p)), plein((p) => { const a = octo(DOUX + 2 * FIL, p), b = rond(35.6)(p); return [mix(a[0], b[0], 0.5), mix(a[1], b[1], 0.5)]; }), plein(rond(35.6)), plein(rond(34.6)), plein(rond(20)), plein(() => [0, 0])]); } }
  const plinthe = moP.maille(mPierre);

  /* ───────── 2 · la moulure : le profil du TP (35 · 5 · quart de rond de 5 · 3 · quart de rond creux de 3 · 3), tourné autour de l'axe, puis creusé ───────── */
  const NA = 144, pose = new THREE.Quaternion().setFromEuler(new THREE.Euler(PI / 4, 0, Math.atan(Math.SQRT1_2), 'ZYX')), inverse = pose.clone().invert();
  const dist = (x, y, z) => { const v = new THREE.Vector3(x, y - YC, z).applyQuaternion(inverse), a = abs(v.x) - h, b = abs(v.y) - h, c = abs(v.z) - h; return hypot(max(a, 0), max(b, 0), max(c, 0)) + min(max(a, b, c), 0) - RD; }, vide = (x, y, z) => dist(x, y, z) - JEU;      // l'écart au dé ; au creux
  const chercher = (f, a, b) => { for (let i = 0; i < 44; i++) { const m = (a + b) / 2; if (f(m) < 0) a = m; else b = m; } return (a + b) / 2; }, bordDuCreux = (y) => Array.from({ length: NA }, (_, k) => { const a = k / NA * TAU; return chercher((r) => vide(cos(a) * r, y, sin(a) * r), 0, 22); }), fond = (x, z) => chercher((y) => -vide(x, y, z), H2 - PEN - 1, H2);
  let vv = 0, av = null; const moM = new Moule(), tourM = (f, m = moM) => Array.from({ length: NA + 1 }, (_, k) => { const j = k % NA, a = j / NA * TAU; return m.s(...f(a, j, k)); }), lathe = (r, y, nx, ny) => { if (av) vv += rangs(y - av[1], r - av[0]); av = [r, y]; const v = vv; return tourM((a, j, k) => [[cos(a) * r, y, sin(a) * r], [cos(a) * nx, ny, sin(a) * nx], k / NA * TAU * 30, v]); };
  { const Y = [0, 1, 0], coin = (r, y, n = 3) => Array.from({ length: n + 1 }, (_, i) => { const a = i / n * PI / 2; return lathe(r - DOUX + cos(a) * DOUX, y - DOUX + sin(a) * DOUX, cos(a), sin(a)); });
    moM.coudre([tourM(() => [[0, 0, 0], [0, -1, 0], 0, 0]), tourM((a) => [[cos(a) * 20, 0, sin(a) * 20], [0, -1, 0], ...strie(cos(a) * 20, sin(a) * 20)]), tourM((a) => [[cos(a) * 35, 0, sin(a) * 35], [0, -1, 0], ...strie(cos(a) * 35, sin(a) * 35)])]);      // dessous, contre la plinthe
    const bombe = [lathe(35, 0, 1, 0), lathe(35, 5, 1, 0)]; for (let i = 1; i <= 14; i++) { const a = i / 14 * PI / 2; bombe.push(lathe(30 + 5 * cos(a), 5 + 5 * sin(a), cos(a), sin(a))); } moM.coudre(bombe);
    moM.coudre([lathe(30, 10, 1, 0), lathe(30, 13 - DOUX, 1, 0)]); moM.coudre(coin(30, 13));
    const creux = []; for (let i = 0; i <= 12; i++) { const a = mix(-PI / 2, -PI, i / 12); creux.push(lathe(i ? 30 + 3 * cos(a) : 30 - DOUX, i ? 16 + 3 * sin(a) : 13, -cos(a), -sin(a))); } moM.coudre(creux);
    moM.coudre([lathe(27, 16, 1, 0), lathe(27, 19 - DOUX, 1, 0)]); moM.coudre(coin(27, 19));
    /* le dessus : le tour du bord, les lignes à 45°, le tour du creux ; puis l'empreinte, à la forme de la pointe, 0,25 mm plus large */
    const R1 = 27 - DOUX, bord = bordDuCreux(H2), bas = bordDuCreux(H2 - 0.14), an = (f, uv) => tourM((a, j, k) => { const r = f(j), x = cos(a) * r, z = sin(a) * r; return [[x, H2, z], Y, ...uv(x, z, r, k, j)]; }), cercle = (x, z, r, k) => [k / NA * TAU * 26, (R1 - r) / FIL], autour = (x, z, r, k, j) => [k / NA * TAU * 9, (r - bord[j]) / FIL];
    moM.coudre([an(() => R1, cercle), an(() => R1 - 2 * FIL, cercle)]); const q = (u) => (j) => mix(R1 - 2 * FIL, bord[j] + 0.12 + 2 * FIL, u); moM.coudre([0, 0.4, 0.75, 1].map((u) => an(q(u), (x, z) => strie(x, z)))); moM.coudre([an((j) => bord[j] + 0.12 + 2 * FIL, autour), an((j) => bord[j] + 0.12, autour)]);
    const pente = (x, y, z) => { const e = 1e-3; return [-(vide(x + e, y, z) - vide(x - e, y, z)), -(vide(x, y + e, z) - vide(x, y - e, z)), -(vide(x, y, z + e) - vide(x, y, z - e))]; }, levre = tourM((a, j, k) => { const r = bas[j], p = [cos(a) * r, H2 - 0.14, sin(a) * r], n = new THREE.Vector3(...pente(...p)).normalize(); n.y += 1; n.normalize(); return [p, n.toArray(), k / NA * TAU * 9, p[1] / COUCHE]; }); moM.coudre([an((j) => bord[j] + 0.12, autour), levre]);
    const puits = [], pr = Array.from({ length: NA }, (_, j) => [bas[j], H2 - 0.14, 0]); for (let i = 0; i <= 16; i++) { const u = 1 - i / 16, w = 1 - (1 - u) ** 1.25; puits.push(tourM((a, j, k) => { const r = bas[j] * w, x = cos(a) * r, z = sin(a) * r, y = i ? fond(x, z) : H2 - 0.14, p = [x, y, z], q = pr[j]; q[2] += rangs(y - q[1], r - q[0]); q[0] = r; q[1] = y; return [p, pente(...p), k / NA * TAU * 7, q[2]]; })); } moM.coudre(puits); }
  const moulure = moM.maille(mPierre);

  /* ───────── 3 · le dé de 55 mm : ses faces (trois cases sur trois), ses douze arêtes, ses huit coins, ses vingt et un points creusés ───────── */
  const moD = new Moule(new THREE.Matrix4().compose(new THREE.Vector3(0, YC, 0), pose, new THREE.Vector3(1, 1, 1))), NB = 8, NE = 8;
  const tourDe = (x, z) => { const qx = min(h, max(-h, x)), qz = min(h, max(-h, z)), dx = x - qx, dz = z - qz, c = PI / 2 * RD + 2 * h, sx = x >= 0 ? 1 : -1, sz = z >= 0 ? 1 : -1; if (abs(dx) > 1e-9 && abs(dz) > 1e-9) { const f = Math.atan2(abs(dz), abs(dx)) * RD; return sx > 0 ? (sz > 0 ? h + f : 4 * c - h - f) : (sz > 0 ? 2 * c - h - f : 2 * c + h + f); } if (abs(dx) >= abs(dz)) return sx > 0 ? z : 2 * c - z; return sz > 0 ? c - x : 3 * c + x; };      // le long d'une couche, tout autour du dé (elles sont perpendiculaires à l'axe 1 – 6, qui est y)
  const vDe = (y) => { const e = min(1, (abs(y) - h) / RD); if (e <= 0) return y / COUCHE; const f = Math.asin(e); let v = h / COUCHE; for (let i = 0; i < 24; i++) { const a = (i + 0.5) / 24 * f; v += rangs(RD * cos(a), RD * sin(a)) * f / 24; } return y > 0 ? v : -v; };
  const couche = (p) => [tourDe(p[0], p[2]), vDe(p[1])], POINTS = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [-1, 1], [1, -1], [1, 1]], 5: [[-1, -1], [-1, 1], [1, -1], [1, 1], [0, 0]], 6: [[-1, -1], [-1, 0], [-1, 1], [1, -1], [1, 0], [1, 1]] };
  const bords = [-h, -G / 2, G / 2, h], FACES = [[1, [0, 1, 0], [1, 0, 0], [0, 0, -1]], [6, [0, -1, 0], [1, 0, 0], [0, 0, 1]], [4, [0, 0, 1], [1, 0, 0], [0, 1, 0]], [3, [0, 0, -1], [-1, 0, 0], [0, 1, 0]], [2, [1, 0, 0], [0, 0, -1], [0, 1, 0]], [5, [-1, 0, 0], [0, 0, 1], [0, 1, 0]]];
  const PAS = []; for (let c = 0; c < 3; c++) for (let i = c ? 1 : 0; i <= NB; i++) PAS.push(i === NB ? bords[c + 1] : mix(bords[c], bords[c + 1], i / NB));
  for (const [num, n, u, v] of FACES) { const sur = (a, b, e = 0) => [0, 1, 2].map((k) => n[k] * (C / 2 + e) + u[k] * a + v[k] * b), plat = abs(n[1]) > 0.5, dir = (a, b, c) => [0, 1, 2].map((k) => n[k] * c + u[k] * a + v[k] * b);
    const uvFace = (a, b) => { const p = sur(a, b); return plat ? strie(p[0], p[2], n[1]) : couche(p); };
    for (let ci = 0; ci < 3; ci++) for (let cj = 0; cj < 3; cj++) { const x0 = bords[ci], x1 = bords[ci + 1], y0 = bords[cj], y1 = bords[cj + 1], cx = (ci - 1) * G, cy = (cj - 1) * G, trou = POINTS[num].some(([a, b]) => a === ci - 1 && b === cj - 1), nb = NB * 4, contour = Array.from({ length: nb }, (_, i) => { const c = Math.floor(i / NB), t = (i % NB) / NB; return [[mix(x0, x1, t), y0], [x1, mix(y0, y1, t)], [mix(x1, x0, t), y1], [x0, mix(y1, y0, t)]][c]; });
      /* le contour d'une case prend exactement les mêmes places que ses voisines */
      const net = (q, l) => { let m = l[0]; for (const e of l) if (abs(e - q) < abs(m - q)) m = e; return abs(m - q) < 1e-6 ? m : q; }; contour.forEach((p) => { p[0] = net(p[0], PAS); p[1] = net(p[1], PAS); });
      const ang = (i) => Math.atan2(contour[i][1] - cy, contour[i][0] - cx), RB = DP / 2 + 0.2;
      const poser = (a, b) => moD.s(sur(a, b), n, ...uvFace(a, b), OR);
      if (!trou) { const gros = contour.map((p) => poser(...p)), dedans = contour.map((p) => poser(mix(cx, p[0], 0.5), mix(cy, p[1], 0.5))), c = contour.map(() => poser((x0 + x1) / 2, (y0 + y1) / 2)); moD.coudre([gros, dedans, c], true); continue; }
      /* le tour d'un point : sur le dessus (1) et le dessous (6), la buse en fait deux tours */
      const cour = contour.map((p) => poser(...p)), milieu = contour.map((p, i) => { const a = ang(i), r = RB + (plat ? 2 * FIL : 0.9); return poser(cx + cos(a) * r, cy + sin(a) * r); }); moD.coudre([cour, milieu], true);
      const anneau = (r, e, nn, coul, uv) => Array.from({ length: nb + 1 }, (_, i) => { const a = ang(i % nb), tour = i === nb ? ang(0) + TAU : a < ang(0) - 1e-9 ? a + TAU : a, p = sur(cx + cos(a) * r, cy + sin(a) * r, e), N = dir(cos(a) * nn[0], sin(a) * nn[0], nn[1]); return moD.s(p, N, ...(uv ? uv(tour, r, e) : couche(p)), coul); });
      const rond = (t, r) => [t * 4, (r - DP / 2) / FIL], cuvette = plat ? (t, r) => { const f = Math.asin(min(1, r / RC)); let v = 0; for (let i = 0; i < 16; i++) { const a = (i + 0.5) / 16 * f; v += rangs(RC * sin(a), RC * cos(a)) * f / 16; } return [t * 3, v]; } : null;
      moD.coudre([anneau(RB + (plat ? 2 * FIL : 0.9), 0, [0, 1], OR, plat ? rond : null), anneau(RB, 0, [0, 1], OR, plat ? rond : null)]);
      const th = Math.asin(DP / 2 / RC), aTh = (t) => [RC * sin(t), RC - PP - RC * cos(t)], t1 = th * 0.965, [r1, e1] = aTh(t1); moD.coudre([anneau(RB, 0, [0, 1], OR, plat ? rond : null), anneau(DP / 2 + 0.03, -0.04, [-0.36, 0.93], OR, cuvette), anneau(r1, e1, [-sin(t1), cos(t1)], OR, cuvette)]);      // l'arête du point, adoucie
      const bol = []; for (let i = 0; i <= 7; i++) { const t = t1 * (1 - i / 7), [r, e] = aTh(t); bol.push(anneau(r, e, [-sin(t), cos(t)], PEINT, cuvette)); } moD.coudre(bol); }
  }
  /* les douze arêtes (un quart de cylindre entre deux faces) et les huit coins (un huitième de sphère) */
  const arc = Array.from({ length: NE + 1 }, (_, i) => [cos(i / NE * PI / 2) + 0, sin(i / NE * PI / 2) + 0].map((q) => (abs(q) < 1e-12 ? 0 : q)));
  for (const [i, j, k] of [[0, 1, 2], [1, 2, 0], [2, 0, 1]]) for (const s of [-1, 1]) for (const t of [-1, 1]) moD.coudre(arc.map(([a, b]) => PAS.map((q) => { const p = [0, 0, 0], n = [0, 0, 0]; p[i] = s * (h + RD * a); p[j] = t * (h + RD * b); p[k] = q; n[i] = s * a; n[j] = t * b; return moD.s(p, n, ...couche(p), OR); })));
  for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [-1, 1]) moD.coudre(arc.map(([ct, st]) => arc.map(([cf, sf]) => { const n = [sx * st * cf, sy * ct, sz * st * sf], p = [sx * (h + RD * (st * cf)), sy * (h + RD * ct), sz * (h + RD * (st * sf))]; return moD.s(p, n, ...(st < 1e-9 ? [tourDe(sx * (h + 1e-3 * cf + 1e-6), sz * (h + 1e-3 * sf + 1e-6)), vDe(p[1])] : couche(p)), OR); })));
  const de = moD.maille(mOr);

  const g = new THREE.Group(); g.add(plinthe, moulure, de); g.updateMatrixWorld(true); const surDe = (x, y, z) => new THREE.Vector3(x, y, z).applyQuaternion(pose).add(new THREE.Vector3(0, YC, 0)).multiplyScalar(0.001).toArray(), mm = (...p) => p.map((q) => q / 1000);
  return {
    pieces: { plinthe, moulure, de },
    /* le numéro se pose en haut à droite de son point : chacun reste sur sa pièce, et le 3 ne cache pas le point de la face 1, même au téléphone */
    reperes: { plinthe: mm(33, -12, 29.9), moulure: mm(0, 3.2, 35), de: surDe(-24, 24.5, 24) },
    decor: null, direction: [0.62, 0.5, 1], sol: -HS / 1000, echelle: 0.1, coupe: [0, 0, 1], cuisson: { finesse: 0.07 },
    vues: { plinthe: { de: [0.35, 0.34, 1], k: 0.86, vers: mm(0, 5, 0) }, moulure: { de: [0.30, 0.46, 1], k: 0.95, vers: mm(0, 13, 0) }, de: { de: [0.62, 0.30, 1], k: 0.72, vers: mm(0, 60, 0) } },
  };
}
