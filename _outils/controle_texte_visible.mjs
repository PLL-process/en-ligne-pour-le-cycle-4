/* controle_texte_visible.mjs — chaque texte se lit sur son fond, volets fermés compris.
 *
 * LE CONSTAT QUI A DONNÉ CE CONTRÔLE (24/12/2026)
 * ----------------------------------------------
 * Le même jour, quatre textes qu'aucun élève ne pouvait lire, trouvés chacun par hasard : le lien « Ouvrir la synthèse
 * élève » de onze séquences (bleu foncé sur bleu nuit), les boutons d'un film (bleu nuit sur bleu nuit), le bouton
 * « 🐢 Plus lent » d'une page claire (blanc sur blanc), le titre des cartes d'un jeu (bleu pâle sur orange).
 * `controle_contraste_liens.mjs` ne lit que les liens. `controle_axe.mjs` lit tout le texte, mais la page telle qu'elle
 * s'ouvre : première séance, volets fermés. Or l'élève travaille dans les volets et dans les séances suivantes.
 *
 * CE QU'IL MESURE
 * ---------------
 * Chaque page élève, ouverte à 1280 px. Pour chaque texte, affiché ou encore fermé (volet, séance suivante, correction),
 * le contraste entre sa couleur calculée et son fond réel : les couches des ancêtres, composées. Refus sous 4,5:1, ou
 * sous 3:1 pour un grand texte (24 px, ou 18,66 px en gras) : WCAG 2.1, critère 1.4.3, niveau AA.
 *   · Un dégradé se juge à sa couleur la moins favorable : un texte blanc qui finit sur du lilas ne se lit pas jusqu'au bout.
 *   · Une page qui a un thème sombre (`data-theme="dark"`) est mesurée dans les deux.
 *   · Les transitions et animations sont coupées : une couleur prise en route n'est pas la couleur du texte.
 *
 * CE QU'IL NE JUGE PAS, ET LE DIT
 * -------------------------------
 *   · Un fond en image ou en dégradé conique (un cadran, dont le disque est peint par un pseudo-élément) : compté à part.
 *   · Le texte d'un dessin SVG : `controle_schemas.mjs`. Un bouton désactivé : la norme l'exempte.
 *   · Ce qu'un clic ajoute (retour « juste » ou « à revoir »), et l'habillage du mode mission : leurs bancs.
 *   · Le papier : `controle_impression.mjs`. Quand il n'imprime pas les fonds (réglage de départ), le navigateur fonce
 *     lui-même l'encre trop claire.
 *
 * Usage :
 *   node _outils/controle_texte_visible.mjs                    # toutes les pages élèves
 *   node _outils/controle_texte_visible.mjs <page ou dossier>…
 *   node _outils/controle_texte_visible.mjs --muet             # la synthèse seule
 *
 * CODES DE SORTIE (n°299) : 0 tout se lit · 1 au moins un texte sous le seuil · 2 en panne, rien n'a été mesuré.
 * Banc : `node _outils/tests_controle_texte_visible.mjs`.
 */
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { lanceDirectement } from './controle_contraste_liens.mjs';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.resolve(ICI, '..');
export const SEUIL = 4.5, SEUIL_GRAND = 3;
/* `_generation` et `_outils` : la fabrication ; `docs` : les rapports. Aucun élève ne les ouvre. */
const IGNORES = new Set(['.git', '.claude', 'node_modules', '_archive-anciennes-versions', '_outils', '_generation', 'docs']);

function pages(depart) {
  if (!fs.statSync(depart).isDirectory()) return [path.resolve(depart)];
  const out = [];
  (function marcher(d) {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      if (e.isDirectory()) { if (!IGNORES.has(e.name)) marcher(path.join(d, e.name)); }
      else if (e.name.toLowerCase().endsWith('.html')) out.push(path.join(d, e.name));
    }
  })(depart);
  return out.sort();
}

