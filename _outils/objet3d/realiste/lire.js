/* lire.js — la partie d'exporter.mjs qui tourne dans la page : lit les pièces nommées d'une scène three.js, en triangles du monde.
   Un « lot » = ce qu'une pièce a d'une même matière. Rien n'est arrondi ici ; cuire.py range, découpe et éclaire. */
import * as THREE from 'three';
const r4 = (x) => Math.round(x * 1e4) / 1e4, c3 = (c, k = 1) => [r4(c.r * k), r4(c.g * k), r4(c.b * k)];
const b64 = (a) => { const u = new Uint8Array(a.buffer, a.byteOffset, a.byteLength); let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(s); };
const liste = (x) => (Array.isArray(x) ? x : x ? [x] : []);
/* comme pont.js : les effets dessinés (halos, perles, ondes) ne sont pas des pièces */
const graphique = (o) => { for (let p = o; p; p = p.parent) if (p.userData.graphique) return true; return o.isSprite || o.isPoints || o.isLine || (o.material && o.material.isShaderMaterial && !o.userData.reel); };
const visible = (o) => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };

export function lire(o, S) {
  const ids = new Map(), matieres = {}, images = {}, dites = new Map(), morceaux = [], pieces = {}; let poids = 0;
  const range = (a) => { const q = [poids, a.length]; morceaux.push(b64(a)); poids += a.byteLength; return q; };
  const racines = new Set([...Object.values(o.pieces || {}).flatMap(liste), ...liste(o.decor)]); racines.forEach((x) => { let r = x; while (r.parent) r = r.parent; r.updateMatrixWorld(true); });

  function image(t) { if (!t || !t.image) return null; const s = t.source || t; if (!ids.has(s)) { const im = t.image, c = document.createElement('canvas'), q = Math.min(1, 2048 / Math.max(im.width, im.height)); c.width = Math.round(im.width * q); c.height = Math.round(im.height * q); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); const k = 'i' + ids.size; ids.set(s, k); images[k] = c.toDataURL('image/png').slice(22); }
    return { i: ids.get(s), srgb: t.colorSpace === THREE.SRGBColorSpace ? 1 : 0, rep: t.wrapS === THREE.RepeatWrapping ? 1 : 0 }; }
  function matiere(m, mesh) { const base = !!m.isMeshBasicMaterial, d = { genre: m.userData.genre || (base ? (m.map ? 'ecran' : 'lueur') : 'defaut'), c: c3(m.color || new THREE.Color(1, 1, 1)), r: r4(m.roughness ?? 0.6), m: r4(m.metalness ?? 0), v: r4(m.clearcoat || 0), vr: r4(m.clearcoatRoughness || 0),
      e: base ? c3(m.color) : c3(m.emissive || new THREE.Color(0, 0, 0), m.emissiveIntensity ?? 1), o: m.transparent ? r4(m.opacity) : 1, t: m.transparent ? 1 : 0, s: m.side === THREE.DoubleSide ? 2 : m.side === THREE.BackSide ? -1 : 1, at: m.alphaTest || 0, bs: r4(m.bumpScale ?? 0), om: mesh.castShadow === false && !m.transparent ? 0 : 1, ordre: mesh.renderOrder || 0, reglage: m.userData.reglage || {} };
    const M = { map: m.map, bump: m.bumpMap, normal: m.normalMap, rug: m.roughnessMap, met: m.metalnessMap, emi: m.emissiveMap, alpha: m.alphaMap }; for (const q in M) { const x = image(M[q]); if (x) d['i_' + q] = x; }
    const s = JSON.stringify(d); if (!dites.has(s)) { const k = 'm' + dites.size; dites.set(s, k); matieres[k] = d; } return dites.get(s); }

  const noms = new Map(); for (const [n, x] of Object.entries(o.pieces || {})) { pieces[n] = { repere: (o.reperes || {})[n] || null, lots: [] }; liste(x).forEach((q) => { if (!q) throw new Error(`la pièce « ${n} » n'existe pas dans la scène`); noms.set(q, n); }); } pieces.decor = { repere: null, lots: [] };
  const vus = new Set(), par = {}, V = new THREE.Vector3(), N = new THREE.Vector3(), Mi = new THREE.Matrix4(), Mw = new THREE.Matrix4(), Mn = new THREE.Matrix3(), co = new THREE.Color();
  const prendre = (x) => { if (vus.has(x)) return; vus.add(x); if (!x.isMesh || !x.geometry.attributes.position || x.isSkinnedMesh || x === S.sol || x === S.decor || graphique(x) || !visible(x)) return;
    let nom = 'decor'; for (let p = x; p; p = p.parent) if (noms.has(p)) { nom = noms.get(p); break; }
    const g = x.geometry, at = g.attributes, ml = liste(x.material), ix = g.index ? g.index.array : null, total = ix ? ix.length : at.position.count, a0 = g.drawRange.start, b0 = Math.min(total, a0 + g.drawRange.count), groupes = Array.isArray(x.material) && g.groups.length ? g.groups.map((q) => [Math.max(a0, q.start), Math.min(b0, q.start + q.count), q.materialIndex || 0]) : [[a0, b0, 0]];
    const voile4 = at.color && at.color.itemSize === 4; const mp = x.morphTargetInfluences && g.morphAttributes.position, plat = (m) => m.flatShading || !at.normal, nb = x.isInstancedMesh ? x.count : 1;
    for (const [a, b, mi] of groupes) { const m = ml[mi]; if (!m || m.visible === false || m.colorWrite === false || (m.transparent && m.opacity < 0.01) || b <= a) continue;
      const cle = nom + '|' + matiere(m, x), L = par[cle] || (par[cle] = { nom, m: cle.split('|')[1], P: [], N: [], U: [], C: [], I: [], uv: !!at.uv, vc: false, base: 0 }), carte = m.map || m.emissiveMap || m.bumpMap || m.normalMap; if (carte) carte.updateMatrix();
      const vc = (m.vertexColors && at.color) || x.instanceColor; if (vc && !L.vc) { L.vc = true; for (let q = L.C.length; q < L.P.length; q++) L.C.push(1); }
      for (let e = 0; e < nb; e++) { if (x.isInstancedMesh) { x.getMatrixAt(e, Mi); Mw.multiplyMatrices(x.matrixWorld, Mi); } else Mw.copy(x.matrixWorld); const det = Mw.determinant(); if (Math.abs(det) < 1e-14) continue; Mn.getNormalMatrix(Mw);
        const neuf = new Map(), mettre = (i) => { let j = neuf.get(i); if (j !== undefined) return j; neuf.set(i, j = L.base + neuf.size); V.fromBufferAttribute(at.position, i); if (at.normal) N.fromBufferAttribute(at.normal, i); if (mp) x.morphTargetInfluences.forEach((w, q) => { if (Math.abs(w) < 1e-5) return; const s = g.morphTargetsRelative ? 0 : 1, dp = mp[q], dn = g.morphAttributes.normal && g.morphAttributes.normal[q], px = at.position; V.x += w * (dp.getX(i) - s * px.getX(i)); V.y += w * (dp.getY(i) - s * px.getY(i)); V.z += w * (dp.getZ(i) - s * px.getZ(i)); if (dn) { N.x += w * (dn.getX(i) - s * at.normal.getX(i)); N.y += w * (dn.getY(i) - s * at.normal.getY(i)); N.z += w * (dn.getZ(i) - s * at.normal.getZ(i)); } });
          V.applyMatrix4(Mw); N.applyMatrix3(Mn).normalize(); L.P.push(V.x, V.y, V.z); L.N.push(N.x || 0, N.y || 0, N.z || 0); if (at.uv) { let u = at.uv.getX(i), v = at.uv.getY(i); if (carte) { const k = carte.matrix.elements; [u, v] = [k[0] * u + k[3] * v + k[6], k[1] * u + k[4] * v + k[7]]; if (carte.flipY) v = 1 - v; } L.U.push(u, v); } else L.U.push(0, 0);
          if (L.vc) { co.setRGB(1, 1, 1); if (m.vertexColors && at.color) co.setRGB(at.color.getX(i), at.color.getY(i), at.color.getZ(i)); if (x.instanceColor) { const q = x.instanceColor.array; co.r *= q[e * 3]; co.g *= q[e * 3 + 1]; co.b *= q[e * 3 + 2]; } L.C.push(co.r, co.g, co.b); } return j; };
        for (let i = a; i + 2 < b; i += 3) { const t = ix ? [ix[i], ix[i + 1], ix[i + 2]] : [i, i + 1, i + 2]; if (det < 0) t.reverse(); if (voile4 && Math.max(...t.map((q) => at.color.getW(q))) < 0.02) continue; L.I.push(mettre(t[0]), mettre(t[1]), mettre(t[2])); } L.base += neuf.size; }
      if (plat(m)) L.plat = true; } };
  racines.forEach((r) => r.traverse(prendre));
  for (const L of Object.values(par)) { if (!L.I.length) continue; pieces[L.nom].lots.push({ m: L.m, p: range(new Float32Array(L.P)), n: range(new Float32Array(L.N)), u: L.uv ? range(new Float32Array(L.U)) : null, c: L.vc ? range(new Float32Array(L.C)) : null, i: range(new Uint32Array(L.I)), ...(L.plat ? { plat: 1 } : {}) }); }
  for (const n in pieces) if (!pieces[n].lots.length) { if (n !== 'decor') throw new Error(`la pièce « ${n} » n'a aucun triangle visible à cet instant`); delete pieces[n]; }
  return { json: { pieces, matieres, direction: o.direction || [1, 0.45, 1.1], sol: o.sol === undefined ? 0 : o.sol, echelle: o.echelle || 1, lumiere: o.lumiere || null, coupe: o.coupe || null, leger: o.leger || null, vues: o.vues || null, cuisson: o.cuisson || null, dessous: o.dessous === false ? 0 : 1 }, morceaux, images };
}

