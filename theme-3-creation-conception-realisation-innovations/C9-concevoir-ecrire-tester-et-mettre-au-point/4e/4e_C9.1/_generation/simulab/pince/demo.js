// ---------------------------------------------------------------------------
// Labo SimuLab « La pince qui écrase » — 4e_C9.1, Bonus, défi 4 (essai prédit ep-pince).
// Une pince de robot (servomoteur, deux doigts à mousse, capteur de force sur un doigt) et un œuf, en mm.
// À gauche, deux jauges : la force réelle et la force lue par le capteur, son plafond à 20 N, et la bande où un œuf
// casse (23 à 52 N). Dessin de principe, pas une pince du commerce. Moteur SimuLab (MIT, @0xKapri).
// État piloté (window.EXT) : ferme (la pince est-elle fermée), F (force réelle, N), casse.
// ---------------------------------------------------------------------------
CARD.h = 760; VIEW.cy = 430;
const ETROIT = () => !RENDER && window.innerWidth < 560;
const OEUF = { light: '#fffaf0', mid: '#f2e2c6', dark: '#cfb48e' };
const R_OEUF = PINCE.D_OEUF / 2, H_OEUF = 57, XO = 45;

function etat() { const E = window.EXT || {}; return { ferme: !!E.ferme, F: E.F ?? 0, casse: !!E.casse }; }

// profil de l'œuf (révolution autour de l'axe vertical) : plus large un peu sous le milieu
// une ellipse un peu plus large vers le bas, échantillonnée plus serrée près des bouts pour qu'ils restent ronds
const PROFIL = (() => { const p = []; for (let i = 0; i <= 24; i++) { const t = (1 - Math.cos(Math.PI * i / 24)) / 2, r = R_OEUF * Math.sqrt(Math.max(0, 1 - Math.pow(2 * t - 1, 2))) * (1 + 0.1 * (0.5 - t)); p.push([H_OEUF * t, Math.max(0.3, r)]); } return p; })();

