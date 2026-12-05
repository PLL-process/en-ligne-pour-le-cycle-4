// ---------------------------------------------------------------------------
// Labo SimuLab « D'où vient le nombre d ? » — 3e_C9.1, TP mBot2, séance 2 (essai prédit ep-mbot-echo).
// Dessin isométrique en code (moteur SimuLab, MIT, @0xKapri) ; piloté par la page : l'état arrive par
// postMessage (window.EXT), le temps ne sert qu'à faire voyager le son (sauf « moins de mouvement »).
// Robot : dessin de principe d'un mBot2 (châssis bleu, CyberPi, capteur à ultrasons à deux « yeux »), pas une
// reproduction de la marque. Repère : x vers le robot (le mur à x = 0), y vers l'avant-gauche, z vers le haut, en cm.
// ---------------------------------------------------------------------------
CARD.h = 760; VIEW.cy = 430;                  // carte plus basse : pas de panneaux en bas, le dessin au milieu
const LAB = { MUR_H: 13, Z_SON: 6.4, OEIL: 2.1, VOL: 1.5 };   // VOL : secondes pour un trajet du son à l'écran
const COUL = { aller: '#1f9e8f', retour: '#e0457f', zone: 'rgba(229,72,77,', vert: '#2fbf71', orange: '#f59e0b', calc: '#c8372d' };

// au téléphone (moins de 560 px), le dessin n'écrit rien : la page écrit tout en HTML sous lui
const ETROIT = () => !RENDER && window.innerWidth < 560;
function etat() {
  const E = window.EXT || {};
  return { d: E.d ?? 20, seuil: E.seuil ?? 15, phase: E.phase || 'pret', led: E.led || 'aucune', mvt: E.mvt || '' };
}
// âge de l'état en secondes : l'animation du son ; « moins de mouvement » ou rendu fixe = image finale tout de suite
function age() {
  if (MOINS_DE_MOUVEMENT || RENDER) return 1e6;
  return performance.now() / 1000 - (window.EXT_T0 || 0);
}

function drawPiste(G, E) {
  const plan = rrPlan(-8, -15, 46, 21, 3, 6), z0 = -1.6, P = (q) => G.cam.p(q), c = G.ctx;
  pathPts(c, hull(plan.map(([x, y]) => P([x + 2.6, y - 0.9, z0])).concat(plan.map(([x, y]) => P([x, y, z0]))))); c.fillStyle = SHADOW_FLOOR; c.fill();
  drawPrism(G, new Xf(), plan, z0, 0, M.mat, {
    lw: 2.2,
    top: (cc, sp) => {
      // quadrillage léger
      cc.lineWidth = 0.06;
      for (let x = -5; x < 45; x += 5) { cc.strokeStyle = x % 10 === 0 ? 'rgba(60,64,110,0.13)' : 'rgba(60,64,110,0.06)'; cc.beginPath(); cc.moveTo(x, -13); cc.lineTo(x, 19); cc.stroke(); }
      for (let y = -10; y < 20; y += 5) { cc.strokeStyle = y % 10 === 0 ? 'rgba(60,64,110,0.13)' : 'rgba(60,64,110,0.06)'; cc.beginPath(); cc.moveTo(-6, y); cc.lineTo(44, y); cc.stroke(); }
      // zone « trop près » : d < SEUIL
      const s = E.seuil;
      cc.save(); prect(cc, 0, -9, s, 18); cc.clip();
      cc.fillStyle = COUL.zone + '0.10)'; cc.fillRect(0, -9, s, 18);
      cc.strokeStyle = COUL.zone + '0.30)'; cc.lineWidth = 0.25;
      for (let k = -20; k < 60; k += 1.6) { cc.beginPath(); cc.moveTo(k, -9); cc.lineTo(k - 18, 9); cc.stroke(); }
      cc.restore();
      prect(cc, 0, -9, s, 18); cc.setLineDash([0.9, 0.6]); sp(2.2, 'rgba(229,72,77,0.95)'); cc.setLineDash([]);
      // la règle graduée, côté élève : 0 au mur
      cc.fillStyle = '#ffffff'; prect(cc, -0.6, 10, 41.2, 4.2, 0.5); cc.fill(); sp(1.6);
      for (let k = 0; k <= 40; k++) {
        const L = k % 10 === 0 ? 1.8 : k % 5 === 0 ? 1.2 : 0.6, chaud = k === E.d;
        cc.beginPath(); cc.moveTo(k, 10); cc.lineTo(k, 10 + L); sp(k % 10 === 0 ? 1.6 : 0.9, chaud ? COUL.calc : INK);
        if (k % 10 === 0 && !ETROIT()) ptxt(cc, String(k), k, 12.6, 2.4, INK, 700, 'center');
      }
      if (!ETROIT()) ptxt(cc, 'cm', 41.8, 12.4, 1.8, INK, 700, 'left');
      // repère de la mesure sur la règle
      cc.fillStyle = COUL.calc; cc.beginPath(); cc.moveTo(E.d, 9.8); cc.lineTo(E.d - 0.9, 8.3); cc.lineTo(E.d + 0.9, 8.3); cc.closePath(); cc.fill(); sp(1.2);
      // flèche de mouvement, côté élève
      if (E.mvt) {
        const av = E.mvt === 'avance', x0 = av ? E.d + 15 : E.d + 2, x1 = av ? E.d + 2 : E.d + 15, col = av ? COUL.vert : COUL.orange, dir = Math.sign(x1 - x0);
        cc.beginPath(); cc.moveTo(x0, 17); cc.lineTo(x1 - dir * 2.2, 17); sp(9, col);
        cc.fillStyle = col; cc.beginPath(); cc.moveTo(x1, 17); cc.lineTo(x1 - dir * 3, 15.2); cc.lineTo(x1 - dir * 3, 18.8); cc.closePath(); cc.fill(); sp(1.4);
      }
    },
  });
}