/* ── la mesure, faite DANS la page ── */
const MESURE = ([seuil, seuilGrand]) => {
  const canal = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const lum = (c) => 0.2126 * canal(c[0]) + 0.7152 * canal(c[1]) + 0.0722 * canal(c[2]);
  const rapport = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  /* Le navigateur rend « rgb(…) », ou « color(srgb …) » pour un mélange (color-mix) : on lui fait alors peindre la couleur. */
  const pinceau = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const lire = (s) => {
    if (/^rgb/.test(s)) { const n = s.match(/[\d.]+/g).map(Number); return [n[0], n[1], n[2], n.length > 3 ? n[3] : 1]; }
    pinceau.clearRect(0, 0, 1, 1); pinceau.fillStyle = '#000'; pinceau.fillStyle = s; pinceau.fillRect(0, 0, 1, 1);
    const [r, g, b, al] = pinceau.getImageData(0, 0, 1, 1).data; return [r, g, b, al / 255];
  };
  const poser = (dessus, dessous) => [0, 1, 2].map((i) => dessus[i] * dessus[3] + dessous[i] * (1 - dessus[3]));

  /* Les fonds possibles sous un élément : un seul pour un aplat, un par couleur pour un dégradé ; null si c'est une image. */
  const connus = new Map();
  const fonds = (e) => {
    if (!e) return [[255, 255, 255]];
    if (connus.has(e)) return connus.get(e);
    const cs = getComputedStyle(e), image = cs.backgroundImage, aplat = lire(cs.backgroundColor);
    let res;
    const degrade = image !== 'none' && !/url\(|conic-gradient/.test(image) ? (image.match(/(?:rgba?|color|oklab|oklch|lab|lch)\([^()]+\)/g) || []).map(lire) : [];
    if (image !== 'none' && !degrade.length) res = null;
    else {
      res = aplat[3] >= 1 ? [aplat.slice(0, 3)] : fonds(e.parentElement);
      if (res && aplat[3] > 0 && aplat[3] < 1) res = res.map((f) => poser(aplat, f));
      if (degrade.length) res = degrade.every((c) => c[3] >= 1) ? degrade.map((c) => c.slice(0, 3))
        : (res ? degrade.flatMap((c) => res.map((f) => poser(c, f))) : null);
      if (res && res.length > 12) res = [...new Map(res.map((f) => [f.map(Math.round).join(), f])).values()].slice(0, 12);
    }
    connus.set(e, res);
    return res;
  };
  const opacites = new Map();
  const opacite = (e) => { if (!e) return 1; if (!opacites.has(e)) opacites.set(e, Number(getComputedStyle(e).opacity) * opacite(e.parentElement)); return opacites.get(e); };

  const fautifs = []; let total = 0, nonJuges = 0;
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const e = w.currentNode.parentElement, texte = w.currentNode.nodeValue.replace(/\s+/g, ' ').trim();
    if (!/[\p{L}\p{N}]/u.test(texte)) continue;                                  // un emoji a ses propres couleurs
    if (e.closest('script,style,noscript,template,svg,canvas,option,title,:disabled,[aria-disabled="true"]')) continue;
    const cs = getComputedStyle(e), taille = parseFloat(cs.fontSize), encre = lire(cs.color);
    const a = encre[3] * opacite(e);
    if (!taille || a < 0.05) continue;                                           // un texte rendu invisible exprès (il apparaîtra)
    total++;
    const f = fonds(e);
    if (!f) { nonJuges++; continue; }
    const grand = taille >= 24 || (taille >= 18.66 && Number(cs.fontWeight) >= 700);
    let pire = null;
    for (const x of f) { const c = poser([...encre.slice(0, 3), a], x), r = rapport(c, x); if (!pire || r < pire.r) pire = { r, x, c }; }
    if (pire.r >= (grand ? seuilGrand : seuil)) continue;
    const classe = typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\s+/).join('.') : '';
    fautifs.push({ r: Math.round(pire.r * 100) / 100, ou: e.tagName.toLowerCase() + classe, texte: texte.slice(0, 60),
      encre: pire.c.map(Math.round).join(', '), fond: pire.x.map(Math.round).join(', '), ferme: !e.checkVisibility() });
  }
  return { total, nonJuges, fautifs };
};
const DEUX_THEMES = () => [...document.styleSheets].some((f) => { try { return [...f.cssRules].some((r) => /data-theme=["']?dark/.test(r.selectorText || '')); } catch { return false; } });

export async function main(muet = false, cibles = [RACINE], paralleles = 2) {
  const liste = [...new Set(cibles.flatMap((c) => pages(path.resolve(c))))], file = [...liste];
  const nav = await chromium.launch(), resultats = new Map(), pannes = [], renvois = [];
  let total = 0, nonJuges = 0;
  await Promise.all(Array.from({ length: Math.min(paralleles, liste.length || 1) }, async () => {
    const ctx = await nav.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
    while (file.length) {
      const f = file.shift();
      /* une page de renvoi repart ailleurs dès qu'elle s'ouvre : sa destination est mesurée sous son propre nom */
      if (/http-equiv=["']?refresh/i.test(fs.readFileSync(f, 'utf8'))) { renvois.push(f); continue; }
      const page = await ctx.newPage();
      try {
        await page.goto(pathToFileURL(f).href, { waitUntil: 'load', timeout: 45000 });
        await page.addStyleTag({ content: '*,*::before,*::after{transition:none!important;animation:none!important}' });
        await page.waitForTimeout(150);
        const r = await page.evaluate(MESURE, [SEUIL, SEUIL_GRAND]);
        if (await page.evaluate(DEUX_THEMES)) {
          await page.evaluate(() => document.documentElement.setAttribute('data-theme', 'dark'));
          const s = await page.evaluate(MESURE, [SEUIL, SEUIL_GRAND]);
          r.total += s.total; r.nonJuges += s.nonJuges; r.fautifs.push(...s.fautifs.map((x) => ({ ...x, ou: x.ou + ' (thème sombre)' })));
        }
        total += r.total; nonJuges += r.nonJuges; resultats.set(f, r.fautifs);
      } catch (e) { pannes.push([path.relative(RACINE, f), String(e.message || e).split('\n')[0].slice(0, 100)]); }
      await page.close();
    }
    await ctx.close();
  }));
  await nav.close();

  if (!resultats.size || !total) {
    console.error(`⛔ EN PANNE — aucun texte n'a pu être mesuré : ${liste.length} page(s) listée(s), ${resultats.size} ouverte(s).`);
    return 2;
  }
  let n = 0, nPages = 0;
  for (const f of liste) {
    const l = resultats.get(f);
    if (!l || !l.length) continue;
    n += l.length; nPages++;
    if (muet) continue;
    console.log(`✘ ${path.relative(RACINE, f)} — ${l.length} texte(s)`);
    const groupes = new Map();
    for (const x of l) { const k = `${x.ou} · ${x.encre} sur ${x.fond}`; groupes.set(k, [...(groupes.get(k) || []), x]); }
    for (const [k, g] of groupes) console.log(`     ${String(g[0].r).padStart(5)}:1  ${k}  ×${g.length}  « ${g[0].texte} »${g[0].ferme ? '  (encore fermé)' : ''}`);
  }
  for (const [p, e] of pannes) console.log(`⛔ page non ouverte : ${p} — ${e}`);
  console.log(`${resultats.size} page(s) · ${total} textes mesurés, volets et séances fermés compris · seuil ${SEUIL}:1 (${SEUIL_GRAND}:1 pour un grand texte)`);
  if (renvois.length) console.log(`  page(s) de renvoi, non mesurée(s) : ${renvois.length}`);
  console.log(`  non jugés (fond en image ou dégradé conique) : ${nonJuges} · le papier, le mode mission et les retours après un clic ont leurs bancs`);
  if (n || pannes.length) { console.log(`⛔ ${n} texte(s) illisible(s) sur ${nPages} page(s)${pannes.length ? ` · ${pannes.length} page(s) en panne` : ''}`); return 1; }
  console.log('✅ chaque texte de chaque page se lit sur son fond');
  return 0;
}

if (lanceDirectement(import.meta.url, process.argv[1])) {
  const args = process.argv.slice(2), cibles = args.filter((a) => !a.startsWith('--'));
  process.exit(await main(args.includes('--muet'), cibles.length ? cibles : [RACINE]));
}
