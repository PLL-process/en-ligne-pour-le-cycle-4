/* Le robot mBot2 évite un obstacle : mesurer (1), décider (2), transmettre (3), agir (4). Mêmes couleurs de lumière que le
   programme du TP : vert il avance, orange il recule et se détourne de 135°. Seuil : 15 cm. Modèle simplifié, dessiné. */
export function construire(K) {
  const { THREE, S, E, T, C, mat, boite, cyl, sphere, tore, disque, tube, pose, groupe, carte, vis, ecran, halo, flux, ondes, va, pendant, mix, lisse, borne, camera, voile, briller, extrude } = K, sc = S.sc;
  const P = (x) => mat.plastique(x), bleu = mat.peint('#2f7de1'), noir = mat.caoutchouc(), gris = mat.plastique('#3a465f');
  /* ── le robot, tourné vers +x ── */
  const R = new THREE.Group(); sc.add(R);
  const chassis = groupe(pose(boite(3.0, 0.16, 1.7, bleu, 0.07), 0, 0.78, 0), pose(boite(0.16, 0.72, 1.7, bleu, 0.06), 1.44, 1.06, 0), pose(boite(2.2, 0.42, 0.1, bleu, 0.04), -0.2, 0.62, 0.8), pose(boite(2.2, 0.42, 0.1, bleu, 0.04), -0.2, 0.62, -0.8)); R.add(chassis);
  [[1.2, 0.65], [1.2, -0.65], [-1.3, 0.65], [-1.3, -0.65]].forEach(([x, z]) => R.add(pose(vis(0.07), x, 0.88, z)));
  /* roues et moteurs */
  const roues = [], moteurs = new THREE.Group(); R.add(moteurs);
  [1, -1].forEach((s) => { const r = new THREE.Group(), pneu = pose(tore(0.6, 0.17, noir), 0, 0, 0); r.add(pneu); const jante = pose(cyl(0.55, 0.2, P('#e9eef7')), 0, 0, 0, Math.PI / 2); r.add(jante); for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; r.add(pose(cyl(0.13, 0.24, mat.plastique('#24314f')), Math.cos(a) * 0.32, Math.sin(a) * 0.32, 0, Math.PI / 2)); } r.add(pose(cyl(0.1, 0.32, mat.metal()), 0, 0, 0, Math.PI / 2));
    for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; r.add(pose(boite(0.09, 0.05, 0.3, noir, 0.01), Math.cos(a) * 0.765, Math.sin(a) * 0.765, 0, 0, 0, a + Math.PI / 2)); }
    r.position.set(-0.55, 0.79, s * 1.18); R.add(r); roues.push(r);
    const m = groupe(pose(cyl(0.26, 0.62, mat.peint('#ff9d3c')), 0, 0, 0, Math.PI / 2), pose(boite(0.5, 0.5, 0.18, mat.plastique('#e8e2d2'), 0.04), 0, 0, 0.24 * s), pose(cyl(0.27, 0.05, mat.metal('#6b7690')), 0, 0, -0.3 * s, Math.PI / 2)); m.position.set(-0.55, 0.42, s * 0.42); moteurs.add(m); });
  R.add(pose(sphere(0.2, mat.metal()), 1.05, 0.22, 0), pose(cyl(0.24, 0.26, gris), 1.05, 0.44, 0));
  /* la carte mBot2 (avec sa batterie), sous CyberPi */
  const bouclier = groupe(pose(boite(1.75, 0.3, 1.35, mat.plastique('#f2f5fb'), 0.09), 0, 0, 0), pose(boite(1.55, 0.05, 1.15, mat.pcb('#12805e'), 0.02), 0, 0.17, 0)); for (let i = 0; i < 4; i++) bouclier.add(pose(boite(0.2, 0.13, 0.16, mat.plastique('#fff'), 0.02), -0.62 + i * 0.36, 0.22, 0.52), pose(boite(0.2, 0.13, 0.16, mat.plastique('#1a2233'), 0.02), -0.62 + i * 0.36, 0.22, -0.52)); bouclier.position.set(-0.45, 1.06, 0); R.add(bouclier);
  /* CyberPi : écran, manette, boutons, bandeau de cinq lumières */
  const cyber = groupe(pose(boite(1.42, 0.24, 0.98, mat.plastique('#fbfcff', 0.3), 0.1), 0, 0, 0), pose(boite(0.72, 0.03, 0.72, mat.plastique('#0c1322', 0.15), 0.03), -0.16, 0.125, 0), pose(cyl(0.11, 0.16, mat.plastique('#1e88ff')), 0.5, 0.16, 0.24), pose(cyl(0.085, 0.09, mat.plastique('#ff5d73')), 0.44, 0.13, -0.18), pose(cyl(0.085, 0.09, mat.plastique('#ffd66b')), 0.6, 0.13, -0.32));
  const aff = ecran(0.62, 0.62, (g, w, h, d = 60, etat = 0) => { g.fillStyle = '#04101f'; g.fillRect(0, 0, w, h); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = etat ? '#ffb454' : '#81fba1'; g.font = `800 ${w * 0.42}px Inter,sans-serif`; g.fillText(Math.round(d), w / 2, h * 0.42); g.font = `700 ${w * 0.17}px Inter,sans-serif`; g.fillStyle = '#e4eaf5'; g.fillText('cm', w / 2, h * 0.73); }, 256); pose(aff, -0.16, 0.146, 0, -Math.PI / 2, 0, 0); cyber.add(aff);
  const coin = pose(new THREE.Object3D(), 0.3, 0.13, -0.42); cyber.add(coin);            // où s'accroche l'étiquette 2 : jamais sur l'écran
  const leds = []; for (let i = 0; i < 5; i++) { const m = pose(boite(0.09, 0.05, 0.14, mat.lueur('#81fba1', 2), 0.015), -0.62, 0.13, -0.36 + i * 0.18); cyber.add(m); leds.push(m); } const hl = pose(halo('#81fba1', 1.7, 0.55), -0.62, 0.2, 0); cyber.add(hl); cyber.position.set(-0.45, 1.42, 0); R.add(cyber);
  /* le capteur à ultrasons : deux yeux, un émetteur et un récepteur */
  const capteur = groupe(pose(boite(0.26, 0.62, 1.3, mat.plastique('#f2f5fb'), 0.08), 0, 0, 0)); [1, -1].forEach((s) => capteur.add(pose(cyl(0.27, 0.22, mat.plastique('#1a2233')), 0.16, 0, s * 0.35, 0, 0, Math.PI / 2), pose(tore(0.255, 0.035, mat.lueur('#4aa3ff', 1.2)), 0.27, 0, s * 0.35, 0, Math.PI / 2, 0), pose(disque(0.2, mat.metal('#8d9ab4', 0.5)), 0.28, 0, s * 0.35, 0, Math.PI / 2, 0), pose(sphere(0.05, mat.metal('#dfe7f3')), 0.27, 0, s * 0.35))); capteur.position.set(1.6, 1.46, 0); R.add(capteur);
  R.add(tube([[1.46, 1.3, 0.3], [1.1, 1.62, 0.42], [0.6, 1.5, 0.45], [0.35, 1.32, 0.5]], 0.035, noir));
  /* ── le carton ── */
  const carton = groupe(pose(boite(1.9, 2.3, 2.7, mat.bois('#d8a468'), 0.03), 0, 1.15, 0), pose(boite(1.92, 0.02, 0.34, mat.mat('#efe0c2'), 0.005), 0, 2.305, 0), pose(boite(0.02, 0.8, 0.34, mat.mat('#efe0c2'), 0.005), -0.955, 1.92, 0)); carton.position.set(6.1, 0, 0); carton.rotation.y = 0.06; sc.add(carton); S.sol.scale.setScalar(16);
  const FACE = 5.15;                                            // le bord du carton face au robot
  const son = ondes([1, 0, 0], C.info, { n: 4, portee: 3, r0: 0.16, r1: 0.85, vitesse: 2.2 }), echo = ondes([1, 0, 0], '#ffd66b', { n: 4, portee: 3, r0: 0.16, r1: 0.7, vitesse: 2.2 }); [son, echo].forEach((o) => { o.position.set(1.95, 1.46, 0); R.add(o); });
  /* ordre (cyan) puis énergie (orange), dans le robot */
  const ordre = [1, -1].map((s) => flux([[-0.45, 1.5, 0.1 * s], [-0.45, 1.2, 0.55 * s], [-0.5, 0.9, 0.62 * s], [-0.55, 0.55, 0.5 * s]], C.info, { n: 5, r: 0.055, vitesse: 1.1, travers: true })), energie = [1, -1].map((s) => flux([[-0.1, 1.05, 0.2 * s], [0.0, 0.85, 0.6 * s], [-0.25, 0.6, 0.62 * s], [-0.5, 0.45, 0.5 * s]], C.energie, { n: 5, r: 0.06, vitesse: 1.1, travers: true })); [...ordre, ...energie].forEach((f) => R.add(f));
  /* ── le temps ── */
  const [p0, p1, p2, p3, p4, p5, p6] = T, stop = p4.a + 0.15, recul = p5.a + 1.0, X0 = -4.6, Xs = FACE - 1.95 - 0.95;       // 15 cm ≈ 1,05 unité : il s'arrête à 14 cm
  const avance = (t) => t < p1.a ? mix(X0, -0.9, lisse(borne(t / p1.a)) * 0.6 + borne(t / p1.a) * 0.4) : t < stop ? mix(-0.9, Xs, 1 - Math.pow(1 - borne((t - p1.a) / (stop - p1.a)), 1.6)) : Xs;
  const x = (t) => avance(t) - 2.3 * va(t, recul, recul + 1.5), cap = (t) => -2.36 * va(t, recul + 1.5, recul + 2.9), loin = (t) => 1.7 * va(t, p6.a + 0.4, p6.b + 0.6), dist = (t) => Math.max(0, FACE - 1.95 - x(t)) / 1.05 * 15;
  let OUI = stop; while (OUI > p3.a && dist(OUI - 0.02) < 14.5) OUI -= 0.02;                        // l'instant où la distance passe sous le seuil
  const suivi = camera(S, [
    { t: 0, oeil: [3.7, 1.95, 2.1], vise: [1.62, 1.4, 0.05], champ: 31 }, { t: p1.a + 3.9, oeil: [4.4, 3.2, 9.0], vise: [1.55, 1.0, 0], champ: 33, duree: 2.0 },
    { t: p3.a + 0.7, oeil: [-1.15, 4.5, 3.3], vise: [-0.42, 1.4, 0.02], champ: 29, duree: 1.6 }, { t: p4.a + 1.5, oeil: [0.6, 3.0, 7.6], vise: [0.1, 0.9, 0], champ: 31, duree: 1.5 }, { t: p5.a + 1.4, oeil: [1.8, 4.6, 9.8], vise: [0.9, 0.7, 0], champ: 36, duree: 1.9 }, { t: p6.a + 1.2, oeil: [2.6, 4.2, 9.4], vise: [-1.2, 1.0, 0.6], champ: 29, duree: 2.0 }], (t) => [t < recul ? x(t) : mix(Xs, Xs - 2.1, va(t, recul, recul + 2)), 0, 0]);
  /* premier plan : derrière le carton, le robot arrive vers nous ; puis on coupe sur le capteur, en très gros plan */
  const COUPE = p1.a - 0.3, cam = (t) => { if (t >= COUPE) return suivi(t); const k = t / COUPE; S.oeil.set(mix(9.2, 8.5, k), mix(3.1, 2.15, k), mix(3.9, 3.3, k)); S.vise.set(mix(0.4, 1.6, k), mix(0.95, 1.05, k), mix(0.3, 0.1, k)); S.champ = mix(33, 30, k); };
  return {
    maj(t) { const X = x(t), a = cap(t), L = loin(t); R.position.set(X + Math.cos(-a) * L, 0, -Math.sin(a) * -1 * 0 + Math.sin(-a) * L); R.rotation.y = a;
      const roule = (avance(t) - X0) - 2.3 * va(t, recul, recul + 1.5) + L, pivot = a * 1.18; roues[0].rotation.z = -(roule - pivot) / 0.79; roues[1].rotation.z = -(roule + pivot) / 0.79;
      const d = dist(t), alerte = va(t, stop, stop + 0.2) * (1 - va(t, p6.a, p6.a + 0.5)), c = new THREE.Color('#5dff9a').lerp(new THREE.Color('#ff9d2e'), alerte); leds.forEach((m) => m.material.emissive.copy(c)); hl.material.color.copy(c); if (Math.round(d) !== this.d || alerte > 0.5 !== this.e) { this.d = Math.round(d); this.e = alerte > 0.5; aff.maj(this.d, this.e); }
      const D = Math.max(0.2, FACE - 1.95 - X); son.maj(t, pendant(t, p1.a + 1.35, p2.a + 0.7, 0.4), 1, D); echo.maj(t, pendant(t, p2.a + 0.9, p3.a + 0.1, 0.5), -1, D);
      ordre.forEach((f) => f.maj(t, pendant(t, p4.a + 0.9, p5.a + 0.6))); energie.forEach((f) => f.maj(t, pendant(t, p5.a + 0.3, recul + 3)));
      const v = pendant(t, p4.a + 0.7, p5.a + 3.2, 0.7); voile(roues[0], 1 - 0.86 * v); voile(chassis, 1 - 0.7 * v);
      briller(capteur, 0.55 * pendant(t, p1.a, p1.a + 2.4)); briller(moteurs, 0.4 * pendant(t, p5.a, p5.a + 2.6), C.energie); cam(t); },
    dessus(t) { const fin = va(t, p6.b + 0.1, p6.b + 0.8), k = (a, b) => Math.max(pendant(t, a, b), fin);
      
      const L = (n, nom, p, a, b, [x1, y1], [x2, y2]) => { const f = fin > 0.01; E.etiquette(n, nom, p, f ? x2 : x1, f ? y2 : y1, k(a, b)); };
      L(1, 'Capteur à ultrasons', capteur, p1.a - 0.1, p3.a - 0.2, [40, -170], [-130, -120]); L(2, 'CyberPi : le programme', coin, p3.a - 0.1, p4.a + 0.3, [-150, -210], [60, -190]);
      L(3, 'Carte mBot2', bouclier, p4.a + 1.2, p5.a - 0.1, [-190, -190], [210, -40]); L(4, 'Moteurs des roues', moteurs.children[0], p5.a - 0.05, p5.b + 0.2, [150, 150], [200, 110]);
      E.valeur(`d = ${Math.round(dist(t))} cm`, [Math.min(4.6, R.position.x + 3.1), 0.25, 1.1], 0, 40, pendant(t, p2.a + 0.8, p4.a + 0.5), dist(t) < 14.5 ? C.energie : C.info); E.valeur('d < 15 ?', cyber, 260, 175, pendant(t, p3.a + 2.4, OUI + 0.1, 0.25), C.info); E.valeur('d < 15 ?  Oui', cyber, 260, 175, pendant(t, OUI, p4.a + 1.2, 0.25), C.energie); },
    sons: [{ t: 0, nom: 'roule', d: stop + 0.3, f: 3.2 }, { t: 0.1, nom: 'moteur', d: stop, f: 150, force: 0.55, montee: 0.2, descente: 0.15 },
      ...[1.4, 2.3, 3.2].map((d, i) => ({ t: p1.a + d, nom: 'ping', force: 1 - i * 0.2, pan: 0.2 })), ...[1.0, 1.9, 2.7].map((d, i) => ({ t: p2.a + d, nom: 'ping', f: 1750, force: 0.6 - i * 0.08, pan: 0.5 })),
      { t: p3.a + 0.9, nom: 'info', d: p4.a - p3.a - 1.2 }, { t: stop, nom: 'bip', f: 1250, d: 0.16, force: 1.2 }, { t: p4.a + 1.0, nom: 'info', d: p5.a - p4.a - 0.7, f: 16 }, { t: recul - 0.55, nom: 'energie', d: 3.0 },
      { t: recul, nom: 'moteur', d: 3.0, f: 165, force: 0.9, montee: 0.25, descente: 0.3 }, { t: recul, nom: 'roule', d: 3.0, f: 4 }, { t: p6.a + 0.4, nom: 'moteur', d: p6.b - p6.a + 0.2, f: 150, force: 0.6 }, { t: p6.a + 0.4, nom: 'roule', d: p6.b - p6.a + 0.4, f: 3.2 }],
  };
}
