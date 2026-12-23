/* pont.js — passe un film three.js à Cycles (realiste.py) : les formes, les matières et la place de chaque pièce, image par image.
   Ce qui est « graphique » (ondes, perles d'information, halos, étiquettes) reste dessiné ici, sur un calque transparent posé
   ensuite sur l'image réaliste : comme les effets d'un documentaire. */
import * as THREE from 'three';
const b64 = (a) => { const u = new Uint8Array(a.buffer, a.byteOffset, a.byteLength); let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(s); };
const plat = (at, n) => { if (!at) return null; if (!at.isInterleavedBufferAttribute && at.array instanceof Float32Array && at.itemSize === n) return at.array; const f = new Float32Array(at.count * n), g = ['getX', 'getY', 'getZ', 'getW']; for (let i = 0; i < at.count; i++) for (let j = 0; j < n; j++) f[i * n + j] = at[g[j]](i); return f; };
const r5 = (x) => Math.round(x * 1e5) / 1e5, c3 = (c, k = 1) => [r5(c.r * k), r5(c.g * k), r5(c.b * k)];

export function pont(S, W, H) {
  const sc = S.sc, R = S.rendu, ids = new Map(), dit = new Map(), id = (o, p) => { let i = ids.get(o); if (!i) ids.set(o, i = p + ids.size); return i; };
  const graphique = (o) => { for (let p = o; p; p = p.parent) if (p.userData.graphique) return true; return o.isSprite || o.isPoints || o.isLine || (o.material && o.material.isShaderMaterial && !o.userData.reel); };
  const visible = (o) => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
  function image(t, sorties) { if (!t || !t.image) return null; const k = id(t.source || t, 't'), v = t.source ? t.source.version : t.version; if (dit.get(k) !== v) { dit.set(k, v); const c = document.createElement('canvas'), im = t.image; c.width = im.width; c.height = im.height; c.getContext('2d').drawImage(im, 0, 0); sorties.images[k] = c.toDataURL('image/png').slice(22); }
    return { i: k, v, r: [t.repeat.x, t.repeat.y], o: [t.offset.x, t.offset.y], rot: t.rotation, inv: t.flipY ? 0 : 1, srgb: t.colorSpace === THREE.SRGBColorSpace ? 1 : 0 }; }
  function matiere(m, sorties, o) { const k = id(m, 'm'), base = m.isMeshBasicMaterial, b0 = o && o.userData.b && !Array.isArray(o.material) ? o.userData.b : null, d = { genre: m.userData.genre || (base ? 'lumiere' : 'defaut'), c: c3(m.color || new THREE.Color(1, 1, 1)), r: r5(m.roughness ?? 0.5), m: r5(m.metalness ?? 0), v: r5(m.clearcoat || 0), vr: r5(m.clearcoatRoughness || 0), e: base ? null : b0 ? c3(b0.e, b0.i) : c3(m.emissive || new THREE.Color(0, 0, 0), m.emissiveIntensity ?? 1), ...(coupe(o, m) ? { cul: m.side === THREE.BackSide ? -1 : 1 } : {}), o: m.transparent ? r5(m.opacity) : 1, bs: r5(m.bumpScale ?? 0), ...(m.userData.reglage || {}) };
    const M = { map: m.map, bump: m.bumpMap, normal: m.normalMap, rug: m.roughnessMap, met: m.metalnessMap, emi: m.emissiveMap, alpha: m.alphaMap }; for (const q in M) if (M[q]) d['i_' + q] = image(M[q], sorties); if (m.alphaTest) d.coupe = m.alphaTest;
    const s = JSON.stringify(d); if (dit.get(k) !== s) { dit.set(k, s); sorties.matieres[k] = d; } return k; }
  /* une surface ouverte ne se voit que d'un côté dans three.js (le mât fendu, la coupe) : Cycles, lui, montre les deux ; on le lui dit */
  const coupe = (o, m) => { if (!o || m.side === THREE.DoubleSide || m.transparent) return false; const q = o.geometry.parameters || {}; return m.side === THREE.BackSide || q.openEnded === true || (q.thetaLength !== undefined && q.thetaLength < 6.28 && o.geometry.type !== 'CircleGeometry') || (q.phiLength !== undefined && q.phiLength < 6.28) || o.userData.ouvert; };
  function forme(g, sorties) { const k = id(g, 'g'), p = g.attributes.position, v = [p.version, g.index ? g.index.version : 0, g.attributes.normal ? g.attributes.normal.version : 0, g.drawRange.start, g.drawRange.count].join(); if (dit.get(k) !== v) { dit.set(k, v); let ix = g.index ? Uint32Array.from(g.index.array) : null; const total = ix ? ix.length : p.count, a = g.drawRange.start, b = Math.min(total, a + g.drawRange.count); if (a > 0 || b < total) ix = ix ? ix.slice(a, b) : Uint32Array.from({ length: b - a }, (_, i) => a + i);
      sorties.formes[k] = { p: b64(plat(p, 3)), n: g.attributes.normal ? b64(plat(g.attributes.normal, 3)) : null, u: g.attributes.uv ? b64(plat(g.attributes.uv, 2)) : null, i: ix ? b64(ix) : null, gr: g.groups.length > 1 ? g.groups.map((x) => [x.start, x.count === Infinity ? total - x.start : x.count, x.materialIndex]) : null, c: g.attributes.color ? b64(plat(g.attributes.color, 3)) : null }; } return k; }
  const place = (o) => { const e = o.matrixWorld.elements; return Array.from(e, r5); };
  return {
    /** l'état de la scène à l'instant posé ; `avant` et `apres` posent le film un demi-obturateur plus tôt et plus tard */
    etat(poser, demi) {
      const s = { formes: {}, matieres: {}, images: {}, objets: {}, lampes: {}, camera: null }, A = new Map(), prendre = (k) => { poser(k); S.cadrer(); sc.updateMatrixWorld(true); };
      prendre(-demi); sc.traverse((o) => { if (o.isMesh || o.isLight) A.set(o, place(o)); }); const camA = [place(S.cam), S.cam.fov]; prendre(demi); const B = new Map(); sc.traverse((o) => { if (o.isMesh || o.isLight) B.set(o, place(o)); }); const camB = [place(S.cam), S.cam.fov];
      prendre(0); S.camera = { a: camA, b: camB, d: r5(S.nette ? S.cam.position.distanceTo(S.nette) : S.oeil.distanceTo(S.vise)), ouv: r5(S.ouverture || 0) }; s.camera = S.camera; { const v = { d: S.base.clone().normalize().toArray().map(r5), c: c3(S.cle.color, S.cle.intensity), j: r5(S.jour ?? 1), n: r5(S.nuit ?? 0), x: r5(S.expo ?? 1) }, j = JSON.stringify(v); if (dit.get('ciel') !== j) { dit.set('ciel', j); s.ciel = v; } }
      sc.traverse((o) => { if (o === S.sol || o === S.decor || graphique(o)) return;
        if (o.isPointLight || o.isSpotLight) { if (o.userData.maquette) return; const k = id(o, 'l'), v = visible(o) && o.intensity > 1e-4 ? { t: o.isSpotLight ? 'spot' : 'point', c: c3(o.color), f: r5(o.intensity), a: r5(o.angle || 0), p: r5(o.penumbra || 0), w: place(o), y: o.isSpotLight ? o.target.getWorldPosition(new THREE.Vector3()).toArray().map(r5) : null, ray: o.userData.rayon || 0 } : 0, j = JSON.stringify(v); if (dit.get(k) !== j) { dit.set(k, j); s.lampes[k] = v; } return; }
        if (!o.isMesh || !o.geometry.attributes.position) return; const k = id(o, 'o'); const ml = Array.isArray(o.material) ? o.material : [o.material];
        if (!visible(o) || ml.every((m) => m.visible === false || (m.transparent && m.opacity < 0.004))) { if (dit.get(k) !== '0' && dit.has(k)) { dit.set(k, '0'); s.objets[k] = 0; } return; }
        const a = A.get(o), b = B.get(o), v = { f: forme(o.geometry, s), m: ml.map((m) => matiere(m, s, o)), fl: ml[0].flatShading ? 1 : 0, w: a, w2: a.some((x, i) => x !== b[i]) ? b : 0, om: o.castShadow === false && !ml[0].transparent ? 0 : 1, nom: o.userData.nom || o.name || '' };
        if (o.isInstancedMesh) { const vi = o.instanceMatrix.version + ':' + o.count; v.inst = vi; if (dit.get(k + 'i') !== vi) { dit.set(k + 'i', vi); v.im = b64(o.instanceMatrix.array.slice(0, o.count * 16)); if (o.instanceColor) v.ic = b64(plat(o.instanceColor, 3)); } }
        const j = JSON.stringify({ ...v, im: 0, ic: 0 }); if (dit.get(k) !== j || v.im) { dit.set(k, j); s.objets[k] = v; } });
      return s; },
    /** le calque : seulement ce qui est graphique, caché par les vraies pièces quand elles sont devant */
    calque() { const vus = [], prof = this.prof || (this.prof = [THREE.FrontSide, THREE.BackSide, THREE.DoubleSide].map((side) => new THREE.MeshBasicMaterial({ colorWrite: false, side }))); let n = 0;
      sc.traverse((o) => { if (o === S.sol || o === S.decor) { vus.push([o, 'visible', o.visible]); o.visible = false; return; } if (!(o.isMesh || o.isSprite || o.isPoints || o.isLine)) return; if (graphique(o)) { if (visible(o)) n++; return; } const m = Array.isArray(o.material) ? o.material[0] : o.material; if (m.transparent && m.opacity < 0.6) { vus.push([o, 'layers', o.layers.mask]); o.layers.mask = 0; } else { vus.push([o, 'material', o.material]); o.material = prof[m.side]; } });
      if (n) { R.outputColorSpace = THREE.SRGBColorSpace; R.setRenderTarget(null); R.setClearColor(0, 0); R.autoClear = true; R.render(sc, S.cam); }
      for (const [o, q, v] of vus) if (q === 'layers') o.layers.mask = v; else o[q] = v; return n; },
  };
}