/** l'arbre d'une scène : « 9.0.3 » = sc.children[9].children[0].children[3] ; pour retrouver un morceau de film */
export function arbre(sc) { const l = []; const dire = (o, ch, n) => { const g = o.geometry, t = g && g.attributes.position ? (g.index ? g.index.count : g.attributes.position.count) / 3 * (o.isInstancedMesh ? o.count : 1) : 0, m = o.material && !Array.isArray(o.material) ? `${o.material.userData.genre || o.material.type} #${o.material.color ? o.material.color.getHexString() : '-'}${o.material.transparent ? ' o=' + o.material.opacity.toFixed(2) : ''}` : '';
    const b = new THREE.Box3(); try { b.setFromObject(o); } catch { /* pas de boîte */ } const c = b.isEmpty() ? '' : ` [${b.min.toArray().map((x) => x.toFixed(2))} → ${b.max.toArray().map((x) => x.toFixed(2))}]`; l.push(`${'  '.repeat(n)}${ch} ${o.type}${o.userData.nom || o.name ? ' « ' + (o.userData.nom || o.name) + ' »' : ''}${o.visible ? '' : ' (caché)'}${graphique(o) ? ' (graphique)' : ''} ${t ? t + ' tri ' : ''}${m}${c}`); if (n < 3 && !o.userData.graphique) o.children.forEach((x, i) => dire(x, ch + '.' + i, n + 1)); };
  sc.children.forEach((x, i) => dire(x, String(i), 0)); return l.join('\n'); }
