/* poussiere.js — ce que partagent les trois films des appareils de Chengdu (5e C1.1) : les mêmes grains, le même air, le même éclat.
   Les grains sont grossis (la note du film le dit) : du minéral à facettes, un amas de suie, une bille rugueuse, comme on les voit au microscope.
   Tout ne dépend que de t : on peut appeler maj() dans le désordre. */
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { hasard, mat, halo, borne, courbe } from './kit.js';
export const TEINTE = { air: '#9fdcff', lumiere: '#ffd08a', rayon: '#c68ef2', filtre: '#f5f3ec', depot: '#6d6a68' };
const TONS = ['#b9a98f', '#8f8577', '#cfc1a9', '#77716b', '#a58f73'];

/** trois formes de grains, de rayon 1 environ */
const FORMES = (() => { let f; return () => f || (f = [0, 1, 2].map((q) => { const r = hasard(31 + q * 7);
  if (q === 1) {                                                                   // un amas de suie : de petites billes collées
    const P = [], N = [], c = [[0, 0, 0]]; for (let i = 0; i < 13; i++) { const [x, y, z] = c[Math.floor(r() * c.length)], a = r() * 6.283, b = Math.acos(2 * r() - 1); c.push([x + Math.sin(b) * Math.cos(a) * 0.42, y + Math.cos(b) * 0.42, z + Math.sin(b) * Math.sin(a) * 0.42]); }
    const m = c.reduce((s, p) => s.map((v, i) => v + p[i] / c.length), [0, 0, 0]), s = new THREE.IcosahedronGeometry(0.34, 2), sp = s.attributes.position; for (const p of c) for (let i = 0; i < sp.count; i++) { const v = [sp.getX(i), sp.getY(i), sp.getZ(i)]; v.forEach((w, k) => { P.push(w + p[k] - m[k]); N.push(w / 0.34); }); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); return g; }
  let g = new THREE.IcosahedronGeometry(1, q === 0 ? 1 : 5); if (q === 2) { g.deleteAttribute('normal'); g.deleteAttribute('uv'); g = mergeVertices(g, 1e-4); } const p = g.attributes.position, D = Array.from({ length: q === 0 ? 7 : 26 }, () => { const a = r() * 6.283, b = Math.acos(2 * r() - 1); return [Math.sin(b) * Math.cos(a), Math.cos(b), Math.sin(b) * Math.sin(a), q === 0 ? 0.25 + r() * 0.5 : 0.05 + r() * 0.13, q === 0 ? 1.6 : 9]; });
  for (let i = 0; i < p.count; i++) { const v = new THREE.Vector3(p.getX(i), p.getY(i), p.getZ(i)).normalize(); let h = q === 0 ? 0.72 : 0.84; for (const [x, y, z, a, e] of D) h += a * Math.max(0, v.x * x + v.y * y + v.z * z) ** e * (q === 0 ? 0.55 : 1); v.multiplyScalar(h); p.setXYZ(i, v.x, v.y, v.z); }
  g.computeVertexNormals(); return g; })); })();