function doigt(G, cote, demi) {           // cote = +1 (devant, côté élève) ou -1 ; demi = demi-écart entre les mousses
  const y0 = cote * demi, ep = 6, mousse = 2.5;
  const yi = cote > 0 ? [y0 + mousse, y0 + mousse + ep] : [y0 - mousse - ep, y0 - mousse];
  drawBox(G, new Xf(), [-18, Math.min(...yi), 30], [36, Math.max(...yi), 38], M.steel, { lw: 1.6 });             // le bras
  drawBox(G, new Xf(), [36, Math.min(...yi), 16], [54, Math.max(...yi), 40], M.steel, { lw: 1.8 });             // le doigt
  const ym = cote > 0 ? [y0, y0 + mousse] : [y0 - mousse, y0];
  drawBox(G, new Xf(), [38, Math.min(...ym), 18], [52, Math.max(...ym), 38], M.inner, { lw: 1.2 });             // la mousse
  if (cote < 0) drawCyl(G, new Xf(), [45, y0 + 0.4, 28], 'y', 5.5, 0.8, M.gold, { lw: 1.2 });                  // le capteur
  if (cote < 0 && demi > R_OEUF + 5 && !ETROIT()) { const P = G.cam.p([45, y0 + 1, 40]); hand(G.ctx, 'capteur de force', P[0] - 330, P[1] - 60, 46, INK, -0.04, 1); }
}
function drawOeuf(G, E) {
  drawRevol(G, new Xf(), [XO, 0, 0], PROFIL, OEUF, { lw: 1.8, shine: 0.6 });
  if (!E.casse) return;
  // la fêlure : une ligne brisée sur la face visible, et deux éclats posés sur l'établi
  const c = G.ctx, pts = [];
  for (let i = 0; i <= 10; i++) { const z = 14 + i * 3.2, a = 0.55 + (i % 2 ? 0.16 : -0.12); pts.push(G.cam.p([XO + R_OEUF * 0.98 * Math.cos(a), R_OEUF * 0.98 * Math.sin(a), z])); }
  c.save(); c.lineJoin = 'round'; c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])));
  c.lineWidth = 5; c.strokeStyle = '#5a3d1e'; c.stroke(); c.restore();
  for (const [x, y] of [[XO + 26, 14], [XO + 30, -6]]) {
    const a = G.cam.p([x, y, 0.3]), b = G.cam.p([x + 5, y + 2, 0.3]), d = G.cam.p([x + 2, y + 6, 0.3]);
    c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.lineTo(d[0], d[1]); c.closePath(); c.fillStyle = OEUF.mid; c.fill(); c.lineWidth = 1.6; c.strokeStyle = INK; c.stroke();
  }
}
function drawJauges(c, E) {
  // deux jauges verticales, en pixels de la scène ; échelle 0 à 45 N
  const x0 = CARD.x + 70, bas = CARD.y + CARD.h - 70, H = 470, L = 70, ech = (f) => bas - Math.min(f, 45) / 45 * H;
  const lu = forceLue(E.F);
  const barre = (x, f, col, bande) => {
    c.fillStyle = '#fffdf8'; rr(c, x, bas - H, L, H, 10); c.fill();
    // la bande où un œuf casse (23 à 52 N), hachurée, dans la jauge de la force réelle
    if (bande) { c.save(); rr(c, x, bas - H, L, H, 10); c.clip(); c.fillStyle = 'rgba(229,72,77,0.22)'; c.fillRect(x, ech(45), L, ech(PINCE.CASSE_MIN) - ech(45));
      c.strokeStyle = 'rgba(200,55,45,0.45)'; c.lineWidth = 2; for (let k = -L; k < H; k += 16) { c.beginPath(); c.moveTo(x, ech(PINCE.CASSE_MIN) - k); c.lineTo(x + L, ech(PINCE.CASSE_MIN) - k - L); c.stroke(); } c.restore(); }
    if (f > 0) { c.fillStyle = col; rr(c, x + 6, ech(f), L - 12, bas - ech(f) - 6, 6); c.fill(); }
    rr(c, x, bas - H, L, H, 10); c.lineWidth = 2.5; c.strokeStyle = INK; c.stroke();
  };
  barre(x0, E.F, '#ff8a3d', true); barre(x0 + 130, lu, '#27c9bb', false);
  // le plafond du capteur, à 20 N, à travers les deux jauges
  c.save(); c.setLineDash([12, 8]); c.lineWidth = 4; c.strokeStyle = '#c8372d';
  c.beginPath(); c.moveTo(x0 - 20, ech(20)); c.lineTo(x0 + 130 + L + 20, ech(20)); c.stroke(); c.restore();
  if (ETROIT()) return;
  const t = (s, x, y, taille, col) => hand(c, s, x, y, taille, col, 0, 1);
  t('réelle', x0 - 4, bas + 40, 50, INK); t('lue', x0 + 140, bas + 40, 50, INK);
  t(`${fmtN(E.F)} N`, x0 - 2, ech(E.F) - 34, 54, '#c9611c'); t(`${fmtN(lu)} N`, x0 + 128, ech(lu) - 34, 54, '#1f9e8f');
  t('20 N : plafond du capteur', x0 + 225, ech(20), 48, '#c8372d');
  t('l\'œuf casse (23 à 52 N)', x0 + 225, ech(37), 46, '#c8372d');
}

const DEMO = {
  num: '03', layout: 'full', fullZoom: 1.25, handle: '', plate: null, chips: null,
  params: {},
  timeline: () => ({ T: { end: 1e6 }, insts: [], byId: {}, sched: {}, total: 0, cam: camShift(fitCam([[-70, -45, 0], [90, -45, 0], [90, 45, 0], [-70, 45, 0], [XO, 0, 62], [-40, 0, 45]], 0.86), 330, 30) }),
  state: (TL) => ({ cam: TL.cam, placedCount: 0 }),
  speedBadge: () => null,
  drawBays() {},
  drawScene(G) {
    const E = etat(), demi = E.ferme ? R_OEUF - Math.min(E.F, 40) / 20 : R_OEUF + 18;
    drawBox(G, new Xf(), [-70, -45, -5], [90, 45, 0], M.mat, { lw: 2 });                       // l'établi
    drawBox(G, new Xf(), [-60, -13, 0], [-20, 13, 40], M.servo, { lw: 2 });                     // le servomoteur
    drawCyl(G, new Xf(), [-40, 0, 41.5], 'z', 8, 3, M.white, { lw: 1.4 });
    doigt(G, -1, demi);                                                                         // le doigt du fond
    drawOeuf(G, E);
    doigt(G, 1, demi);                                                                          // le doigt de devant
    return new Xf();
  },
  drawNotes(G, st) {
    const E = etat();
    drawJauges(G.ctx, E);
    if (E.casse && !ETROIT()) { const p = G.cam.p([XO, 0, H_OEUF + 6]); hand(G.ctx, 'crac !', p[0] + 40, p[1] - 30, 84, '#c8372d', -0.08, 1); }
  },
};