function drawMur(G) {
  drawBox(G, new Xf(), [-5, -14, 0], [0, 20, LAB.MUR_H], M.steel, {
    lw: 2.2,
    px: (cc) => { if (!ETROIT()) ptxt(cc, 'MUR', 7.5, LAB.MUR_H * 0.5, 5.6, 'rgba(29,32,51,0.85)', 700, 'center'); },
  });
}

// mBot2 de principe, face au mur (lacet π : son avant regarde vers −x)
function drawRobot(G, E) {
  const xf = new Xf(E.d, 0, 0, Math.PI);
  const led = { aucune: M.inner, vert: M.ledG, orange: { light: '#ffc07a', mid: '#f59e0b', dark: '#b86f00' } }[E.led] || M.inner;
  for (const sy of [1, -1]) drawCyl(G, xf, [-10, sy * 7.6, 3.2], 'y', 3.2, 1.9, M.tire);
  drawBox(G, xf, [-16, -6.4, 1.6], [-1.2, 6.4, 6.2], M.pcbS, { lw: 2 });
  for (const sy of [1, -1]) drawCyl(G, xf, [-10, sy * 8.7, 3.2], 'y', 1.7, 0.4, M.servo);
  // CyberPi sur le dessus : son écran et sa barre de cinq lumières
  drawBox(G, xf, [-13.5, -4.2, 6.2], [-4.5, 4.2, 7.4], M.pcbK, {
    lw: 1.8,
    top: (cc, sp) => {
      cc.fillStyle = '#20324d'; prect(cc, 2.2, 1.4, 4.6, 5.4, 0.4); cc.fill(); sp(1.2);
      for (let i = 0; i < 5; i++) { cc.fillStyle = rgbCss(hexRgb(led.mid)); pcirc(cc, 0.9, 0.9 + i * 1.65, 0.55); cc.fill(); sp(1); }
    },
  });
  // le capteur à ultrasons : un support et deux « yeux » (l'un émet, l'autre écoute)
  drawBox(G, xf, [-1.6, -4.4, 4.2], [-0.2, 4.4, 8.6], M.blk, { lw: 1.8 });
  for (const sy of [1, -1]) {
    drawCyl(G, xf, [0.4, sy * LAB.OEIL, LAB.Z_SON], 'x', 1.55, 1.2, M.steel);
    drawCyl(G, xf, [1.05, sy * LAB.OEIL, LAB.Z_SON], 'x', 0.95, 0.1, M.inner, { lw: 1.2 });
  }
}

