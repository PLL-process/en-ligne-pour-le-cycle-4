// ---------------------------------------------------------------------------
// Labo SimuLab « La casquette tiendra-t-elle ? » — 3e_C7.7, séance 3 (essai prédit ep-casquette).
// Vue à la loupe : un morceau du bord du boîtier, couche par couche, sous la buse. Moteur SimuLab (MIT, @0xKapri).
// Échelle du dessin : 1 unité = 0,1 mm (une couche = 2 unités, un cordon = 4,5 unités).
// État piloté (window.EXT) : angle (45 ou 70), n (couches posées, 0 à 10), support, retire.
// ---------------------------------------------------------------------------
CARD.h = 760; VIEW.cy = 420;
const U = 10, LONG = 26, H_C = IMP.COUCHE * U, W_C = IMP.CORDON * U, NTOT = IMP.MUR + IMP.CASQ;
const VOL = 1.1;                                     // secondes pour déposer un cordon à l'écran
const MAT = {
  petg: { light: '#c9d3e3', mid: '#9fb0c9', dark: '#6f819d' },     // PETG gris-bleu, comme le boîtier
  neuf: { light: '#ffb36b', mid: '#ff8a3d', dark: '#c9611c' },     // le cordon en train d'être posé
  supp: { light: '#fbfbf6', mid: '#e6e4d8', dark: '#bdbaa8' },     // le support, plus clair
};

function etat() {
  const E = window.EXT || {};
  return { angle: E.angle ?? 45, n: E.n ?? 0, support: !!E.support, retire: !!E.retire };
}
function age() { return (MOINS_DE_MOUVEMENT || RENDER) ? 1e6 : performance.now() / 1000 - (window.EXT_T0 || 0); }

function couche(i, angle) {                          // la couche i (0 = sur le plateau) : sa place
  const k = i - IMP.MUR + 1, dx = decalageMm(angle) * U;
  const x0 = i < IMP.MUR ? 0 : k * dx;
  return { i, k: Math.max(0, k), x0, x1: x0 + W_C, z0: i * H_C, z1: (i + 1) * H_C, casq: i >= IMP.MUR };
}
// une couche de la casquette tombe-t-elle ? (ni assez posée, ni soutenue)
// support : imprimée avec des supports (elle tient) ; retire : supports arrachés ensuite (dessous velu)
const tombe = (c, E) => c.casq && !tient(E.angle) && !E.support;

