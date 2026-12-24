/* Quatre composants (5e_C4.1, « Quatre composants, de l'extérieur à la coupe ») : LED, résistance à couche, photorésistance, carte électronique,
   plantés dans une planche de bois, bien plus grands que nature et sans échelle commune (la page le dit).
   LA COUPE EST LE SUJET. Le plan (normale +z) part du milieu, z = 0, et recule quand l'élève pousse le curseur vers la gauche. Ce qu'il rencontre :
     z = 0       (départ, curseur à 50) : les pistes de cuivre de la carte (4) ; la piste sensible, en serpentin, entre ses deux peignes de métal (3)
     z = -0,20   (curseur vers 43)      : la puce de la LED, son fil, ses deux pattes (1) ; la couche en spirale de la résistance (2) ;
                                          sous les pistes de 3 et de 4, le support isolant, percé seulement par les pattes
     plus loin                          : le support isolant de la résistance, puis plus rien
   Donc rien à chercher pour les composants plats, il faut avancer « lentement » pour les deux ronds : c'est la consigne de la page.
   L'enveloppe de la LED est opaque, exprès (légende n°1). Aucun nom n'est écrit sur la planche : l'élève les cherche.
   Un solide fermé se bouche et se hachure. Quand l'un est DANS l'autre (la puce dans la résine), le plus au-dedans se dessine en dernier :
   l'ordre des groupes ci-dessous compte (enveloppe, puis couche, puis support, puis métal).
   Les faces parallèles au plan évitent les 101 places du curseur (tous les 0,029) : une face et le plan au même endroit feraient des points parasites.
   Unités : 1 mm de la vraie LED = 0,40 ; 1 mm de la carte = 0,20 ; `echelle` ne règle que la taille du grain des matières. */
import * as THREE from 'three';
import { atelier, V, pose, maille, garde, anneaux, revolution, prisme, resserrer, boyau, arrondi, courbe, ruban, rond, cadre } from '/objet/outils.js';