/** grains(n) : n grains réels (Cycles les éclaire). maj(t, f) : f(i) rend [x, y, z, taille] ou null (caché) ; `tourne` : tours par seconde ; `t0(i)` facultatif fige la rotation. */
export function grains(n, { graine = 3, tourne = 0.35, rug = 0.9 } = {}) {
  const r = hasard(graine), G = new THREE.Group(), F = FORMES(), m = [0, 1, 2].map((q) => { const o = new THREE.InstancedMesh(F[q], mat.mat('#ffffff', q === 1 ? 0.75 : rug), Math.ceil(n / 3)); o.castShadow = o.receiveShadow = true; o.frustumCulled = false; G.add(o); return o; });
  const A = Array.from({ length: n }, () => ({ ax: new THREE.Vector3(r() - 0.5, r() - 0.5, r() - 0.5).normalize(), p: r() * 6.283, v: (0.4 + r()) * tourne * 6.283 * (r() > 0.5 ? 1 : -1), e: [0.8 + r() * 0.4, 0.8 + r() * 0.4, 0.8 + r() * 0.4], c: new THREE.Color(TONS[Math.floor(r() * TONS.length)]).multiplyScalar(0.85 + r() * 0.3) })), d = new THREE.Object3D();
  A.forEach((a, i) => m[i % 3].setColorAt(Math.floor(i / 3), i % 3 === 1 ? a.c.clone().multiplyScalar(0.1) : a.c)); m.forEach((o, q) => { for (let i = Math.ceil((n - q) / 3); i < o.count; i++) { d.scale.setScalar(1e-6); d.updateMatrix(); o.setMatrixAt(i, d.matrix); } });
  G.maj = (t, f) => { for (let i = 0; i < n; i++) { const a = A[i], p = f(i); if (p) { d.position.set(p[0], p[1], p[2]); d.quaternion.setFromAxisAngle(a.ax, a.p + a.v * (p[4] ?? t)); d.scale.set(a.e[0] * p[3], a.e[1] * p[3], a.e[2] * p[3]); } else { d.position.set(0, -50, 0); d.scale.setScalar(1e-6); } d.updateMatrix(); m[i % 3].setMatrixAt(Math.floor(i / 3), d.matrix); } m.forEach((o) => { o.instanceMatrix.needsUpdate = true; }); };
  return G; }                                                                       // p[4] : un temps à soi pour la rotation (un grain posé ne tourne plus : lui donner l'instant de l'arrêt)

/** air(chemins) : l'air dessiné, des traits clairs qui filent le long de chaque chemin, tête nette et queue qui s'efface (graphique, sur le calque). maj(t, k) : k = 0 rien, 1 plein.
    chemins : [[[x, y, z], …], …] ; `vitesse` en unités par seconde, `l` : longueur du trait (part du chemin), `pause` : vide entre deux traits. */
export function air(chemins, { r = 0.014, l = 0.3, vitesse = 1.6, pause = 0.5, c = TEINTE.air, force = 0.7, graine = 9 } = {}) {
  const h = hasard(graine), G = new THREE.Group(); G.userData.graphique = true; const T = chemins.map((pts) => { const cu = Array.isArray(pts) ? courbe(pts, 0.5) : pts, m = new THREE.Mesh(new THREE.TubeGeometry(cu, 160, r, 7), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { u: { value: 0 }, l: { value: l }, k: { value: 0 }, c: { value: new THREE.Color(c) } },
    vertexShader: 'varying float s;void main(){s=uv.x;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying float s;uniform float u,l,k;uniform vec3 c;void main(){float d=u-s;float a=smoothstep(0.,.03,d)*(1.-smoothstep(0.,l,d))*smoothstep(0.,.1,s)*(1.-smoothstep(.88,1.,s))*k;if(a<.004)discard;gl_FragColor=vec4(c,a);}' }));
    m.frustumCulled = false; G.add(m); return { m, L: cu.getLength(), d: h() * 3, v: vitesse * (0.85 + h() * 0.3) }; });
  G.maj = (t, k = 1) => { G.visible = k > 0.003; T.forEach(({ m, L, d, v }) => { const U = m.material.uniforms, tour = 1 + l + pause; U.u.value = ((t * v / L + d) % tour + tour) % tour; U.k.value = force * borne(k); }); }; return G; }

/** eclat() : la lumière qu'un grain renvoie, une étoile brève et ronde (graphique). maj(k) : 0 rien, 1 le plus fort. */
export function eclat(taille = 1, c = '#fff1cf') { const G = new THREE.Group(); G.userData.graphique = true; const a = halo(c, taille, 1), b = halo('#ffffff', taille * 0.4, 1); G.add(a, b); G.maj = (k) => { G.visible = k > 0.003; a.force(k); b.force(k); }; return G; }