function drawPlateau(G) {
  drawBox(G, new Xf(), [-6, -4, -3], [46, LONG + 4, 0], M.blk, {
    lw: 2,
    top: (cc) => { cc.fillStyle = 'rgba(255,255,255,0.06)'; for (let x = 2; x < 52; x += 4) for (let y = 2; y < LONG + 8; y += 4) { pcirc(cc, x, y, 0.35); cc.fill(); } },
  });
}
function drawSupports(G, E) {
  if (!E.support || E.retire) return;
  for (let i = IMP.MUR; i < Math.min(E.n + 1, NTOT); i++) {
    const c = couche(i, E.angle), prev = couche(i - 1, E.angle), xa = Math.max(prev.x1, c.x0), xb = c.x1;
    if (xb <= xa + 0.2) continue;
    const ztop = Math.min(c.z0 - 0.5, E.n * H_C);
    if (ztop <= 0.3) continue;
    drawBox(G, new Xf(), [xa + 0.3, 2, 0], [xb - 0.3, LONG - 2, ztop], MAT.supp, {
      lw: 1.4,
      py: (cc) => { cc.strokeStyle = 'rgba(29,32,51,0.25)'; cc.lineWidth = 0.25; for (let u = 0.8; u < xb - xa; u += 1.4) { cc.beginPath(); cc.moveTo(u, 0); cc.lineTo(u, ztop); cc.stroke(); } },
    });
  }
}
function drawCouches(G, E) {
  const A = age(), p = clamp(A / VOL);
  const last = E.n - 1;
  for (let i = 0; i < E.n; i++) {
    const c = couche(i, E.angle), enCours = i === last, L = enCours ? Math.max(0.6, p * LONG) : LONG;
    if (tombe(c, E)) continue;                        // dessinée plus bas, en fil qui pend
    drawBox(G, new Xf(), [c.x0, 0, c.z0], [c.x1, L, c.z1], enCours && p < 1 ? MAT.neuf : MAT.petg, { lw: 1.5 });
    // un dessous arraché : des fibres qui pendent (la casquette « velue » de la situation)
    if (E.retire && c.casq) {
      const prev = couche(i - 1, E.angle);
      for (let y = 2; y < LONG - 1; y += 3) for (let x = Math.max(prev.x1, c.x0) + 0.5; x < c.x1; x += 1.8)
        drawWire(G, new Xf(), [[x, y, c.z0], [x + 0.3, y + 0.4, c.z0 - 1.6 - ((x * 7 + y) % 3) * 0.5]], '#9fb0c9', { w: 0.28, n: 3 });
    }
  }
  // les couches qui tombent : le fil sort de la buse et pend dans le vide
  for (let i = IMP.MUR; i < E.n; i++) {
    const c = couche(i, E.angle); if (!tombe(c, E)) continue;
    const enCours = i === last, prog = enCours ? p : 1, xc = (c.x0 + c.x1) / 2, chute = 3 + (i - IMP.MUR) * 2.2;
    drawWire(G, new Xf(), [[xc, 0, c.z1 - 1], [xc + 1.2, LONG * 0.35, Math.max(0.6, c.z1 - 1 - chute)], [xc + 2, LONG * 0.65, Math.max(0.6, c.z1 - 2 - chute * 1.3)], [xc + 0.8, LONG, Math.max(0.6, c.z1 - 1 - chute * 0.6)]], enCours ? MAT.neuf.mid : MAT.petg.mid, { w: 1.6, prog, n: 10 });
    if (i > IMP.MUR) drawWire(G, new Xf(), [[xc - 0.5, LONG * 0.5, c.z1 - 2], [xc + 2.5, LONG * 0.55, 3], [xc + 3, LONG * 0.6, 0.4]], MAT.petg.mid, { w: 0.9, prog, n: 8 });
  }
}
function drawBuse(G, E) {
  const A = age(), p = clamp(A / VOL);
  const i = Math.max(0, E.n - 1), c = couche(i, E.angle);
  const xc = (c.x0 + c.x1) / 2, y = E.n ? Math.max(0.6, p * LONG) : 0, z = E.n ? c.z1 : 0;
  const xf = new Xf(xc, y, z + 0.6);
  drawFrustum(G, xf, [0, 0, 2.5], 'z', 1.2, 3.8, 5, M.brass, { lw: 1.8 });
  drawBox(G, xf, [-5, -3.5, 5], [5, 3.5, 10], M.steel, { lw: 1.8 });
  drawCyl(G, xf, [0, 0, 13], 'z', 1.1, 6, M.inner, { lw: 1.4 });
}
function drawLegendes(G, E) {
  // tout le texte du dessin en colonne, en haut à gauche : rien ne chevauche la pièce
  const c = G.ctx, x = CARD.x + 60, l = (s, k, taille, col) => hand(c, s, x, CARD.y + 90 + k * 78, taille, col, -0.03, 1);
  l(`casquette à ${E.angle}°`, 0, 84, '#c8372d');
  l(`décalage : ${fmtMm(decalageMm(E.angle))} mm par couche`, 1, 58, INK);
  l('une couche : 0,2 mm · un cordon : 0,45 mm', 2, 54, '#545867');
  const last = E.n > IMP.MUR ? couche(Math.min(E.n, NTOT) - 1, E.angle) : null;
  if (last && tombe(last, E)) l('dans le vide : le fil pend', 3, 66, '#c8372d');
  else if (E.support && !E.retire && last) l('les supports la portent', 3, 66, '#545867');
  else if (E.retire) l('supports arrachés : dessous velu', 3, 66, '#c8372d');
}

const DEMO = {
  num: '02', layout: 'full', fullZoom: 1.25, handle: '', plate: null, chips: null,
  params: {},
  timeline: () => ({ T: { end: 1e6 }, insts: [], byId: {}, sched: {}, total: 0, cam: camShift(fitCam([[-6, -4, 0], [46, LONG + 4, 0], [46, -4, 0], [-6, LONG + 4, 0], [0, 0, 34], [38, LONG, 34]], 0.97), 250, 30) }),
  state: (TL) => ({ cam: TL.cam, placedCount: 0 }),
  speedBadge: () => null,
  drawBays() {},
  drawScene(G) {
    const E = etat();
    drawPlateau(G);
    drawSupports(G, E);
    drawCouches(G, E);
    drawBuse(G, E);
    return new Xf();
  },
  // au téléphone (moins de 560 px), le dessin n'écrit rien : ses lettres tomberaient sous 10 px, la page écrit tout
  drawNotes(G) { if (!RENDER && window.innerWidth < 560) return; drawLegendes(G, etat()); },
};