const PI = Math.PI;
export async function objet(K) {
  const { mat, hasard } = K, { Piece, Planche, M, VERNIS, RELIEF, faceCircuit, cercle, rect, ecrire, cms } = await atelier();
  const mate = garde(mat.mat), plast = garde(mat.plastique), metal = garde(mat.metal), verni = garde((c, r) => mat.peint(c, r)), gomme = garde(mat.caoutchouc), teinte = (m) => { const q = m.clone(); q.userData = { ...m.userData }; q.vertexColors = true; q.color.set('#ffffff'); return q; };
  const SOCLE = 0.42, PIED = 0.26, Z1 = -0.20, X = { del: -5.35, resistance: -1.75, ldr: 1.75, carte: 5.0 }, trous = [];                 // trous : [x, z, r] dans la planche
  const ETAIN = metal('#d2d6da', 0.34);

  /* ═════════ 1 · la LED de 5 mm : 1 mm = 0,40 ═════════ */
  const del = pose(new THREE.Group(), X.del, SOCLE + 2.2, Z1), q = 0.40, m2 = (l) => l.map(([x, y]) => [x * q, y * q]);
  { /* l'enveloppe : la collerette et son méplat (côté de la patte reliée à la cuvette), le fût, le dôme */
    const xf = -2.62, tc = Math.acos(-xf / 2.95), an = [...Array.from({ length: 61 }, (_, i) => -(PI - tc) + i / 60 * 2 * (PI - tc)), ...[1, 2, 3, 4, 5].map((j) => PI - tc + j / 6 * 2 * tc)], tourD = (R, y, plat) => an.map((a) => { const lim = xf - (R - 2.95), c = Math.cos(a), r = plat && R * c < lim - 1e-9 ? lim / c : R; return [r * c * q, y * q, r * Math.sin(a) * q]; });
    const pf = [[1.6, 0.10], [2.3, 0.02], [2.78, 0, 1], [2.9, 0.05, 1], [2.95, 0.16, 1], [2.95, 0.86, 1], [2.9, 0.97, 1], [2.8, 1.02, 1], [2.66, 1.06], [2.55, 1.16], [2.5, 1.34], [2.5, 2.6], [2.5, 4.2], [2.5, 6.05]]; for (let i = 1; i < 16; i++) { const b = i / 16 * PI / 2; pf.push([2.5 * Math.cos(b), 6.05 + 2.5 * Math.sin(b)]); }
    const coul = (y) => '#' + new THREE.Color('#7a060b').lerp(new THREE.Color('#dd1a14'), Math.min(1, Math.max(0, y / 7.6)) ** 0.8).getHexString(), l = [[[0, 0.12 * q, 0]], ...pf.map(([r, y, d]) => tourD(r, y, d)), [[0, 8.55 * q, 0]]], ci = [coul(0), ...pf.map((p) => coul(p[1])), coul(8.5)];
    /* une résine « diffusante » : un cœur mat, opaque, sous une peau claire de 0,07 mm qui prend les reflets et fonce les bords */
    const peau = mat.coque('#ff2d22', 0.3, 0.09); peau.side = THREE.FrontSide; peau.userData.reglage = { centre: 0.04, bord: 0.78, p: 2.0 }; const dehors = anneaux(l, peau, { casse: 42 }); dehors.renderOrder = 9;
    del.add(anneaux(l.map((a) => a.map(([x, y, z]) => { const h = y / q, r = Math.hypot(x, z) / q, u = Math.max(0, r - 0.07) / Math.max(r, 1e-6); return h > 6.05 ? [x * 2.43 / 2.5, (6.05 + (h - 6.05) * 2.43 / 2.5) * q, z * 2.43 / 2.5] : [x * u, Math.max(0.07, h) * q, z * u]; })), teinte(mat.mat('#ffffff', 0.85)), { couleurs: ci, casse: 42 }), dehors);
    /* les deux pattes et ce qu'elles deviennent dans la résine : une même tôle, découpée ; à gauche elle porte la cuvette, à droite elle attend le fil */
    const bas = -(2.2 + SOCLE - 0.03) / q, gauche = [[-1.52, bas], [-1.02, bas], [-1.02, -2.9], [-0.9, -2.8], [-0.9, -1.9], [-1.02, -1.8], [-1.02, 1.9], [0.3, 3.5], [0.62, 4.2], [0.62, 4.74], [-0.66, 4.74], [-1.05, 4.45], [-1.95, 4.2], [-1.95, 2.9], [-1.52, 2.3], [-1.52, -1.8], [-1.64, -1.9], [-1.64, -2.8], [-1.52, -2.9]], droite = [[1.02, bas], [1.52, bas], [1.52, -2.9], [1.64, -2.8], [1.64, -1.9], [1.52, -1.8], [1.52, 2.4], [2.05, 2.95], [2.05, 5.05], [1.9, 5.2], [1.5, 5.2], [1.36, 5.05], [1.36, 3.5], [1.02, 3.0], [1.02, -1.8], [0.9, -1.9], [0.9, -2.8], [1.02, -2.9]];
    const PLOMB = metal('#d5d9de', 0.36); del.add(prisme(m2(gauche), -0.1, 0.1, PLOMB, { b: 0.012, n: 1 }), prisme(m2(droite), -0.1, 0.1, PLOMB, { b: 0.012, n: 1 }));
    del.add(revolution([[0, 4.5], [0.62, 4.5], [1.0, 4.9], [1.2, 5.45], [1.2, 5.62], [1.06, 5.62], [0.62, 4.98], [0, 4.98]].map(([r, y]) => [r * q, y * q]), PLOMB, { n: 40, casse: 30 }));
    /* la puce, au fond de la cuvette, et le fil d'or qui la relie à l'autre patte */
    del.add(prisme(m2([[-0.42, 4.97], [0.42, 4.97], [0.42, 5.37], [-0.42, 5.37]]), -0.17, 0.17, plast('#ffb21e', 0.35), { b: 0.008, n: 1 }));
    const or = metal('#f0c24a', 0.25), arc = courbe([[0, 5.36, 0], [0.03, 5.85, 0], [0.34, 6.3, 0], [0.86, 6.32, 0], [1.34, 5.95, 0], [1.62, 5.45, 0], [1.72, 5.16, 0]], 26), f = boyau(arc.map((p) => p.multiplyScalar(q)), 0.040, or, { cotes: 10 }); f.scale.z = 1.7; del.add(f, pose(revolution([[0, -0.03], [0.075, -0.02], [0.085, 0.02], [0.05, 0.06], [0, 0.065]], or, { n: 16 }), 0, 5.38 * q, 0));
    for (const x of [-1.27, 1.27]) trous.push([X.del + x * q, Z1, 0.155]); }

  /* ═════════ 2 · la résistance à couche : 1 000 ohms (brun, noir, rouge, puis or) ═════════ */
  const RC = 0.340, RF = 0.435, YR = SOCLE + 2.35, resistance = pose(new THREE.Group(), X.resistance, YR, Z1 - (RC + 0.012));
  { /* la peinture : un solide plein, renflé aux deux bouts ; les anneaux sont peints dessus */
    const fond = '#dcb787', bandes = [[-1.06, 0.105, '#6b3416'], [-0.44, 0.092, '#16171b'], [0.0, 0.092, '#c3241c']], r0 = (x) => { const a = Math.abs(x), l = [[0, 0.535], [0.55, 0.538], [0.72, 0.556], [0.86, 0.596], [0.98, 0.622], [1.08, 0.628], [1.2, 0.618], [1.31, 0.592], [1.40, 0.538], [1.465, 0.452], [1.505, 0.345], [1.53, 0.24], [1.56, 0.168], [1.66, 0.137]]; let i = 0; while (i < l.length - 2 && a > l[i + 1][0]) i++; const [p, u] = l[i], [s, v] = l[i + 1]; return u + (v - u) * Math.min(1, (a - p) / (s - p)); }, r = hasard(9);
    const xs = [...new Set([-1.66, -1.56, -1.53, -1.505, -1.465, -1.435, -1.40, -1.36, -1.31, -1.26, -1.2, -1.14, -1.08, -0.98, -0.92, -0.86, -0.8, -0.72, -0.64, -0.55, -0.28, 0.28, 0.55, 0.64, 0.72, 0.8, 0.86, 0.92, 0.98, 1.08, 1.14, 1.2, 1.26, 1.31, 1.36, 1.40, 1.435, 1.465, 1.505, 1.53, 1.56, 1.66])], pts = xs.map((x) => [x, fond]);
    let l = pts; for (const [x, d, c] of bandes) l = [...l.filter(([u]) => u < x - d - 0.004), [x - d, fond], [x - d, c, 0.004], [x - d + 0.012, c, 0.008], ...l.filter(([u]) => u > x - d + 0.02 && u < x + d - 0.02).map(([u]) => [u, c, 0.008]), [x + d - 0.012, c, 0.008], [x + d, c, 0.004], [x + d, fond], ...l.filter(([u]) => u > x + d + 0.004)];
    const pf = [[0, -1.66, fond], ...l.map(([x, c, e = 0]) => [r0(x) + e, x, c]), [0, 1.66, fond]], peinture = teinte(mat.peint('#ffffff', 0.3)); const vague = (g) => { const a1 = r() * 6, a2 = r() * 6, a3 = r() * 6; return (a) => g * (0.6 * Math.sin(a + a1) + 0.5 * Math.sin(2 * a + a2) + 0.35 * Math.sin(5 * a + a3)); }, ondes = pf.map(([, , c], j) => (c !== fond || (pf[j - 1] && pf[j - 1][2] !== c) || (pf[j + 1] && pf[j + 1][2] !== c)) ? j : -1), bord = {}; pf.forEach((p, j) => { if (ondes[j] < 0) return; const k = p[1].toFixed(2).replace('-0.00', '0.00'); bord[j] = bord[k] || (bord[k] = vague(0.008)); }); resistance.add(revolution(pf, peinture, { n: 56, axe: 'x', casse: 45, onde: (a, j) => bord[j] ? bord[j](a) : 0 }));
    /* l'anneau doré : une vraie poudre de métal, posée sur la peinture (une bague ouverte : elle n'a rien à montrer dans la coupe) */
    resistance.add(revolution([0.955, 0.965, 1.01, 1.06, 1.11, 1.155, 1.165].map((x, i) => [r0(x) + (i % 6 ? 0.009 : 0.001), x]), metal('#d0a045', 0.38), { n: 56, axe: 'x', ouvert: true, onde: (a) => 0.008 * (0.7 * Math.sin(a + 1.9) + 0.5 * Math.sin(3 * a + 4.1)) }));
    /* la couche résistive : deux bagues au bout, et entre elles un ruban qui tourne cinq fois (le laser a creusé le vide entre les tours) */
    const couche = mate('#3a2a25', 0.62), bague = (a, b) => revolution([[RC, a], [RF, a], [RF, b], [RC, b]], couche, { n: 48, axe: 'x', boucle: true }); resistance.add(bague(-1.29, -0.985), bague(0.985, 1.29));
    const TOURS = 5, L = 0.93, lar = 2 * L / TOURS * 0.70, N = 48 * TOURS, helice = Array.from({ length: N + 1 }, (_, i) => { const t = i / N, a = PI + t * TOURS * 2 * PI, x = -L + 2 * L * t; return [[RC, -1], [RF, -1], [RF, 1], [RC, 1]].map(([R, s]) => [x + s * lar / 2, Math.sin(a) * R, Math.cos(a) * R]); }); resistance.add(anneaux(helice, couche));
    /* le support isolant : un bâtonnet de céramique */
    resistance.add(revolution([[0, -1.3], [RC - 0.012, -1.3], [RC, -1.288], [RC, 1.288], [RC - 0.012, 1.3], [0, 1.3]], mate('#f4f0e6', 0.7), { n: 48, axe: 'x' }));
    /* les deux capuchons serrés sur la couche, et les pattes soudées dessus */
    const XP = 2.0; for (const s of [-1, 1]) { resistance.add(revolution([[0, 1.42], [0.455, 1.42], [0.5, 1.37], [0.5, 1.0], [RF, 1.0], [RF, 1.31], [0, 1.31]].map(([a, h]) => [a, h * s]), ETAIN, { n: 48, axe: 'x' }), boyau(arrondi([[s * 1.38, 0, 0], [s * XP, 0, 0], [s * XP, -(YR - 0.03), 0]], 0.30, 9), 0.128, ETAIN, { cotes: 18 })); trous.push([X.resistance + s * XP, resistance.position.z, 0.148]); } }

  /* ═════════ 3 · la photorésistance ═════════ */
  const YL = SOCLE + 3.15, ldr = pose(new THREE.Group(), X.ldr, YL, 0), E = 0.045;
  { const RA = 0.985, W = 0.118; /* le serpentin : sept passages, de haut en bas ; il sépare le disque en deux peignes de métal */
    ldr.add(revolution([[0, -E - 0.43], [1.04, -E - 0.43], [1.09, -E - 0.38], [1.1, -E - 0.33], [1.1, -E - 0.05], [1.09, -E - 0.015], [1.06, -E], [0, -E]], mate('#e9dcc0', 0.62), { n: 72, axe: 'z', casse: 30 }));
    const ligne = [[0, RA + 0.05]]; for (let i = 0; i < 7; i++) { const y = 0.78 - i * 0.26, x = i === 0 ? 0 : (i % 2 ? 1 : -1) * (i === 1 || i === 6 ? 0.40 : 0.57); if (i === 0) ligne.push([0, y]); else ligne.push([x, 0.78 - (i - 1) * 0.26], [x, y]); } ligne.push([0, -0.78], [0, -RA - 0.05]);
    const C = arrondi(ligne.map(([x, y]) => [x, y, 0]), 0.13, 8), bord = (s) => C.map((p, i) => { const t = C[Math.min(C.length - 1, i + 1)].clone().sub(C[Math.max(0, i - 1)]).normalize(); return [p.x - t.y * s * W / 2, p.y + t.x * s * W / 2]; }).filter(([x, y], i, l) => Math.hypot(x, y) < RA || i === 0 || i === l.length - 1).map((p, i, l) => { if (i && i < l.length - 1) return p; const s2 = Math.sign(p[1]); return [p[0], s2 * Math.sqrt(RA * RA - p[0] * p[0])]; });
    const D = bord(1), G = bord(-1), tourne = (l, sens) => { const [f, e] = [l[l.length - 1], l[0]], a = Math.atan2(f[1], f[0]); let b = Math.atan2(e[1], e[0]); if (sens > 0 && b < a) b += 2 * PI; if (sens < 0 && b > a) b -= 2 * PI; const n = 40; return [...l, ...Array.from({ length: n - 1 }, (_, i) => { const t = a + (b - a) * (i + 1) / n; return [Math.cos(t) * RA, Math.sin(t) * RA]; })]; };
    const cds = plast('#c9501a', 0.5), peigne = metal('#ccd0d5', 0.42); ldr.add(prisme([...D, ...G.slice().reverse()], -E, E - 0.02, cds, { casse: 40 }));
    ldr.add(prisme(tourne(D, 1), -E, E, peigne, { casse: 40 }), prisme(tourne(G, -1), -E, E, peigne, { casse: 40 }));
    /* les deux pattes : chacune traverse le support et finit par un point de soudure sur son peigne */
    for (const s of [-1, 1]) { ldr.add(boyau(arrondi([[s * 0.80, 0, E], [s * 0.80, 0, -E - 0.42 - 0.30], [s * 0.80, -(YL - 0.03), -E - 0.72]], 0.17, 8), 0.074, ETAIN, { cotes: 14 }), pose(revolution([[0, 0.055], [0.05, 0.05], [0.095, 0.03], [0.125, 0]], ETAIN, { n: 20, axe: 'z', ouvert: true }), s * 0.80, 0, E)); trous.push([X.ldr + s * 0.80, -E - 0.72, 0.095]); }
    /* le vernis transparent qui la protège */
    const v = mat.verre('#fff6e2', 0.1); v.userData.reglage = { centre: 0.03, bord: 0.34, p: 2.2 }; const vernis = revolution([[1.108, -0.30], [1.118, -0.12], [1.112, 0.0], [1.07, 0.08], [0.96, 0.125], [0.7, 0.165], [0.35, 0.185], [0, 0.19]], v, { n: 64, axe: 'z', ouvert: true, casse: 60 }); vernis.renderOrder = 8; ldr.add(vernis); }

  /* ═════════ 4 · la carte électronique : 15 × 18,5 mm, 1 mm = 0,20 ═════════ */
  const k = 0.20, W = 15, H = 18.5, carte = pose(new THREE.Group(), X.carte - W * k / 2, SOCLE - 0.14, 0);
  { const P = (x, y) => [x * k, y * k], piste = [ /* ce que chaque piste relie est écrit à droite : aucune ne se croise */
      ['5v', 0.95, [[4.46, 16.2], [4.46, 13.6], [5.095, 12.97], [5.095, 12.3]]], ['5v', 0.8, [[4.46, 14.2], [2.6, 12.34], [2.6, 11.55]]], ['5v', 0.7, [[2.6, 11.55], [1.25, 10.2], [1.25, 8.6], [2.6, 7.25]]],      // prise → puce, C1, R1
      ['reset', 0.55, [[2.6, 5.15], [4.2, 5.15], [5.095, 6.045], [5.095, 6.9]]],                                                                                                        // R1 → puce
      ['sig', 0.55, [[7.0, 16.2], [7.0, 13.95], [6.365, 13.315], [6.365, 12.3]]],                                                                                                       // prise → puce
      ['led', 0.55, [[7.635, 12.3], [7.635, 13.35], [8.25, 13.965], [10.6, 13.965], [12.2, 12.365], [12.2, 11.55]]], ['ld2', 0.55, [[12.2, 9.45], [12.2, 7.25]]],                        // puce → R2 → voyant
      ['gnd', 0.95, [[9.54, 16.2], [10.35, 15.39], [11.7, 15.39], [13.75, 13.34], [13.75, 4.3], [12.6, 3.15], [10.0, 3.15], [8.905, 4.245], [8.905, 6.9]]], ['gnd', 0.7, [[12.2, 5.15], [12.2, 3.15]]], ['gnd', 0.7, [[2.6, 9.45], [8.1, 9.45], [8.905, 8.645], [8.905, 6.9]]],      // la masse : prise, voyant, puce, C1
      ['p2', 0.45, [[6.365, 6.9], [6.365, 5.0], [5.7, 4.335], [5.7, 3.3]]], ['p3', 0.45, [[7.635, 6.9], [7.635, 5.0], [7.5, 4.6], [7.5, 3.3]]], ['p5', 0.45, [[8.905, 12.3], [10.0, 12.3], [10.5, 11.8], [10.5, 10.6]]]];     // trois points d'essai
    const pas = [];  const plot = (x, y, w, h, net) => pas.push({ x, y, w, h, net, face: 0 }), trou = (x, y, d, r, net, o = {}) => pas.push({ x, y, w: d, h: d, trou: r, net, face: 2, ...o });
    ['reset', 'p2', 'p3', 'gnd'].forEach((n, i) => plot(5.095 + i * 1.27, 6.9, 0.72, 1.6, n)); ['5v', 'sig', 'led', 'p5'].forEach((n, i) => plot(5.095 + i * 1.27, 12.3, 0.72, 1.6, n)); for (const [x, y, a, b] of [[2.6, 10.5, 'gnd', '5v'], [2.6, 6.2, 'reset', '5v'], [12.2, 10.5, 'ld2', 'led'], [12.2, 6.2, 'gnd', 'ld2']]) { plot(x, y - 1.05, 1.4, 1.1, a); plot(x, y + 1.05, 1.4, 1.1, b); }
    trou(4.46, 16.2, 1.75, 0.5, '5v', { carre: 1 }); trou(7.0, 16.2, 1.75, 0.5, 'sig'); trou(9.54, 16.2, 1.75, 0.5, 'gnd'); for (const [x, y, n] of [[5.7, 3.3, 'p2'], [7.5, 3.3, 'p3'], [10.5, 10.6, 'p5']]) trou(x, y, 1.15, 0.28, n);
    const fix = [[1.75, 16.75, 1.0], [13.25, 16.75, 1.0]], ct = cadre(0, 0, W, H, 0.6, 5);
    /* le support isolant : une plaque pleine, percée ; puis le cuivre, posé dessus */
    carte.add(resserrer(prisme(ct.map(([x, y]) => P(x, y)), -E - 0.30, -E, mate('#c8bf83', 0.7), { trous: [...fix.map(([x, y, r]) => rond(r * k, 24, x * k, y * k)), ...pas.filter((p) => p.trou).map((p) => rond(p.trou * k, 14, p.x * k, p.y * k))] }), 0.45));
    const CUIVRE = metal('#c9703a', 0.34); for (const [, l, pts] of piste) carte.add(prisme(ruban(pts.map(([x, y]) => P(x, y)), l * k), -E, E, CUIVRE)); for (const p of pas) carte.add(prisme(p.trou && !p.carre ? rond(p.w / 2 * k, 24, p.x * k, p.y * k) : cadre((p.x - p.w / 2) * k, (p.y - p.h / 2) * k, (p.x + p.w / 2) * k, (p.y + p.h / 2) * k, 0.012, 2), -E, E, CUIVRE));
    /* le vernis vert et ce qui est imprimé dessus : une image, avec le relief des pistes ; un mince rebord vert ferme la tranche */
    VERNIS.nu = { fond: '#0a5a37', plan: '#0a5a37', piste: '#1d9560', blanc: '#eef5ef' }; RELIEF.plan = RELIEF.fond = '#606060'; RELIEF.piste = '#8c8c8c';                             // cette carte n'a pas de plan de masse : rien que ses pistes
    const s = { W, H, contour: ct, trous: fix, pastilles: pas, traits: piste.map(([net, l, pts]) => ({ face: 0, l, net: net === 'gnd' ? 'masse' : net, pts })), vias: [], vernis: 'nu', encreDessous: (g) => { ecrire(g, 'CARTE  A1', 7.5, 9.4, 1.5, { e: 0.15 }); }, encre: (g) => { const mot = (t, x, y, h, o) => ecrire(g, t, x, H - y, h, { e: 0.15, ...o }), cad = (x, y, w, h, r = 0.25) => { g.lineWidth = 0.16; g.beginPath(); g.roundRect(x - w / 2, H - y - h / 2, w, h, r); g.stroke(); };
      cad(7, 9.6, 5.5, 3.3, 0.15); g.beginPath(); g.arc(4.0, H - 7.6, 0.2, 0, 7); g.fill(); for (const [x, y] of [[2.6, 10.5], [2.6, 6.2], [12.2, 10.5], [12.2, 6.2]]) cad(x, y, 1.95, 3.85); cad(7, 16.2, 8.0, 2.2, 0.3);
      mot('C1', 0.72, 11.9, 0.95, { r: 90 }); mot('R1', 0.72, 5.4, 0.95, { r: 90 }); mot('R2', 12.2, 13.15, 0.95); mot('D1', 12.2, 3.6, 0.95); mot('+', 2.3, 16.2, 1.2); mot('S', 5.85, 14.6, 1.0); mot('-', 11.75, 16.45, 1.2); } };
    const dessus = new THREE.Group(); dessus.rotation.x = PI / 2; dessus.scale.setScalar(k * 100); dessus.position.z = E + 0.006; carte.add(dessus); const pc = (nom, f, grain = 5) => { const p = new Piece(nom, undefined, grain); f(p); const g = p.fin(); dessus.add(g); return g; }, z = (l) => l.map(([x, y]) => [x, -y, 0, 0]), T = [...fix.map(([x, y, r]) => cercle(24, r, x, y)), ...pas.filter((p) => p.trou).map((p) => cercle(12, p.trou, p.x, p.y))].map((c) => c.map(([x, y]) => [x, -y, 0, 0]));
    const [face] = faceCircuit(s, 0, 1536); pc('vernis', (p) => { p.de(face.m).coiffe(z(ct), 0, 0, 1, (x, y) => face.uv(x, -y), T); });
    const vert = verni('#0d5a36', 0.4); carte.add(anneaux([[ct, E + 0.006], [ct, -E]].map(([c, h]) => c.map(([x, y]) => [x * k, y * k, h])), vert, { ouvert: true, casse: 30 }));
    const [revers] = faceCircuit(s, 1, 640); pc('dos', (p) => { p.de(revers.m).coiffe(z(ct), 0, -0.404 / k, -1, (x, y) => revers.uv(x, -y), T); });

    /* les composants : un corps plein, ses pattes ; dans la puce noire, les pattes se rejoignent autour d'un petit carré de silicium */
    const pl = new Planche(512, 40), en = (p, x, y, f, a = 0) => p.dans(x, 0, -y, f, a * PI / 180);
    pc('puce', (p) => en(p, 7.0, 9.6, () => { const w = 4.9, d = 3.9; p.de(M('noir')).prisme(rect(w, d, 0.22, 2), 0.16, 1.6, 0.16, 0.1); const uv = pl.zone(4.5, 3.4, '#1f2125', (g) => { g.strokeStyle = g.fillStyle = '#c3c6ca'; ecrire(g, 'MC-08', 0, -0.5, 0.95, { e: 0.13 }); ecrire(g, '5E  C4', 0, 0.85, 0.62, { e: 0.13 }); g.lineWidth = 0.07; g.beginPath(); g.arc(-1.85, 1.2, 0.24, 0, 7); g.stroke(); }); p.de(pl.mate).coiffe(rect(4.5, 3.4, 0.1), 0, 1.606, 1, uv); }));
    pc('pattes', (p) => en(p, 7.0, 9.6, () => { const S = p.de(M('etain')), d = 3.9; for (const a of [1, -1]) for (let i = 0; i < 4; i++) p.dans((i - 1.5) * 1.27, 0, 0, () => S.patte([[1.22, 0.86], [d / 2 + 0.3, 0.86, 0.16], [d / 2 + 0.56, 0.12, 0.16], [d / 2 + 1.2, 0.12]], 0.46, 0.2), a * PI / 2); S.bloc(0, 0.70, 0, 2.3, 0.14, 1.7, 0.03); for (const a of [1, -1]) for (let i = 0; i < 4; i++) S.boudin([[(i - 1.5) * 0.42, 1.10, a * 0.42], [(i - 1.5) * 0.7, 1.22, a * 0.72], [(i - 1.5) * 1.15, 1.10, a * 1.2], [(i - 1.5) * 1.25, 0.96, a * 1.42]].map((v) => V(...v)), 0.055, 5); }));
    pc('silicium', (p) => en(p, 7.0, 9.6, () => p.de(plast('#5b4a8f', 0.3)).bloc(0, 0.84, 0, 1.6, 0.24, 1.15, 0.03)));
    const res = (v) => pl.zone(1.3, 1.2, '#1b1c1f', (g) => { g.strokeStyle = '#ecece8'; ecrire(g, v, 0, 0, 0.55, { e: 0.14, pas: 1.6 }); }), u103 = res('103'), u331 = res('331');
    pc('composants', (p) => { en(p, 2.6, 6.2, () => cms(p, pl, 'r', { uv: u103 }), 90); en(p, 12.2, 10.5, () => cms(p, pl, 'r', { uv: u331 }), 90); en(p, 2.6, 10.5, () => cms(p, pl, 'c'), 90); en(p, 12.2, 6.2, () => cms(p, pl, 'l', { m: plast('#cfe9d2', 0.2) }), 90); });
    /* la prise : trois broches coudées, soudées dans leurs trous, qui montent au-dessus de la carte */
    pc('prise', (p) => { p.de(M('noir')).bloc(7.0, 0, -18.55, 7.6, 2.5, 2.5, 0.25); const S = p.de(M('etain')); for (const x of [4.46, 7.0, 9.54]) { S.tourner(cercle(16, 0, x, -16.2), [[0.95, 0.02, 0.5, 0.86], [0.62, 0.35, 0.75, 0.66], [0.42, 0.85, 0.85, 0.5], [0.3, 1.0, 0.6, 0.8], [0, 1.02, 0, 1]]); } });
    for (const x of [4.46, 7.0, 9.54]) carte.add(boyau(arrondi([[x * k, 16.2 * k, -E - 0.42], [x * k, 16.2 * k, E + 0.265], [x * k, 25.3 * k, E + 0.265]], 0.10, 5), 0.062, metal('#e3bb62', 0.3), { cotes: 4, casse: 30 })); }

  /* ═════════ la planche : du chêne clair, sur quatre patins de caoutchouc ; une bague de laiton à chaque trou ═════════ */
  const X0 = -6.95, X1 = 6.95, TAS = gomme('#26282c'), ZP = 1.45, decor = new THREE.Group(), fente = [X.carte - W * k / 2 - 0.02, -E - 0.33, X.carte + W * k / 2 + 0.02, E + 0.035];
  { const p = prisme(cadre(X0, -ZP, X1, ZP, 0.16, 6), 0, SOCLE, mat.bois('#d3a56c'), { b: 0.035, n: 3, trous: [...trous.map(([x, z, r]) => rond(r, 20, x, -z)), cadre(fente[0], -fente[3], fente[2], -fente[1], 0.02, 2)] }); p.rotation.x = -PI / 2; decor.add(p, ...[-6.2, 6.2].flatMap((x) => [-1.05, 1.05].map((z) => pose(revolution([[0, -PIED], [0.19, -PIED], [0.215, -PIED + 0.03], [0.245, -0.02], [0.245, 0], [0, 0]], TAS, { n: 32 }), x, 0, z))));
    const laiton = metal('#c9a04c', 0.3); for (const [x, z, r] of trous) decor.add(pose(revolution([[r - 0.004, -0.08], [r - 0.002, 0.012], [r + 0.02, 0.026], [r + 0.06, 0.022], [r + 0.075, 0]], laiton, { n: 28, ouvert: true, envers: true, casse: 60 }), x, SOCLE, z)); }

  return {
    pieces: { del, resistance, ldr, carte }, decor,
    /* les numéros restent visibles pendant la coupe : ils visent des points en retrait (z < -0,3), que le plan n'atteint qu'à la fin */
    reperes: { del: [X.del + 0.62, SOCLE + 2.2 + 3.1, -0.45], resistance: [X.resistance + 0.55, YR + 0.42, Z1 - 0.45], ldr: [X.ldr + 0.78, YL + 0.74, -0.40], carte: [X.carte + 0.90, SOCLE - 0.14 + 3.42, -0.34] },
    direction: [0.26, 0.40, 1.6], sol: -PIED, echelle: 3, dessous: false, coupe: [0, 0, 1], cuisson: { finesse: 0.07, max: 110000 },
    vues: { del: { de: [0.16, 0.24, 1], k: 0.62, vers: [X.del, SOCLE + 2.2 + 1.65, Z1] }, resistance: { de: [0.12, 0.26, 1], k: 0.62, vers: [X.resistance, YR - 0.15, -0.3] }, ldr: { de: [0.14, 0.16, 1], k: 0.62, vers: [X.ldr, YL - 0.15, 0] }, carte: { de: [0.18, 0.2, 1], k: 0.95 } },
  };
}
