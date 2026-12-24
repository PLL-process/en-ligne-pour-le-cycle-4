/* Le jardin arrosé automatiquement (4e_C9.1) : la terre sèche (1) → la sonde (2) → la carte (6) → le relais (7) → la pompe (4) dans le
   réservoir (3) → le tuyau (5) → la terre (1), puis la lame du relais se relève : la boucle est bouclée.
   Tant que le circuit est ouvert, aucune perle orange : le fil est éclairé, rien n'avance. Au contact, tout part ensemble, pompe comprise.
   Le relais est celui de la page (`relais-anime`) : une bobine, une lame tenue par un ressort, un contact. Modèle simplifié, dessiné.
   Aucun nombre (les seuils se travaillent plus loin), et aucun des mots que l'activité 1 demande : « mesures », « ordre », « énergie
   électrique », « énergie cinétique », ni les verbes des blocs. */
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export function construire(K) {
  const { THREE, S, T, C, W, H, mat, disque, tour, courbe, extrude, pose, groupe, ecran, halo, va, pendant, mix, lisse, borne, camera, voile, briller, hasard, vers2D,
      habillage } = K, sc = S.sc, g = K.E.g;
  const V3 = (...a) => new THREE.Vector3(...a), coul = (c) => new THREE.Color(c), PI = Math.PI;
  /* une même couleur = une même matière : les petites pièces immobiles se fondent ensuite en une seule (le rendu va plus vite) */
  const garde = (f) => { const m = {}; return (...a) => m[a.join()] || (m[a.join()] = f(...a)); }, P = garde(mat.plastique), mate = garde(mat.mat), metal = garde(mat.metal),
      peint = garde(mat.peint);
  const fondre = (G) => { G.updateMatrixWorld(true); const inv = G.matrixWorld.clone().invert(), par = new Map();
      G.traverse((m) => { if (!m.isMesh || m.isInstancedMesh || m.material.transparent || m.geometry.morphAttributes.position) return; const k = m.material.uuid + m.castShadow;
      if (!par.has(k)) par.set(k, []); par.get(k).push(m); });
    par.forEach((l) => { if (l.length < 2) return; const geo = mergeGeometries(l.map((m) => { const q = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone();
        Object.keys(q.attributes).forEach((a) => { if (!['position', 'normal', 'uv'].includes(a)) q.deleteAttribute(a); }); q.applyMatrix4(inv.clone().multiply(m.matrixWorld));
        return q; })), o = new THREE.Mesh(geo, l[0].material); o.castShadow = l[0].castShadow; o.receiveShadow = true; l.forEach((m) => m.removeFromParent()); G.add(o); });
        return G; };
  /* les formes du kit, avec moins de facettes : le jardin a beaucoup de petites pièces */
  const maille = (geo, m) => { const o = new THREE.Mesh(geo, m); o.castShadow = !m.transparent; o.receiveShadow = true; return o; };
  const boite = (w, h, d, m, r = 0.03, s = 2) => maille(new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), m),
      cyl = (r, h, m, r2 = r, n = 24) => maille(new THREE.CylinderGeometry(r2, r, h, n), m), sphere = (r, m, n = 18) => maille(new THREE.SphereGeometry(r, n, n / 2), m);
  const tore = (R, r, m) => maille(new THREE.TorusGeometry(R, r, 8, 36), m), tube = (pts, r, m, tension = 0.4, n = 44) => maille(new THREE.TubeGeometry(courbe(pts, tension), n, r, 8), m);
  const mVis = metal('#aab4c5', 0.35), mFente = mate('#39435a'), vis = (r) => groupe(cyl(r, r * 0.7, mVis, r, 14),
      pose(new THREE.Mesh(new THREE.BoxGeometry(r * 1.5, r * 0.2, r * 0.3), mFente), 0, r * 0.32, 0));
  /** du plastique clair : presque invisible de face, marqué sur ses bords (cuve, tuyau, boîtier du relais) */
  const clair = (c, centre, bord, p = 2) => { const m = new THREE.MeshStandardMaterial({ color: c, transparent: true, depthWrite: false, roughness: 0.03, envMapIntensity: 0.5 }),
      f = (x) => x.toFixed(3); m.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>',
      `diffuseColor.a *= mix(${f(centre)}, ${f(bord)}, pow(1.0 - abs(dot(normalize(normal), normalize(vViewPosition))), ${f(p)}));\n#include <opaque_fragment>`); };
      m.customProgramCacheKey = () => `clair ${centre} ${bord} ${p}`; m.userData.genre = 'coque'; return m; };
  /** de la vraie eau ; `teinte` : la part de bleu qu'on lui laisse, pour la reconnaître dans un tuyau */
  const eau = (c = '#7cc2ff', teinte = 0.3, o = 0.7) => { const m = mat.eau(o); m.color.set(c); m.userData.reglage = { teinte }; return m; };

  /* ── les moments : début et fin des phrases, et les mots sur lesquels un geste tombe ── */
  const [p0, p1, p2, p3, p4, p5, p6] = T, mot = (p, f) => p.a + (p.b - p.a) * f;
  const SIGNAL = p3.a + 0.15, AIMANT = mot(p3, 0.45), TIRE = mot(p3, 0.76), CLAC = p4.a + 0.14, FIL = mot(p4, 0.58), MARCHE = CLAC + 0.06, MONTE = mot(p4, 0.7), SORT = mot(p5, 0.75), ASSEZ = p6.a + 0.2,
      LEVE = mot(p6, 0.38), ARRET = LEVE + 0.75;

  /* ── les lieux ── */
  const BX = -1.9, LX = 4.0, LZ = 2.5, SOL = 1.02, ZC = 0.42;                           // le bac ; dessus de la terre ; plan de la coupe (celui de la sonde)
  const XG = BX - LX / 2 + 0.13, XD = BX + LX / 2 - 0.13, ZA = -LZ / 2 + 0.13, ZV = LZ / 2 - 0.13;
  const PIEDS = [-3.2, -1.95, -0.7], ZP = -0.55, SX = -1.33, RY = 1.95, RZ = 0.02;       // les plantes, la sonde, la rampe d'arrosage
  const B = V3(1.36, 3.02, 0), Q = V3(3.98, 0, 0);                                      // le coffret, la cuve

  const fixe = new THREE.Group(); sc.add(fixe);

  /* ── la terre : un relief, et trois nappes dont la couleur suit l'eau, sommet par sommet ── */
  const al = (i, j) => { const s = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return s - Math.floor(s); };
  const br = (x, z) => { const i = Math.floor(x), j = Math.floor(z), u = lisse(x - i), v = lisse(z - j);
      return mix(mix(al(i, j), al(i + 1, j), u), mix(al(i, j + 1), al(i + 1, j + 1), u), v); };
  const haut = (x, z) => SOL + 0.10 * (br(x * 2.1, z * 2.1) - 0.5) + 0.07 * (br(x * 6.3 + 9, z * 6.3) - 0.5) + 0.04 * (br(x * 15, z * 15 + 4) - 0.5) + PIEDS.reduce((s,
      p) => s + 0.07 * Math.exp(-((x - p) ** 2 + (z - ZP) ** 2) / 0.06), 0);
  const SEC = coul('#ecc79b'), MOUILLE = coul('#623d24'), nappes = [], dSurf = (p) => Math.min(...PIEDS.map((x) => Math.hypot(p[0] - x, p[2] - RZ))),
      dCoupe = (p) => Math.min(...PIEDS.map((x) => Math.hypot(p[0] - x, ZC - RZ, (SOL - p[1]) * 1.1)));
  const texTerre = (() => { const c = document.createElement('canvas'), n = 512; c.width = c.height = n; const x = c.getContext('2d'), r = hasard(77); x.fillStyle = '#c4c4c4';
      x.fillRect(0, 0, n, n); [[170, 14, 34, 0.12], [900, 3, 8, 0.2],
      [5200, 0.7, 2.4, 0.42]].forEach(([k, a, b, o]) => { for (let i = 0; i < k; i++) { const v = 90 + r() * 165; x.fillStyle = `rgba(${v},${v},${v},${o})`; x.beginPath();
      x.arc(r() * n, r() * n, a + r() * (b - a), 0, 7); x.fill(); } }); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t;
      })();
  const mTerre = new THREE.MeshStandardMaterial({ map: texTerre, bumpMap: texTerre, bumpScale: 2.2, roughness: 1, vertexColors: true, envMapIntensity: 0.6 }); mTerre.userData = { genre: 'terre', reglage: { photo: 'sandstone_cracks_2k_jpg', pas: 5 } };
  /* les craquelures : des cellules (la plus proche graine contre la suivante), en brun transparent */
  const mFentes = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 300;
      const x = c.getContext('2d'), d = x.createImageData(512, 300), r = hasard(11), G = Array.from({ length: 74 }, () => [r() * 512, r() * 300]);
    for (let j = 0; j < 300; j++) for (let i = 0; i < 512; i++) { const X = i + 18 * (br(i / 13, j / 13) - 0.5), Y = j + 18 * (br(i / 13 + 40, j / 13) - 0.5); let a = 1e9, b = 1e9;
        for (const s of G) { const q = (s[0] - X) ** 2 + (s[1] - Y) ** 2; if (q < a) { b = a; a = q; } else if (q < b) b = q; } const e = Math.sqrt(b) - Math.sqrt(a),
        k = (j * 512 + i) * 4; d.data[k] = 74; d.data[k + 1] = 46; d.data[k + 2] = 24; d.data[k + 3] = 235 * borne(1.2 - e / 3); }
    x.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
        return new THREE.MeshStandardMaterial({ map: t, transparent: true, depthWrite: false, vertexColors: true, roughness: 1, polygonOffset: true, polygonOffsetFactor: -2,
        polygonOffsetUnits: -2 }); })();
  const nappe = (nx, nz, pt, m, dist, { fond = null, normale = null } = {}) => { const geo = new THREE.BufferGeometry(), A = [], U = [], I = [], N = [], D = [], F = [], al4 = m === mFentes;
    for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) { const p = pt(i / nx, j / nz); A.push(...p);
        U.push(...(al4 ? [(p[0] - XG) / (XD - XG), (ZV - p[2]) / (ZV - ZA)] : [p[0] / 1.7, (p[1] - p[2]) / 1.7])); N.push(...(normale ? normale(p) : [0, 0, 1]));
        D.push(dist(p) + 0.2 * (br(p[0] * 3 + 5, (p[1] + p[2]) * 3) - 0.5)); F.push(fond ? fond(p) : 1, br(p[0] * 1.7 + 30, (p[1] + p[2]) * 1.7)); }
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i, c = a + nx + 1; I.push(a, c, a + 1, a + 1, c, c + 1); }
    geo.setAttribute('position', new THREE.Float32BufferAttribute(A, 3)); geo.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3));
        geo.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); geo.setIndex(I); const n = D.length, k = al4 ? 4 : 3;
        geo.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(n * k), k)); const o = maille(geo, m); nappes.push({ c: geo.attributes.color, D, F, n, al4 });
        return o; };
  const nSurf = (p) => { const e = 0.03; return V3(haut(p[0] - e, p[2]) - haut(p[0] + e, p[2]), 2 * e, haut(p[0], p[2] - e) - haut(p[0], p[2] + e)).normalize().toArray(); };
  const surface = (z0, z1, nz) => { const pt = (dy) => (u, v) => { const x = mix(XG, XD, u), z = mix(z0, z1, v); return [x, haut(x, z) + dy, z]; };
      return groupe(nappe(96, nz, pt(0), mTerre, dSurf, { normale: nSurf }), nappe(96, nz, pt(0.004), mFentes, dSurf, { normale: nSurf })); };
  const terreArr = surface(ZA, ZC, 36), terreAv = surface(ZC, ZV, 16),
      coupe = nappe(104, 28, (u, v) => { const x = mix(XG, XD, u); return [x, mix(haut(x, ZC), 0.04, v), ZC]; }, mTerre, dCoupe,
      { fond: (p) => mix(1, 0.72, borne((SOL - p[1]) / 0.95)) });
  /* mottes, cailloux et racines */
  const mottes = (n, z0, z1, s) => { const r = hasard(s), m = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0),
      Object.assign(new THREE.MeshStandardMaterial({ roughness: 1, flatShading: true }), { userData: { genre: 'terre', reglage: { photo: 'sandstone_cracks_2k_jpg', pas: 3 } } }), n), M = new THREE.Matrix4(), D = [], F = [];
      for (let i = 0; i < n; i++) { const x = mix(XG + 0.05, XD - 0.05, r()), z = mix(z0 + 0.03, z1 - 0.03, r()), e = 0.016 + 0.034 * r() * r();
      M.compose(V3(x, haut(x, z) + e * 0.35, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(r() * 3, r() * 3, r() * 3)),
      V3(e * (1 + r() * 0.6), e * (0.7 + r() * 0.4), e)); m.setMatrixAt(i, M); m.setColorAt(i, SEC); D.push(dSurf([x, 0, z])); F.push(0.6 + 0.2 * r(), r());
      } m.castShadow = m.receiveShadow = true; nappes.push({ m, D, F, n }); return m; };
  terreArr.add(mottes(170, ZA, ZC, 3)); terreAv.add(mottes(70, ZC, ZV, 4)); sc.add(terreArr, terreAv, coupe);
  { const r = hasard(21), mc = [mate('#a9b0bd'), mate('#bda98a'), mate('#8c94a4')];
      for (let i = 0; i < 24; i++) { const x = mix(XG + 0.15, XD - 0.15, r()), y = mix(0.12, 0.76, r()), e = 0.016 + 0.026 * r(), o = sphere(e, mc[i % 3], 12);
      o.scale.set(1.35, 1, 0.6); o.position.set(x, y, ZC); o.rotation.z = r() * 3; if (Math.abs(x - SX) > 0.36) fixe.add(o); } }
  { const r = hasard(31), l = []; PIEDS.forEach((px) => { for (let i = 0; i < 9;
      i++) { const s = (i - 4) / 4, L = 0.4 + 0.32 * r(), y = haut(px, ZC) - 0.05, q = [[px + s * 0.04, y, ZC - 0.012]];
      for (let k = 1; k <= 4; k++) q.push([px + s * (0.03 + 0.11 * k) + 0.05 * (r() - 0.5), y - L * k / 4 * (1 - 0.4 * Math.abs(s)), ZC + 0.004]);
      l.push(new THREE.TubeGeometry(courbe(q), 14, 0.013 - 0.005 * Math.abs(s), 5)); } }); sc.add(maille(mergeGeometries(l), mate('#f3e4c6', 0.8))); }
  const mouiller = (sec, R) => { const q = new THREE.Color(); nappes.forEach(({ c, m, D, F, n, al4 }) => {
      for (let i = 0; i < n; i++) { const h = Math.max(0.95 * (1 - lisse(borne(sec * 1.5 - 0.5 * F[2 * i + 1]))), lisse(borne((R - D[i]) / 0.34 + 0.5)));
      if (al4) { c.setXYZW(i, 1, 1, 1, borne(1 - h * 2.2)); continue; } q.copy(SEC).lerp(MOUILLE, h).multiplyScalar(F[2 * i]); if (m) m.setColorAt(i, q);
      else c.setXYZ(i, q.r, q.g, q.b); } if (m) m.instanceColor.needsUpdate = true; else c.needsUpdate = true; }); };

  /* ── le bac en planches ── */
  const bois = [mat.bois('#e6b678'), mat.bois('#d9a463'), mat.bois('#c98f50')], pl = (w, h, d, i) => boite(w, h, d, bois[i % 3], 0.025), facade = new THREE.Group(), bac = new THREE.Group();
  [0.3, 0.85].forEach((y, i) => { facade.add(pose(pl(LX - 0.2, 0.52, 0.12, i), BX, y, LZ / 2 - 0.06));
      bac.add(pose(pl(LX - 0.2, 0.52, 0.12, i + 1), BX, y, -LZ / 2 + 0.06), pose(pl(0.12, 0.52, LZ - 0.2, i + 1), BX - LX / 2 + 0.06, y, 0),
      pose(pl(0.12, 0.52, LZ - 0.2, i), BX + LX / 2 - 0.06, y, 0));
    [-1, 1].forEach((s) => [-0.14, 0.14].forEach((dy) => { facade.add(pose(vis(0.045), BX + s * (LX / 2 - 0.28), y + dy, LZ / 2 + 0.005, PI / 2, 0, 0));
        bac.add(pose(vis(0.045), BX + s * LX / 2 + s * 0.005, y + dy, LZ / 2 - 0.3, 0, 0, -s * PI / 2)); })); });
  [-1, 1].forEach((s) => [-1, 1].forEach((q) => bac.add(pose(pl(0.2, 1.22, 0.2, 2), BX + s * (LX / 2 - 0.1), 0.61, q * (LZ / 2 - 0.1))))); sc.add(fondre(bac), fondre(facade));

  /* ── les plantes : une tige articulée, et des feuilles qui ont deux formes (ferme, fanée) ── */
  const VERT = coul('#5fc952'), FANE = coul('#bfae5a'), mF = new THREE.MeshStandardMaterial({
      color: VERT, roughness: 0.6, side: THREE.DoubleSide, vertexColors: true, envMapIntensity: 0.8, userData: { genre: 'feuille' } }), mTige = mate('#5fae4a', 0.7);
  const feuilleGeo = (f) => { const l = [], N = 14, ax = []; let x = 0, y = 0;
      for (let i = 0; i <= N; i++) { const a = mix(0.72, -0.3, i / N) - f * (0.5 + 1.0 * i / N); ax.push([x, y, a]); x += Math.cos(a) / N; y += Math.sin(a) / N; }
    const teinte = (geo, k) => { const n = geo.attributes.position.count, c = new Float32Array(n * 3);
        for (let i = 0; i < n; i++) { const q = typeof k === 'number' ? k : k[i]; c.set([q, q, q], i * 3); } geo.setAttribute('color', new THREE.BufferAttribute(c, 3)); return geo;
        };
    l.push(teinte(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ax.map((p) => V3(p[0], p[1], 0))), 10, 0.017, 5), 0.95));
    [[0.46, 1, 0.46], [0.46, -1, 0.46], [0.74, 1, 0.44], [0.74, -1, 0.44],
        [1, 0, 0.54]].forEach(([u, s, L]) => { const [bx, by, a] = ax[Math.round(u * N)], t = V3(Math.cos(a), Math.sin(a), 0), nn = V3(-Math.sin(a), Math.cos(a), 0),
        ph = s ? 1.0 : 0, d = t.clone().multiplyScalar(Math.cos(ph)).addScaledVector(V3(0, 0, 1), s * Math.sin(ph)).addScaledVector(V3(0, 1, 0), -0.75 * f).normalize(),
        up = nn.clone().addScaledVector(d, -nn.dot(d)).normalize(), w = V3().crossVectors(d, up), pli = mix(0.22, 0.95, f), A = [], I = [], U = [], c = [], nu = 7;
      for (let i = 0; i <= nu; i++) for (let j = -2; j <= 2; j++) { const q = i / nu, v = j / 2, la = 0.5 * L * 0.7 * Math.pow(Math.sin(PI * Math.pow(q, 0.68)), 0.85),
          p = V3(bx, by, 0).addScaledVector(d, L * q).addScaledVector(w, v * la * Math.cos(pli)).addScaledVector(up, Math.abs(v) * la * Math.sin(pli)).addScaledVector(V3(0, 1, 0),
          -(0.16 + 0.4 * f) * L * q * q); A.push(p.x, p.y, p.z); U.push(q, v); c.push(j ? 0.8 + 0.12 * (i % 2) : 1.12); }
      for (let i = 0; i < nu; i++) for (let j = 0; j < 4; j++) { const e = i * 5 + j; I.push(e, e + 1, e + 5, e + 1, e + 6, e + 5); } const geo = new THREE.BufferGeometry();
          geo.setAttribute('position', new THREE.Float32BufferAttribute(A, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); geo.setIndex(I);
          geo.computeVertexNormals(); l.push(teinte(geo, c)); });
    return mergeGeometries(l); };
  const gF = feuilleGeo(0), gFane = feuilleGeo(1); gF.morphAttributes.position = [gFane.attributes.position]; gF.morphAttributes.normal = [gFane.attributes.normal];
  const rouge = peint('#ff4433', 0.3), orangeF = peint('#ff8a2e', 0.3), calice = mate('#3f8f3a', 0.7);
  const plante = (x, h, sens, s, cap) => { const r = hasard(s), o = new THREE.Group(), nds = [], fs = [], n = 6, l = h / n; let par = o; o.position.set(x, haut(x, ZP) - 0.04, ZP);
    for (let i = 0; i < n; i++) { const q = new THREE.Group(), e = 0.055 - i * 0.0065; q.position.y = i ? l : 0; q.add(pose(cyl(e, l * 1.05, mTige, e - 0.0065, 9), 0, l / 2, 0));
        par.add(q); par = q; nds.push(q);
      if (i) [0, 1].forEach((k) => { const f = maille(gF, mF); f.position.y = l * (0.7 + 0.25 * k); f.rotation.y = cap + i * 2.1 + k * 2.9 + r() * 0.5;
          f.scale.setScalar((0.98 - i * 0.085) * (0.92 + 0.22 * r())); q.add(f); fs.push({ f, d: r() }); });
      if (i >= 1 && i <= 3) { const a = i * 2.4 + s, px = Math.cos(a) * 0.2, pz = Math.abs(Math.sin(a)) * 0.16 + 0.1,
          t = groupe(sphere(0.115 + 0.02 * r(), i === 3 ? orangeF : rouge, 22), pose(cyl(0.07, 0.016, calice, 0.02, 6), 0, 0.118, 0)); t.position.set(px, l * 0.3, pz);
          q.add(t, tube([[0, l * 0.8, 0], [px * 0.6, l * 0.78, pz * 0.6], [px, l * 0.3 + 0.115, pz]], 0.013, mTige, 0.4, 10)); } }
    const bout = maille(gF, mF); bout.position.y = l; bout.rotation.set(0, s, 0.7); bout.scale.setScalar(0.5); par.add(bout); fs.push({ f: bout, d: 0.5 });
    o.maj = (t, f) => { nds.forEach((q, i) => { q.rotation.z = sens * f * [0.03, 0.08, 0.17, 0.26, 0.33, 0.38][i] + 0.012 * Math.sin(t * 1.5 + s + i * 0.5);
        q.rotation.x = f * 0.07 + 0.008 * Math.sin(t * 1.1 + s * 2 + i); });
        fs.forEach(({ f: m, d }) => { m.morphTargetInfluences[0] = borne(f * (0.85 + 0.3 * d) + 0.025 * Math.sin(t * 2 + d * 9)); }); }; return o; };
  const plantes = [plante(PIEDS[0], 1.72, -1, 1, 0), plante(PIEDS[1], 1.95, 1, 2, -1.2), plante(PIEDS[2], 1.8, -1, 3, 0.7)]; sc.add(...plantes);

  /* ── la sonde (2) : deux tiges de métal dans la terre, une tête et son fil ── */
  const sonde = new THREE.Group(), tiges = new THREE.Group(), mTiges = metal('#eef2f8', 0.24); sonde.position.set(SX, 0, ZC + 0.03);
  [-1, 1].forEach((s) => tiges.add(pose(tour([[0, 0], [0.018, 0.035], [0.047, 0.15], [0.047, 0.72], [0.066, 0.722], [0.066, 0.78], [0, 0.78]], mTiges, 20), s * 0.14, 0.34, 0)));
  const goutte = (() => { const l = [[0, 0.165]]; for (let i = 0; i <= 28; i++) { const a = mix(0.62, PI * 2 - 0.62, i / 28);
      l.push([-Math.sin(a) * 0.108, Math.cos(a) * 0.108 - 0.03]); } const o = groupe(extrude(l, 0.014, P('#1794ff', 0.25), 0.006));
      const e = sphere(0.02, mate('#ffffff', 0.4), 12); e.scale.set(0.8, 1.7, 0.35); o.add(pose(e, -0.052, -0.055, 0.022, 0, 0, 0.5)); return o; })();
  sonde.add(tiges, pose(boite(0.54, 0.13, 0.26, P('#19b37d', 0.4), 0.04), 0, 1.16, 0), pose(boite(0.52, 0.48, 0.22, P('#f4f8ff', 0.35), 0.07), 0, 1.45, 0),
      pose(goutte, -0.03, 1.43, 0.104), pose(sphere(0.03, mat.lueur('#61dafb', 1.6), 14), 0.19, 1.6, 0.108), pose(cyl(0.065, 0.12, P('#2a3448')), 0, 1.73, 0));
      sc.add(fondre(sonde));

  /* ── le coffret : fond clair, cadre arrondi, couvercle transparent, sur son poteau ── */
  const coffret = new THREE.Group(); coffret.position.copy(B); sc.add(coffret);
  const rr = (w, h, r, n = 8) => { const l = []; [[1, 1, 0], [-1, 1, 1], [-1, -1, 2],
      [1, -1, 3]].forEach(([sx, sy, q]) => { for (let i = 0; i <= n; i++) { const a = (q + i / n) * PI / 2;
      l.push([sx * (w / 2 - r) + Math.cos(a) * r, sy * (h / 2 - r) + Math.sin(a) * r]); } }); return l; };
  const couvercle = groupe(pose(boite(2.28, 1.98, 0.035, mat.verre('#e6f3ff', 0.06), 0.015), 0, 0, 0.285));
      [-1, 1].forEach((s) => [-1, 1].forEach((q) => couvercle.add(pose(vis(0.05), s * 1.04, q * 0.89, 0.31, PI / 2, 0, 0.6)))); fondre(couvercle);
  const fixeC = new THREE.Group(); coffret.add(fixeC, couvercle);
  fixeC.add(pose(extrude(rr(2.34, 2.04, 0.16), 0.5, mate('#c3cee0', 0.55), 0.02, [rr(2.14, 1.84, 0.1)]), 0, 0, -0.24), pose(boite(2.2, 1.9, 0.06, mate('#edf2fa', 0.7), 0.02), 0, 0, -0.23));
  const presse = (x, y, rz) => pose(groupe(cyl(0.085, 0.09, P('#2a3448'), 0.085, 6), pose(cyl(0.065, 0.1, P('#3a465f')), 0, 0.08, 0)), x, y, 0, 0, 0, rz);
      fixeC.add(presse(-0.62, -1.05, PI), presse(1.2, -0.72, -PI / 2));
  fixe.add(pose(boite(0.26, 4.02, 0.26, bois[2], 0.03), B.x, 2.0, -0.42), pose(boite(0.5, 0.06, 0.5, P('#8d99b0'), 0.02), B.x, 0.03, -0.42),
      pose(boite(0.34, 0.14, 0.34, P('#8d99b0'), 0.02), B.x, 0.1, -0.42));

  /* l'alimentation de la pompe (sans numéro : la légende de la page n'en parle pas) et les borniers */
  const plaque = ecran(0.5, 0.24, (x, w, h) => { x.fillStyle = '#ffb454'; x.fillRect(0, 0, w, h); x.fillStyle = '#1b2130'; x.beginPath();
      [[0.56, 0.08], [0.41, 0.56], [0.495, 0.56], [0.44, 0.94], [0.6, 0.42], [0.51, 0.42]].forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](w * a, h * b)); x.fill(); }, 256);
  const alim = groupe(boite(1.5, 0.42, 0.3, mate('#46536f', 0.6), 0.05), pose(plaque, -0.02, 0.02, 0.153), pose(sphere(0.028, mat.lueur('#81fba1', 1.8), 12), 0.6, 0.1, 0.15));
      for (let i = 0; i < 5; i++) alim.add(pose(boite(0.03, 0.24, 0.02, mate('#28324a'), 0.008), -0.62 + i * 0.065, 0, 0.15)); alim.position.set(0.02, 0.67, -0.03);
  const bornier = (x, y, z, c) => pose(groupe(boite(0.15, 0.15, 0.15, P(c, 0.45), 0.015), pose(vis(0.045), 0, 0, 0.075, PI / 2, 0, 0.5)), x, y, z);
      fixeC.add(alim, bornier(-0.22, 0.4, 0, '#ff7a45'), bornier(0.62, 0.4, 0, '#3a465f'));

  /* ── la carte programmable (6) ── */
  const carteP = new THREE.Group(), noir = P('#1b2130'), puce = boite(0.42, 0.14, 0.07, P('#1b2334', 0.3), 0.012); carteP.position.set(-0.58, -0.32, -0.12); coffret.add(carteP);
  carteP.add(boite(0.94, 0.72, 0.04, mat.pcb('#0f9a9f'), 0.03), pose(boite(0.2, 0.2, 0.13, metal('#d5dcea', 0.35), 0.015), -0.42, 0.17, 0.075),
      pose(boite(0.2, 0.15, 0.13, noir, 0.02), -0.42, -0.2, 0.075), pose(boite(0.62, 0.075, 0.1, noir, 0.01), 0.1, 0.3, 0.06),
      pose(boite(0.5, 0.075, 0.1, noir, 0.01), 0.16, -0.3, 0.06), pose(boite(0.13, 0.06, 0.06, metal('#e5eaf4'), 0.028), -0.2, 0.06, 0.05),
      pose(cyl(0.035, 0.05, P('#ff5d73')), -0.24, 0.29, 0.04, PI / 2), pose(boite(0.14, 0.1, 0.09, P('#f4f8ff'), 0.012), -0.2, -0.27, 0.06));
  { const im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), metal('#e9d48a', 0.35), 42), M = new THREE.Matrix4(); let i = 0;
      const met = (a, b, c, x, y, z) => { M.makeScale(a, b, c).setPosition(x, y, z); im.setMatrixAt(i++, M); };
      for (let k = 0; k < 10; k++) { met(0.018, 0.035, 0.02, -0.04 + k * 0.04, 0.02, 0.03); met(0.018, 0.035, 0.02, -0.04 + k * 0.04, -0.14, 0.03);
      met(0.022, 0.03, 0.004, -0.06 + k * 0.049, -0.3, 0.111); } for (let k = 0; k < 12; k++) met(0.022, 0.03, 0.004, -0.17 + k * 0.049, 0.3, 0.111);
      fondre(carteP).add(im, pose(puce, 0.14, -0.06, 0.055)); }
  const ledO = pose(boite(0.06, 0.035, 0.02, mat.lueur('#61dafb', 2.2), 0.006), 0.36, 0.18, 0.03), hO = pose(halo('#61dafb', 0.42, 0.8), 0.36, 0.18, 0.06);
      carteP.add(pose(boite(0.05, 0.03, 0.02, mat.lueur('#81fba1', 1.6), 0.006), -0.06, 0.2, 0.03), ledO, hO);

  /* ── le relais (7) : bobine, noyau, lame, ressort, contact ; le boîtier s'efface quand il agit ── */
  const RX = 0.56, RYY = -0.24, relais = new THREE.Group(); relais.position.set(RX, RYY, 0.04); coffret.add(relais); const fixeR = new THREE.Group(); relais.add(fixeR);
  const face = ecran(0.62, 0.2, (x, w, h) => { x.fillStyle = '#2f7de1'; x.fillRect(0, 0, w, h); x.fillStyle = '#eaf3ff'; x.font = `800 ${h * 0.68}px Inter,sans-serif`;
      x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('RELAIS', w / 2, h * 0.54); }, 256);
  const boitierR = groupe(boite(0.88, 0.7, 0.36, P('#2f7de1', 0.3), 0.035), pose(face, 0, 0, 0.183)), fer = metal('#b4bfd2', 0.4), cuivre = metal('#ff8f4d', 0.34),
      blanc = P('#f7f9fd', 0.4), mOr = metal('#ffd36b', 0.28);
  fixeR.add(pose(boite(0.98, 1.18, 0.04, mat.pcb('#1b55bd'), 0.02), 0, -0.1, -0.21), pose(boite(0.82, 0.045, 0.3, noir, 0.01), 0, -0.315, 0));
      relais.add(boitierR, boite(0.885, 0.705, 0.365, clair('#cfe4ff', 0.015, 0.6, 1.4), 0.035));
  const XB = -0.1, YB = -0.155, bobine = groupe(cyl(0.088, 0.24, cuivre), pose(cyl(0.125, 0.022, blanc), 0, 0.125, 0), pose(cyl(0.125, 0.022, blanc), 0, -0.125, 0),
      pose(cyl(0.05, 0.32, fer), 0, 0.012, 0)); for (let i = 0; i < 9; i++) bobine.add(pose(tore(0.097, 0.0135, cuivre), 0, -0.1 + i * 0.025, 0, PI / 2, 0, 0));
      bobine.position.set(XB, YB, 0);
  const XA = -0.37, YA = 0.045, LL = 0.72, XK = XA + LL - 0.05, lame = new THREE.Group(); lame.position.set(XA, YA, 0);
      lame.add(pose(boite(LL, 0.028, 0.16, metal('#f3f6fb', 0.22), 0.008), LL / 2, 0, 0), pose(cyl(0.042, 0.03, mOr), LL - 0.05, -0.027, 0),
      pose(cyl(0.024, 0.24, fer), 0, 0, 0, PI / 2));
  const etrier = groupe(pose(boite(0.035, 0.34, 0.18, fer, 0.008), XA, -0.13, 0), pose(boite(0.3, 0.03, 0.18, fer, 0.008), XA + 0.14, -0.285, 0)),
      plotF = groupe(pose(boite(0.05, 0.29, 0.1, mOr, 0.008), XK, -0.17, 0), pose(cyl(0.05, 0.03, mOr), XK, -0.012, 0));
  const XR = 0.13, ress = (() => { const q = []; for (let i = 0; i <= 90; i++) { const a = i / 90 * PI * 2 * 6; q.push(V3(Math.cos(a) * 0.038, i / 90, Math.sin(a) * 0.038));
      } return maille(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q), 150, 0.008, 6), metal('#dfe6f2', 0.25)); })(); ress.position.set(XR, 0, 0);
  const champ = new THREE.Group(); [0.17, 0.25].forEach((a, i) => [-1,
      1].forEach((s) => { const e = tube([[s * 0.03, 0.17, 0], [s * a * 0.8, 0.14 + i * 0.03, 0], [s * a, 0, 0], [s * a * 0.8, -0.14 - i * 0.03, 0], [s * 0.03, -0.16, 0]], 0.0075,
      new THREE.MeshBasicMaterial({ color: C.info, transparent: true, toneMapped: false, depthWrite: false, depthTest: false }), 0.5); e.renderOrder = 20; champ.add(e); }));
      champ.position.copy(bobine.position); const hB = pose(halo(C.info, 0.95, 0.8), XB, YB, -0.16), hK = pose(halo(C.energie, 0.42, 0.95), XK, 0.0, 0.1);
  fixeR.add(bobine, etrier, plotF, bornier(-0.37, 0.43, -0.12, '#1fa971'), bornier(0.33, -0.6, -0.12, '#1fa971'), pose(boite(0.09, 0.2, 0.1, noir, 0.01), -0.43, -0.5, -0.14));
      fondre(fixeR); fondre(fixeC); relais.add(lame, ress, champ, hB, hK);

  /* ── la cuve (3), son eau, la pompe (4) ── */
  const cuve = new THREE.Group(); cuve.position.copy(Q); sc.add(cuve); const YC = 0.26, NIV0 = 1.55;      // sous la rampe : au-dessus, l'eau continuerait à couler toute seule, pompe arrêtée
  [-0.62, 0, 0.62].forEach((x) => cuve.add(pose(pl(0.16, 0.14, 2.0, 2), x, 0.07, 0))); [-0.8, -0.4, 0, 0.4, 0.8].forEach((z, i) => cuve.add(pose(pl(2.1, 0.09, 0.34, i), 0, 0.19, z)));
  const prof = [[0.9, 0], [1.0, 0.02], [1.06, 0.08], [1.08, 0.16]]; for (let i = 0; i < 3;
      i++) prof.push([1.08, 0.5 + i * 0.62], [1.12, 0.56 + i * 0.62], [1.12, 0.64 + i * 0.62], [1.08, 0.7 + i * 0.62]); prof.push([1.07, 2.2], [0.98, 2.42], [0.72, 2.52]);
  const coque = pose(tour(prof, clair('#dcebff', 0.03, 0.6, 1.8)), 0, YC, 0),
      eauC = maille(new THREE.CylinderGeometry(1.045, 1.045, 1, 72), eau('#4a9dff', 0.5, 0.45)); coque.renderOrder = 8; eauC.renderOrder = 6;
  cuve.add(coque, eauC, pose(disque(1.03, mate('#3f86ea', 0.6)), 0, YC + 0.012, 0, -PI / 2),
      pose(tour([[0.76, 0], [0.79, 0.02], [0.79, 0.14], [0.72, 0.18], [0, 0.2]], P('#24498a', 0.35)), 0, YC + 2.46, 0), pose(cyl(0.2, 0.09, P('#3566b5')), 0.25, YC + 2.68, -0.25));
      fondre(cuve);
  const pompe = new THREE.Group(), mR = peint('#f22a1c', 0.35); pompe.position.set(-0.08, YC + 0.03, 0.14); cuve.add(pompe);
      const corps = groupe(pose(boite(0.86, 0.72, 0.56, mR, 0.12, 4), 0, 0.46, -0.12));
      for (let i = 0; i < 4; i++) corps.add(pose(boite(0.88, 0.035, 0.36, peint('#b31b12'), 0.015), 0, 0.28 + i * 0.12, -0.16));
      [-1, 1].forEach((s) => corps.add(pose(boite(0.16, 0.12, 0.6, noir, 0.03), s * 0.28, 0.06, -0.05)));
  const YT = 0.46, ZT = 0.27, bague = P('#24314f'), turbine = new THREE.Group(); turbine.position.set(0, YT, ZT); turbine.add(pose(cyl(0.08, 0.14, P('#1e63c9')), 0, 0, 0, PI / 2));
      for (let i = 0; i < 6; i++) { const q = []; for (let k = 0; k <= 8; k++) { const r = 0.06 + 0.28 * k / 8, a = -0.9 * k / 8; q.push([r * Math.cos(a), r * Math.sin(a)]);
      } const c = [...q.map(([x, y]) => [x, y + 0.017]), ...q.reverse().map(([x, y]) => [x, y - 0.017])], b = extrude(c, 0.12, P(i ? '#1c56c4' : '#ffc21f'), 0);
      b.position.z = -0.06; b.rotation.z = i * PI / 3; turbine.add(b); } fondre(turbine); fondre(corps);
  pompe.add(corps, pose(disque(0.38, mate('#cfdcf0', 0.6)), 0, YT, ZT - 0.095), turbine, pose(cyl(0.39, 0.2, clair('#e6f2ff', 0.05, 0.7, 1.6), 0.39, 48), 0, YT, ZT, PI / 2),
      pose(tore(0.39, 0.036, bague), 0, YT, ZT + 0.1), pose(tore(0.39, 0.036, bague), 0, YT, ZT - 0.1), pose(tore(0.13, 0.022, bague), 0, YT, ZT + 0.115),
      pose(cyl(0.11, 0.24, bague), 0.28, 0.88, ZT), pose(cyl(0.135, 0.07, P('#3a465f')), 0.28, 0.99, ZT));

  /* ── le tuyau (5), transparent : l'eau y monte, puis file vers la rampe au-dessus de la terre ── */
  const sp = V3(Q.x - 0.08 + 0.28, YC + 0.03 + 1.02, 0.14 + ZT), NS = 200,
      chemin = courbe([[sp.x, sp.y, sp.z], [sp.x - 0.05, 1.8, 0.43], [sp.x - 0.25, 2.42, 0.46], [3.85, 2.86, 0.48], [3.76, 3.12, 0.51], [3.48, 3.27, 0.6], [3.18, 3.1, 0.74],
      [2.97, 2.62, 0.87], [2.74, 2.08, 0.9], [2.25, 1.77, 0.84], [1.4, 1.74, 0.62], [0.6, 1.88, 0.24], [-0.1, RY, 0.04], [-0.7, RY, RZ], [-1.95, RY, RZ], [-3.0, RY, RZ],
      [-3.62, RY, RZ]], 0.5);
  const mTuyau = clair('#dcebff', 0.07, 0.75, 1.9), tuyau = maille(new THREE.TubeGeometry(chemin, NS, 0.105, 16), mTuyau),
      eauT = maille(new THREE.TubeGeometry(chemin, NS, 0.088, 12), eau('#1f7dff', 0.9, 0.85)); tuyau.renderOrder = 9; sc.add(tuyau, eauT);
      fixe.add(pose(sphere(0.112, bague), -3.62, RY, RZ)); { let u = 0.08; while (chemin.getPointAt(u).y < YC + 2.655) u += 0.001; const c = cyl(0.17, 0.09, bague, 0.15);
      c.position.copy(chemin.getPointAt(u)); c.quaternion.setFromUnitVectors(V3(0, 1, 0), chemin.getTangentAt(u));
      fixe.add(c, pose(cyl(0.075, 0.12, bague), 3.45, YC + 2.66, -0.3)); }
  [-3.45, -2.55, -0.02].forEach((x) => fixe.add(pose(cyl(0.026, RY - SOL + 0.3, metal('#9fb0c9', 0.4)), x, (RY + SOL - 0.3) / 2, RZ - 0.13),
      pose(tore(0.118, 0.02, bague), x, RY, RZ, 0, PI / 2, 0)));
  /* les pommes d'arrosage : des filets d'eau, et des gouttes qui ont chacune leur départ (plus de départ quand la pompe s'arrête) */
  const NJ = 7, YJ = RY - 0.2, chute = (a, u, p = 0.27) => [Math.cos(a) * p * u, -0.12 * u - 0.6 * u * u, Math.sin(a) * p * u], az = (e, j) => (j + 0.3 * e) / NJ * 2 * PI,
      filets = [], ronds = [];
  const vive = (c, o) => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, toneMapped: false, depthWrite: false });      // de l'eau en plein soleil : claire. En eau « vraie », ces fils si fins paraissaient des tiges de métal
  const gouttes = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6),
      vive('#eef8ff', 0.95), PIEDS.length * NJ * 3); gouttes.frustumCulled = false;
      sc.add(gouttes);
  PIEDS.forEach((x, e) => { fixe.add(pose(cyl(0.09, 0.07, bague, 0.04, 18), x, RY - 0.155, RZ), pose(cyl(0.035, 0.08, bague), x, RY - 0.11, RZ)); const l = [];
      for (let j = 0; j < NJ; j++) l.push(new THREE.TubeGeometry(courbe([0, 0.25, 0.5, 0.75,
      1].map((u) => { const c = chute(az(e, j), u); return [x + 0.05 * Math.cos(az(e, j)) + c[0], YJ + c[1], RZ + 0.05 * Math.sin(az(e, j)) + c[2]]; })), 8, 0.014, 5));
      const f = maille(mergeGeometries(l), vive('#a8dcff', 0.6)); sc.add(f); filets.push(f);
    for (let q = 0; q < 3; q++) { const a = az(e, q * 2 + 1), o = pose(new THREE.Mesh(new THREE.TorusGeometry(1, 0.09, 6, 24),
        new THREE.MeshBasicMaterial({ color: '#cfeaff', transparent: true, depthWrite: false })), x + Math.cos(a) * 0.32, 0, RZ + Math.sin(a) * 0.32, -PI / 2);
        o.position.y = haut(o.position.x, o.position.z) + 0.025; o.userData.graphique = true; sc.add(o); ronds.push({ o, e, q }); } });
  fondre(fixe);
  const Mg = new THREE.Matrix4(), q0 = new THREE.Quaternion(), debit = (t, e) => va(t, SORT + 0.14 * (2 - e), SORT + 0.14 * (2 - e) + 0.35) * (1 - va(t, ARRET, ARRET + 0.7)),
      arroser = (t) => { const tau = 0.5; let i = 0; PIEDS.forEach((x, e) => { const k = debit(t, e); filets[e].visible = k > 0.01; filets[e].material.opacity = 0.62 * k;
      for (let j = 0; j < NJ; j++) for (let s = 0; s < 3; s++) { const u = ((t / tau + s / 3 + j * 0.37 + e * 0.21) % 1 + 1) % 1, kn = debit(t - u * tau, e),
      c = chute(az(e, j), u); if (kn > 0.15) Mg.compose(V3(x + 0.05 * Math.cos(az(e, j)) + c[0], YJ + c[1], RZ + 0.05 * Math.sin(az(e, j)) + c[2]), q0,
      V3(0.026, 0.045, 0.026).multiplyScalar(0.5 + 0.5 * kn)); else Mg.makeScale(0, 0, 0); gouttes.setMatrixAt(i++, Mg); } }); gouttes.instanceMatrix.needsUpdate = true;
      ronds.forEach(({ o, e, q }) => { const k = debit(t - 0.4, e), u = (t * 1.7 + e * 0.27 + q / 3) % 1; o.visible = k > 0.01; o.scale.setScalar(0.02 + 0.11 * u);
      o.material.opacity = 0.9 * k * (1 - u); }); };

  /* ── les fils ── */
  const fil = (pts, r, c, par = sc) => { pts.fil = tube(pts, r, mate(c, 0.55)); par.add(pts.fil); return pts; }, XF = B.x - 0.62;
  const filS = fil([[SX, 1.78, ZC + 0.03], [SX + 0.06, 2.06, ZC + 0.06], [SX + 0.5, 2.1, ZC + 0.16], [-0.35, 1.55, 0.72], [0.12, 1.05, 0.86], [0.5, 1.05, 0.5],
      [XF - 0.02, 1.5, 0.08], [XF, 1.9, 0]], 0.03, '#f4f7fc'), filS2 = fil([[-0.62, -1.12, 0], [-0.62, -0.96, 0.02], [-0.72, -0.8, 0.02], [-0.78, -0.62, -0.02]], 0.026, '#f4f7fc',
      coffret);
  const filC = [-0.03, 0, 0.03].map((d, i) => fil([[-0.2 + 0.05 * i, -0.62, -0.05], [-0.14 + 0.03 * i, -0.74 - 0.02 * i, 0.02], [0.02, -0.76 + d, 0.02],
      [0.13, -0.74 + d * 1.6, -0.08]], 0.013, ['#61dafb', '#ff5d73', '#2a3448'][i], coffret)), xP = RX + XA,
      filA = fil([[-0.22, 0.34, 0.02], [-0.16, 0.27, 0.05], [0.08, 0.27, 0.05], [xP, 0.24, 0.0]], 0.022, '#ff8a3c', coffret);
  fil([[RX + 0.33, -0.92, -0.08], [RX + 0.38, -0.97, 0], [1.02, -0.9, 0.02], [1.12, -0.74, 0]], 0.022, '#ff8a3c', coffret);
      fil([[0.62, 0.34, 0.02], [0.74, 0.28, 0.06], [1.02, 0.26, 0.06], [1.05, 0, 0.06], [1.04, -0.5, 0.04], [1.12, -0.7, 0]], 0.022, '#2a3448', coffret);
  const filP = fil([[B.x + 1.3, B.y - 0.72, 0], [B.x + 1.5, B.y - 0.72, -0.06], [3.05, 2.5, -0.32], [3.42, 3.0, -0.3], [3.56, 2.5, -0.34], [3.66, 1.5, -0.4],
      [Q.x - 0.12, YC + 0.62, -0.28]], 0.042, '#2a3448');

  /* ── ce qui circule, en perles : cyan (information), orange (énergie), bleu clair (bulles dans l'eau) ── */
  const cuveDevie = (p) => Math.hypot(p.x - Q.x, p.z - Q.z) < 1.14 && p.y < YC + 2.5;                     // derrière la paroi et l'eau, la lumière est déviée : le halo, dessiné sur le calque, tomberait à côté du câble
  const perles = (pts, c, { pas = 0.3, r = 0.045, travers = true, lueur = 0.55, par = sc } = {}) => {
      const cu = Array.isArray(pts) ? courbe(pts, 0.4) : pts, L = cu.getLength(), n = Math.max(2, Math.round(L / pas)), G = new THREE.Group(),
      geo = new THREE.SphereGeometry(r, 10, 7), l = [];
    for (let i = 0; i < n; i++) { const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({
        color: c, transparent: true, toneMapped: false, depthTest: !travers, depthWrite: false })), h = halo(c, r * 7, lueur); h.material.depthTest = !travers; m.renderOrder = 30;
        h.renderOrder = 29; m.add(h); G.add(m); l.push(m); } par.add(G); G.L = L;
    /* d : chemin parcouru ; k : force ; visibles seulement entre a et b (en longueur de fil) */
    G.maj = (d, k = 1, a = 0, b = L) => { G.visible = k > 0.003 && b > a;
        if (G.visible) l.forEach((m, i) => { const s = (((d + i * L / n) % L) + L) % L, o = k * borne((s - a) / (2.5 * r) + 0.3) * borne((b - s) / (2.5 * r));
        m.visible = o > 0.004; if (m.visible) { m.position.copy(cu.getPointAt(s / L)); m.material.opacity = o; m.children[0].material.opacity = par === sc && cuveDevie(m.position) ? 0 : lueur * o; } }); }; return G; };
  const iSonde = [0.5, 0.72].map((y) => perles([[-0.14, y, 0.07], [0, y + 0.07, 0.1], [0.14, y, 0.07]], C.info, { pas: 0.1, r: 0.024, par: sonde })),
      iFil = perles(filS, C.info, { pas: 0.34, r: 0.052 }), iFil2 = perles(filS2, C.info, { pas: 0.13, r: 0.03, par: coffret }),
      iOrdre = perles([...filC[0], [RX + XB - 0.12, RYY - 0.3, 0.06], [RX + XB, RYY + YB - 0.06, 0.14]], C.info, { pas: 0.1, r: 0.019, par: coffret });
  const o18 = { pas: 0.085, r: 0.019 }, e1 = perles([...filA, [xP, 0.12, -0.02], [xP, 0.02, 0.02], [xP, RYY + YA, 0.05]], C.energie, { ...o18, par: coffret }),
      e2 = perles([[0, 0.032, 0.05], [LL * 0.5, 0.032, 0.05], [LL - 0.05, 0.022, 0.05], [LL - 0.05, -0.02, 0.06]], C.energie, { ...o18, par: lame }),
      e3 = perles([[XK, -0.03, 0.08], [XK, -0.3, 0.08], [0.33, -0.5, 0.02], [0.33, -0.66, -0.04], [0.42, -0.73, -0.02], [0.52, -0.66, 0], [0.62, -0.48, -0.03]], C.energie,
      { ...o18, par: relais }), e4 = perles(filP, C.energie, { pas: 0.25, r: 0.058 });
  const bulles = perles(chemin, '#eaf6ff', { pas: 0.32, r: 0.036, lueur: 0.2 }),
      aspire = [[-0.6, 0.12, 0.62], [0.55, 0.16, 0.66], [-0.5, 0.8, 0.6],
      [0.05, 0.02, 0.8]].map((p) => perles([p, [p[0] * 0.5, mix(p[1], YT, 0.55), 0.55], [0, YT, 0.4]], '#e2f2ff', { pas: 0.2, r: 0.03, lueur: 0, par: pompe }));

  /* ── le soleil ── */
  const soleil = groupe(new THREE.Mesh(new THREE.SphereGeometry(0.52, 32, 20),
      new THREE.MeshBasicMaterial({ color: new THREE.Color(3.2, 2.3, 0.75), toneMapped: false, transparent: true })), halo('#ffc65a', 4.6, 0.8));      // il n'est pas dans l'image (le lieu est une photo) : on voit sa lumière tourner
      const fond0 = S.decor.material.uniforms.a.value, FOND = fond0.clone(), JOUR = coul('#5d93d6');

  /* ── ce qui s'écrit en plus : la jauge d'humidité (sans nombre), les petits noms, le « clac », la loupe ──
     Tout est compté dans une image de 1200 px de large, puis mis à l'échelle : la planche garde la mise en page du film. */
  const U = W / 1200, HU = H / U, E = Object.assign(habillage(g, S, 1200, HU), { pastilles: K.E.pastilles }), MARQUE = 0.46, lieu = (p) => vers2D(S, p, 1200, HU);
  const calque = (k, dessin) => { if (k < 0.01) return; g.save(); g.scale(U, U); g.globalAlpha = borne(k); g.textBaseline = 'middle'; dessin(); g.restore(); };
  const cadre = (x, y, w, h, r, c) => { g.shadowColor = 'rgba(0,0,0,.4)'; g.shadowBlur = 16; g.fillStyle = 'rgba(9,24,54,.94)'; E.rond(x, y, w, h, r); g.fill();
      g.shadowColor = 'transparent'; g.lineWidth = 2; g.strokeStyle = c; g.stroke(); };
  const ecrire = (texte, x, y, taille, gras, c, cote = 'left') => { E.F(taille, gras); g.fillStyle = c; g.textAlign = cote; g.fillText(texte, x, y); };
  const trait = (x, y, x2, y2, c, e) => { [['rgba(5,15,36,.55)', e + 4],
      [c, e]].forEach(([q, l]) => { g.strokeStyle = q; g.lineWidth = l; g.beginPath(); g.moveTo(x, y); g.lineTo(x2, y2); g.stroke(); }); };
  const point = (x, y, r, c, bord = 2.5, cb = '#fff') => { g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = c; g.fill(); if (bord) { g.lineWidth = bord; g.strokeStyle = cb; g.stroke(); } };
  /** la jauge : niv de 0 (sec) à 1 (humide) ; ks fait apparaître le seuil ; ecart dessine ce qui manque pour l'atteindre */
  const JX = 26, JY = 90, JL = 372, JH = 138, jauge = (niv, k, ks, etat, c, ecart = 0) => calque(k, () => { const x = JX + 24, L = JL - 48, y = JY + 60, s = x + L * MARQUE;
    cadre(JX, JY, JL, JH, 20, C.info); ecrire('Humidité', x, JY + 31, 28, 700, C.texte); if (etat) ecrire(etat, x + L, JY + 31, 28, 800, c, 'right');
    const d = g.createLinearGradient(x, 0, x + L, 0); [[0, '#f0c48c'], [0.42, '#a98a6a'], [0.6, '#4b7fb5'], [1, '#2f93ff']].forEach((q) => d.addColorStop(...q)); g.fillStyle = d;
        E.rond(x, y, L, 20, 10); g.fill();
    ecrire('sec', x, JY + 112, 26, 700, C.texte); ecrire('humide', x + L, JY + 112, 26, 700, C.texte, 'right');
    if (ks > 0.01) { g.globalAlpha = borne(k * ks); g.strokeStyle = '#fff'; g.lineWidth = 5; g.beginPath(); g.moveTo(s, y - 9); g.lineTo(s, y + 29); g.stroke();
        ecrire('seuil', s, JY + 112, 26, 800, '#fff', 'center'); g.globalAlpha = borne(k); }
    if (ecart > 0.01) { const a = x + L * niv + 18, b = mix(a, s - 6, ecart); g.strokeStyle = g.fillStyle = c; g.lineWidth = 8; g.beginPath(); g.moveTo(a, y + 10);
        g.lineTo(b - 6, y + 10); g.stroke(); g.beginPath(); g.moveTo(b + 4, y + 10); g.lineTo(b - 14, y - 3); g.lineTo(b - 14, y + 23); g.fill(); }
    point(x + L * niv, y + 10, 15, '#fff', 5, C.info); });
  /** le trait qui relie la jauge à la sonde (elle surveille) ou à la puce (elle compare) */
  const lien = (p, k) => calque(k, () => { const a = lieu(p); trait(borne(a.x, JX, JX + JL), borne(a.y, JY, JY + JH), a.x, a.y, C.info, 4); point(a.x, a.y, 8, C.info); });
  /** le nom d'une petite pièce, sans numéro : la légende de la page ne la compte pas */
  const nom = (texte, p, dx, dy, k, c = C.titre, taille = 28) => calque(k,
      () => { const a = lieu(p), h = taille + 20; E.F(taille, taille > 28 ? 800 : 700);
      const w = g.measureText(texte).width + 36, x = borne(a.x + dx - w / 2, 8, 1192 - w), y = borne(a.y + dy - h / 2, 84, HU - 104 - h);
    trait(a.x, a.y, borne(a.x, x + 14, x + w - 14), a.y > y + h ? y + h : a.y < y ? y : y + h / 2, '#fff', 3); point(a.x, a.y, 6, c, 0); cadre(x, y, w, h, 14, c);
        ecrire(texte, x + w / 2, y + h / 2 + 2, taille, taille > 28 ? 800 : 700, taille > 28 ? c : C.texte, 'center'); });
  const clac = (p, t) => { const u = t - CLAC; if (u > 0) calque(1 - va(u, 1.0, 1.3),
      () => { const a = lieu(p), e = u < 0.16 ? mix(0.5, 1.15, u / 0.16) : mix(1.15, 1, borne((u - 0.16) / 0.12)); g.translate(a.x + 178, a.y - 78); g.rotate(-0.12); g.scale(e, e);
      E.F(72, 900); g.textAlign = 'center'; g.lineJoin = 'round'; g.lineWidth = 16; g.strokeStyle = '#0b1c3d'; g.strokeText('Clac !', 0, 0); g.fillStyle = '#ffd66b';
      g.fillText('Clac !', 0, 0); }); };

  /* ── les gestes, en fonction du temps ── */
  /** la lame : 0 levée, 1 posée ; l'aimant tire de plus en plus fort, un petit rebond ; au retour, le ressort la relève */
  const ferme = (t) => t < TIRE ? 0 : t < CLAC ? Math.pow((t - TIRE) / (CLAC - TIRE),
      2.7) : t < LEVE ? 1 - 0.07 * Math.exp(-(t - CLAC) / 0.05) * Math.abs(Math.sin((t - CLAC) * 38)) : Math.pow(1 - borne((t - LEVE) / 0.32), 2.4);
  const course = (t, on, off, v) => t < on ? 0 : v * (Math.min(t, off) - on), sec = (t) => borne(t / (p0.b - 0.15)),
      front = (t) => t < SORT + 0.25 ? -1 : 0.16 + 1.56 * Math.pow(borne((t - SORT - 0.25) / (LEVE - SORT)), 0.85);
  const NA = SORT + 0.5, niveau = (t) => mix(0.15, 0.62, va(t, NA, NA + (ASSEZ - NA) / 0.595)) + 0.006 * Math.sin(t * 7.3) * Math.sin(t * 3.1);
  const tourne = (t) => { const r = 0.7, x = borne(t - MARCHE, 0, LEVE + 0.1 - MARCHE), y = borne(t - LEVE - 0.1, 0, 1);
      return 7.6 * ((x < r ? x * x / (2 * r) : x - r / 2) + (y - y * y / 2)); };
  const fane = (t) => lisse(borne((sec(t) - 0.12) / 0.88)) * (1 - va(t, SORT + 0.8, ASSEZ + 1.0)), R3 = V3(B.x + RX, B.y + RYY, 0.04);

  /* ── la caméra ── */
  const vR = { oeil: [R3.x + 0.28, R3.y + 0.4, 2.45], vise: [R3.x + 0.03, R3.y - 0.07, 0.02], champ: 30 };
  const cam = camera(S, [
    { t: 0, oeil: [0.45, 4.1, 12.2], vise: [0.56, 1.85, 0], champ: 34 },
    { t: p1.a + 0.6, oeil: [SX + 0.75, 2.35, 5.3], vise: [SX + 0.3, 1.2, 0.2], champ: 32, duree: 1.6 },
    { t: p2.a + 0.4, oeil: [B.x - 0.9, B.y + 0.5, 5.6], vise: [B.x - 0.5, B.y - 0.12, 0], champ: 32, duree: 1.6 },
    { t: p3.a + 1.2, ...vR, duree: 1.6 },
    { t: p4.b + 0.3, oeil: [Q.x + 0.1, 2.5, 6.9], vise: [Q.x - 0.6, 1.62, 0], champ: 32, duree: 1.6 },
    { t: mot(p5, 0.76), oeil: [-0.9, 3.2, 8.1], vise: [-1.35, 1.62, 0], champ: 34, duree: 1.7 },
    { t: p6.b + 0.5, oeil: [0.75, 4.3, 12.4], vise: [0.58, 1.85, 0], champ: 34, duree: 1.5 }],
    (t) => { const a = mix(0.17, 0.05, pendant(t, p3.a - 0.4, p4.b, 1.4)) * (1 - va(t, p6.b - 1.0, p6.b + 0.5)); return [a * Math.sin(t * 0.55), 0.35 * a * Math.sin(t * 0.8), 0]; });
  const recaler = () => { S.cam.fov = S.champ; S.cam.position.copy(S.oeil); S.cam.lookAt(S.vise); S.cam.updateProjectionMatrix(); S.cam.updateMatrixWorld(); };
  /* la loupe : le relais vu de près, dans un rond, pendant qu'on regarde l'eau. On ne calcule que le rond (ciseaux) et que le coffret. */
  const RL = 164, XL = 1200 - RL - 20, YL = 92 + RL, kLoupe = (t) => pendant(t, SORT + 0.1, p6.b + 0.1, 0.5), loupe = (k) => { if (k < 0.01) return; if (!S.pont) {
      const o = S.oeil.clone(), v = S.vise.clone(), c = S.champ, a = S.ampleur, q = Math.ceil(RL * U), cible = S.rendu.setRenderTarget, cibles = new Set();
    const caches = sc.children.filter((x) => x.visible && x !== coffret && !x.isLight && x !== S.decor && x !== S.cle.target); caches.forEach((x) => { x.visible = false; });
    S.rendu.setRenderTarget = (r, ...z) => { if (r && r.width === W && r.height === H) { r.scissorTest = true; r.scissor.set(W / 2 - q - 3, H / 2 - q - 3, 2 * q + 6, 2 * q + 6);
        cibles.add(r); } cible.call(S.rendu, r, ...z); };
    S.oeil.set(...vR.oeil); S.vise.set(...vR.vise); S.champ = 57; S.ampleur = 1.6; S.dessiner(); S.rendu.setRenderTarget = cible; cibles.forEach((r) => { r.scissorTest = false; });
        caches.forEach((x) => { x.visible = true; }); S.oeil.copy(o); S.vise.copy(v); S.champ = c; S.ampleur = a; recaler(); }
    calque(k * 1.5, () => { const R = RL * mix(0.3, 1, k); g.beginPath(); g.arc(XL, YL, R, 0, 7); if (!S.pont) { const q = Math.ceil(RL * U); g.save(); g.clip();
        g.drawImage(S.rendu.domElement, W / 2 - q, H / 2 - q, 2 * q, 2 * q, XL - R, YL - R, 2 * R, 2 * R); g.restore(); } g.lineWidth = 12; g.strokeStyle = '#0b1c3d'; g.stroke();
        g.lineWidth = 6; g.strokeStyle = '#fff'; g.stroke(); });
    calque(k * 2 - 1, () => { E.F(25, 700); const w = g.measureText('Relais').width + 74, x = XL - w / 2, y = YL + RL - 20; cadre(x, y, w, 46, 23, C.info);
        point(x + 24, y + 23, 18, '#fff', 0); ecrire('7', x + 24, y + 24.5, 23, 800, '#050f24', 'center'); ecrire('Relais', x + 52, y + 24.5, 25, 700, C.texte); }); };

  let etat = null;
  return {
    maj(t) {
      cam(t); S.ampleur = borne(S.oeil.distanceTo(S.vise) * 0.52, 1.6, 7); S.sol.scale.setScalar(16);
      S.loupe = { k: kLoupe(t), oeil: vR.oeil, vise: vR.vise, champ: 24, x: XL / 1200, y: YL / HU, r: RL / 1200 };
      /* le jour passe, la terre sèche, les plantes penchent */
      const j = borne(t / (p0.b + 0.1)), soir = va(t, p0.b - 0.3, p0.b + 0.5), chaud = Math.sin(PI * j) * (1 - soir);
          soleil.position.set(mix(-6.6, 9.6, j), 3.2 + 1.5 * Math.sin(PI * mix(0.05, 0.95, j)), -7); soleil.visible = soir < 0.99; soleil.children[0].material.opacity = 1 - soir;
          soleil.children[1].force(1 - soir); fond0.copy(FOND).lerp(JOUR, 0.55 * chaud);
      S.base.set(mix(mix(-8, 7, j), 5, soir), mix(mix(5.5, 9, Math.sin(PI * j)), 9, soir), mix(5, 6, soir)); S.cle.color.set('#fff3df').lerp(coul('#ffc98a'), (1 - soir) * 0.55);
          S.cle.intensity = 2.6 + 0.9 * chaud;
      const e = sec(t).toFixed(3) + front(t).toFixed(3); if (e !== etat) { etat = e; mouiller(sec(t), front(t)); }
      const f = fane(t); plantes.forEach((p, i) => p.maj(t, borne(f * (0.93 + 0.05 * i)))); mF.color.copy(VERT).lerp(FANE, 0.75 * f); mTige.color.set('#5fae4a').lerp(coul('#a79a55'), 0.6 * f);
      /* la coupe : les planches et la terre de devant s'effacent */
      const co = Math.max(pendant(t, p1.a - 0.7, p2.a + 0.2, 0.8), pendant(t, SORT - 0.7, p6.b + 1.0, 0.9)); voile(facade, 1 - co); voile(terreAv, 1 - co);
      /* l'information (cyan) : de la sonde à la carte, puis de la carte au relais */
      const relit = pendant(t, SORT + 0.9, p6.b, 0.3), kI = Math.max(pendant(t, p1.a + 0.3, SIGNAL, 0.4), relit); iSonde.forEach((o, i) => o.maj(t * 0.24 + i * 0.07, kI));
          iFil.maj(t * 0.95, kI, 0, t < p2.a + 1 ? iFil.L * borne((t - mot(p1, 0.45)) / 1.5) : iFil.L); iFil2.maj(t * 0.5, Math.max(pendant(t, p1.b - 0.1, SIGNAL, 0.4), relit));
      briller(sonde, 0.3 * pendant(t, p1.a, p1.a + 1.8)); briller(puce, (0.5 + 0.22 * Math.sin(t * 7)) * pendant(t, p2.a + 0.4, SIGNAL + 0.8, 0.5), C.info);
          const kO = va(t, SIGNAL - 0.15, SIGNAL) * (1 - va(t, LEVE - 0.3, LEVE - 0.2)); iOrdre.maj(t * 0.42, kO, 0, iOrdre.L * borne((t - SIGNAL) / 1.2));
          ledO.material.emissiveIntensity = mix(0.05, 2.6, kO); hO.force(kO);
      /* le relais : la bobine s'aimante, la lame bascule */
      voile(boitierR, 1 - va(t, p3.a - 0.6, p3.a + 0.25)); voile(couvercle, 1 - va(t, p2.a - 0.6, p2.a + 0.5)); voile(tuyau, 1 - pendant(t, p3.a + 0.2, FIL + 0.9, 0.7));
      const kB = va(t, AIMANT, AIMANT + 0.5) * (1 - va(t, LEVE - 0.14, LEVE)); hB.force(kB * (0.5 + 0.1 * Math.sin(t * 9)));
          champ.children.forEach((m, i) => { m.material.opacity = kB * (0.6 + 0.4 * Math.sin(t * 7 - (i >> 1) * 1.4)); m.visible = kB > 0.01; });
      const th = 0.235 * (1 - ferme(t)); lame.rotation.z = th; const yL = YA + (XR - XA) * Math.sin(th) + 0.012; ress.position.y = yL; ress.scale.y = 0.335 - yL;
          hK.force(pendant(t, CLAC, CLAC + 0.55, 0.12) + 0.35 * pendant(t, CLAC + 0.3, LEVE, 0.2));
      /* l'énergie (orange) : circuit ouvert, le fil est éclairé et rien n'avance ; au contact, tout part ensemble, jusqu'à la pompe */
      const dE = course(t, CLAC, LEVE, 0.55), kE = va(t, p3.a + 0.3, p3.a + 1.0) * (1 - va(t, p6.b + 0.2, p6.b + 0.8)), kP = pendant(t, CLAC, LEVE + 0.12, 0.1); briller(filA.fil, 0.95 * kE, C.energie);
          e1.maj(dE, kP); e2.maj(dE, kP); e3.maj(dE, kP); e4.maj(course(t, CLAC, LEVE, 1.5), kP);
      /* la pompe tourne, l'eau monte, avance, arrose */
      turbine.rotation.z = tourne(t); briller(corps, 0.22 * pendant(t, MARCHE - 0.1, MONTE + 1.6), C.energie); const kA = pendant(t, MARCHE + 0.2, ARRET + 0.2, 0.3);
          aspire.forEach((a, i) => a.maj((t + i * 0.13) * 0.55, kA)); const plein = borne((t - MONTE) / (SORT - MONTE));
          eauT.geometry.setDrawRange(0, Math.round(NS * plein) * 72); eauT.visible = plein > 0.005;
          bulles.maj(course(t, MONTE, ARRET, 2.0), pendant(t, MONTE + 0.05, ARRET + 0.5, 0.4), 0.05, bulles.L * plein - 0.12);
      const niv = NIV0 - 0.2 * borne((t - MARCHE) / (ARRET - MARCHE)); eauC.scale.y = niv; eauC.position.y = YC + 0.02 + niv / 2; arroser(t); },
    dessus(t) {
      loupe(kLoupe(t));
      const fin = va(t, p6.b + 0.55, p6.b + 1.1), fi = fin > 0.01, L = (n, texte, p, a, b, [x1, y1], [x2, y2]) => calque(1,
          () => E.etiquette(n, texte, p, fi ? x2 : x1, fi ? y2 : y1, Math.max(pendant(t, a, b), fin)));
      calque(1, () => E.titre('Au ralenti', pendant(t, p3.a + 0.9, p4.b + 0.9)));
      const pS = [SX - 0.2, 1.6, ZC + 0.14]; lien(pS, Math.max(pendant(t, p1.a + 0.7, p2.a - 0.7, 0.4), pendant(t, SORT + 0.4, p6.b - 0.2, 0.4)));
          lien([B.x - 0.5, B.y - 0.36, 0], pendant(t, p2.a + 0.3, p3.a - 0.3, 0.4));
      const ok = t > ASSEZ; jauge(niveau(t), Math.max(pendant(t, p1.a + 0.5, p3.a + 0.1, 0.4), pendant(t, SORT, p6.b + 0.1, 0.4)), va(t, p2.a + 0.5, p2.a + 1.0),
          ok ? 'assez !' : t > mot(p2, 0.72) && t < p5.a ? 'trop sec !' : '', ok ? C.ok : C.energie, t < p5.a ? va(t, mot(p2, 0.3), mot(p2, 0.7)) : 0);
      L(1, 'Bac et terre', [fi ? BX - 1.0 : BX + 1.15, 1.1, LZ / 2 - 0.04], mot(p0, 0.36), p0.b + 0.3, [130, 122], [-150, 150]);
      L(2, "Sonde d'humidité", [SX + 0.26, 1.5, ZC + 0.1], p1.a, p2.a - 0.4, [150, -120], [-190, -230]);
      L(6, 'Carte programmable', [B.x - 0.78, B.y - 0.36, 0], p2.a - 0.1, p3.a, [-230, 30], [-150, -200]);
      L(7, 'Relais', [R3.x + 0.3, R3.y + 0.3, 0.2], p3.a + 0.7, mot(p4, 0.56), [150, -90], [60, -210]);
      nom('la bobine', [R3.x + XB - 0.09, R3.y + YB - 0.02, 0.12], -240, 60, pendant(t, AIMANT - 0.15, CLAC));
          nom('la lame', [R3.x - 0.06, R3.y + YA + 0.1 * (1 - ferme(t)), 0.12], -16, -165, pendant(t, TIRE - 0.1, FIL)); clac([R3.x + XK, R3.y, 0.1], t);
      nom("l'alimentation", [B.x + 0.1, B.y + 0.86, 0.12], -84, -92, fin, C.energie);
      nom(t < CLAC ? 'circuit ouvert' : 'circuit fermé', [R3.x + XK + 0.055, R3.y + 0.5 * (YA - 0.05 + (LL - 0.05) * Math.sin(0.235 * (1 - ferme(t)))), 0.1], 170, 120,
          pendant(t, p3.a + 1.2, FIL + 0.1), t < CLAC ? '#dbe4f2' : C.energie, 32);
      L(4, 'Pompe', [Q.x + 0.32, YC + 0.4, 0.45], mot(p4, 0.82), mot(p5, 0.48), [130, 12], [140, 90]);
      L(3, "Réservoir d'eau", fi ? [Q.x - 0.88, 0.75, 0.68] : [Q.x + 0.85, 1.7, 0.7], mot(p5, 0.2), mot(p5, 0.54), [40, -230], [-60, 130]);
      L(5, 'Tuyau vers le bac', fi ? [3.5, 3.32, 0.6] : [2.3, 1.78, 0.84], mot(p5, 0.36), mot(p5, 0.78), [-60, 130], [60, -70]); },
    sons: [{ t: 0.1, nom: 'oiseaux', d: p1.a - 0.4 }, { t: 0, nom: 'vent', d: p1.a + 1, force: 0.4 }, { t: mot(p1, 0.45), nom: 'info', d: 1.9 }, { t: p2.a + 0.4, nom: 'info', d: p2.b - p2.a - 0.4, pan: 0.2 }, { t: mot(p2, 0.72), nom: 'bip', f: 1250, d: 0.14 },
      { t: SIGNAL, nom: 'info', d: 1.2, f: 16 }, { t: AIMANT, nom: 'energie', d: CLAC - AIMANT + 0.1, force: 1.2 }, { t: CLAC - 0.01, nom: 'clac', force: 1.5 }, { t: CLAC + 0.05, nom: 'energie', d: 1.6 }, { t: MARCHE, nom: 'pompe', d: ARRET - MARCHE },
      { t: MONTE + 0.3, nom: 'eau', d: SORT - MONTE, force: 0.5, pan: 0.5 }, { t: SORT + 0.1, nom: 'eau', d: ARRET - SORT + 0.5, pan: -0.3 }, { t: ASSEZ, nom: 'bon', force: 0.7 }, { t: LEVE + 0.28, nom: 'clac', force: 1.1 }, ...[0.75, 1.25, 2.0].map((d, i) => ({ t: ARRET + d, nom: 'goutte', force: 0.9 - i * 0.2, pan: -0.3 })), { t: p6.b + 0.5, nom: 'oiseaux', d: 2.6 }],
  };
}