// un paquet de trois fronts d'onde (arcs dans le plan du son)
function paquet(G, cx, cy, s, a0, a1, col, xmin, xmax, alpha = 1) {
  for (let k = 0; k < 3; k++) {
    const r = s - k * 1.3; if (r <= 0.3) continue;
    const pts = arcPts(G, cx, cy, LAB.Z_SON, r, a0, a1, 20).filter((p, i, arr) => true);
    // garder l'arc entre le mur et le capteur
    const xs = [cx + r * Math.cos((a0 + a1) / 2)];
    if (xs[0] < xmin - 0.5 || xs[0] > xmax + 0.5) continue;
    strokeArc(G.ctx, pts, col, k === 0 ? 7 : 5, alpha * (k === 0 ? 1 : 0.75));
  }
}
function drawSon(G, E, TL) {
  const d = E.d, A = age(), ouv = (16 * Math.PI) / 180, em = [d, LAB.OEIL];
  const c = G.ctx, ph = E.phase;
  if (ph === 'pret') return;
  if (ph === 'aller') {
    const s = d * clamp(A / LAB.VOL);
    paquet(G, em[0], em[1], s, Math.PI - ouv, Math.PI + ouv, COUL.aller, 0, d);
  }
  if (ph === 'retour') {
    paquet(G, em[0], em[1], d, Math.PI - ouv, Math.PI + ouv, COUL.aller, 0, d, 0.35);
    const s = d + d * clamp(A / LAB.VOL);                 // le front revient du mur : centre miroir en x = −d
    paquet(G, -d, em[1], s, -ouv, ouv, COUL.retour, 0, d);
  }
  if (ph === 'calcul') {
    // les deux trajets, en flèches : l'aller au-dessus, le retour au-dessous
    const fl = (x0, x1, y, col) => {
      const a = G.cam.p([x0, y, LAB.Z_SON]), b = G.cam.p([x1, y, LAB.Z_SON]), dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
      c.save(); c.lineCap = 'round';
      c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0] - ux * 22, b[1] - uy * 22); c.lineWidth = 13; c.strokeStyle = 'rgba(29,32,51,0.55)'; c.stroke(); c.lineWidth = 9; c.strokeStyle = col; c.stroke();
      c.beginPath(); c.moveTo(b[0], b[1]); c.lineTo(b[0] - ux * 30 - uy * 16, b[1] - uy * 30 + ux * 16); c.lineTo(b[0] - ux * 30 + uy * 16, b[1] - uy * 30 - ux * 16); c.closePath(); c.fillStyle = col; c.fill(); c.lineWidth = 2; c.strokeStyle = INK; c.stroke();
      c.restore();
    };
    fl(d - 1.2, 0.6, 4.2, COUL.aller);
    fl(0.6, d - 1.2, -3.2, COUL.retour);
  }
}

function drawLegendes(G, E) {
  const c = G.ctx, cam = G.cam, d = E.d, A = age(), ph = E.phase;
  const mil = cam.p([d / 2, 0, LAB.Z_SON]);
  const t = (s, x, y, taille, col) => hand(c, s, x, y, taille, col, -0.04, 1);
  const verte = cam.p([d / 2, 4.2, LAB.Z_SON]);
  const aller = () => t(`aller : ${d} cm`, verte[0] - 230, verte[1] + 95, 76, COUL.aller);
  const rose = cam.p([d / 2, -3.2, LAB.Z_SON]);
  const retour = () => t(`retour : ${d} cm`, rose[0] - 20, rose[1] - 110, 76, COUL.retour);
  if (ph === 'aller' && A > LAB.VOL * 0.6) aller();
  if (ph === 'retour') { aller(); if (A > LAB.VOL * 0.6) retour(); }
  if (ph === 'calcul') {
    aller(); retour();
    t(`${allerRetourCm(d)} cm ÷ 2 = ${d} cm`, CARD.x + 50, CARD.y + 95, 92, COUL.calc);
  }
  if (ph === 'retour' && A > LAB.VOL || ph === 'calcul')
    pill(c, CARD.x + CARD.w - 60, CARD.y + 50, `ÉCHO : ${tempsEchoUs(d).toLocaleString('fr-FR')} µs`, { align: 'right', bg: '#ff9ec0', size: 54, padY: 14, padX: 22 });
  // la limite de la zone « trop près »
  const z = cam.p([E.seuil, -9, 0]);
  pill(c, z[0] + 24, z[1] - 150, `SEUIL = ${E.seuil} cm`, { bg: '#ffd0cc', size: 54, padY: 12, padX: 20 });
}

const DEMO = {
  num: '01', layout: 'full', fullZoom: 1.25, handle: '', plate: null, chips: null,
  params: {},
  timeline: () => ({ T: { end: 1e6 }, insts: [], byId: {}, sched: {}, total: 0, cam: fitCam([[-8, -15, 0], [46, 21, 0], [46, -15, 0], [-8, 21, 0], [-5, -14, LAB.MUR_H], [-5, 20, LAB.MUR_H], [0, 20, LAB.MUR_H]]) }),
  state: (TL) => ({ cam: TL.cam, placedCount: 0 }),
  speedBadge: () => null,
  drawBays() {},
  drawScene(G) {
    const E = etat();
    drawPiste(G, E);
    drawMur(G);
    drawSon(G, E);
    drawRobot(G, E);
    return new Xf();
  },
  // sous 560 px de large (le téléphone), le dessin n'écrit rien : ses lettres tomberaient sous 10 px, et la page
  // écrit déjà tout en HTML sous le dessin
  drawNotes(G) { if (ETROIT()) return; drawLegendes(G, etat()); },
};
