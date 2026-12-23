#!/usr/bin/env node
/**
 * controle_schema_chaque_question.mjs — clé de voûte n°331, précisée le 23/12/2026 : le schéma apparaît à CHAQUE question.
 *
 * Le motif (Pascal, 23/12/2026, 5e C4.7, « Lire le schéma du technicien ») : « le schéma devrait apparaître pour chaque
 * question ». Sept questions, un schéma au-dessus de la première ; en mode mission (une question par écran), les
 * questions 2 à 5 et 7 n'en montraient aucun. `controle_schema_sous_les_yeux.py` ne le voyait pas : il juge la CARTE,
 * et la carte a bien une figure.
 *
 * CE QUI EST MESURÉ, page ouverte en mode mission, écran par écran (1 280 × 720) : pour chaque écran qui pose une
 * question, une figure est-elle visible (img, svg, canvas, vidéo… d'au moins 120 px, hors dépliant fermé) ? Sinon :
 *   P  figure PERDUE — l'activité montre une figure avant cette question (hors correction, aide, dépliant, autre
 *      question), et l'écran de la question ne la montre pas. Refus.
 *   N  schéma NOMMÉ — la question, ou le titre de sa partie, nomme un schéma, un plan, un graphique… et l'écran ne
 *      montre rien. Refus, sauf écran jugé (JUGES : la page, le début de la question, la raison).
 *   C  CÔTE À CÔTE qui se défait — le schéma à gauche et la question à droite se recouvrent, ou une case à remplir est
 *      sortie du dessin où elle est posée (23/12/2026 : les bêtes à cornes, abîmées par la première version). Refus.
 *   A  AUTRE figure — une figure est à l'écran, mais pas la dernière montrée avant la question. Compté, à juger à l'œil
 *      (`--detail`) : souvent la figure d'une partie précédente, sans rapport.
 * CE QU'IL NE SAIT PAS : si la figure visible est celle dont parle la question. À juger à l'œil.
 * Un billet, un bilan, un auto-positionnement se font de mémoire (n°330) : pas mesurés. Ni un tableau ni un programme
 * en texte ne sont des figures ici ; un écran qui en montre un est donné à part (`--detail`), jamais refusé pour N.
 *
 *   node _outils/controle_schema_chaque_question.mjs [pages ou dossiers] [--json f.json] [--detail]
 * Sortie : 0 aucun refus · 1 au moins un refus · 2 en panne (n°299).
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2), iJ = args.indexOf('--json'), JSON_OUT = iJ >= 0 ? args[iJ + 1] : null, detail = args.includes('--detail');
const chemins = args.filter((a, i) => !a.startsWith('--') && args[i - 1] !== '--json');
const IGNORES = /^(\.|node_modules$|_archive|_outils$|_exports$|_generation$)/;

/** Les écrans « N » lus un par un et jugés justes : [fin du chemin, début de la question, raison]. */
export const JUGES = [
  ['5e_besoin-bete-a-cornes.html', 'Ma réponse', "défi du Bonus : la bête à cornes est la production de l'élève"],
  ['4e_exigences-sysml.html', 'Ma réponse', "défi du Bonus : le diagramme fautif est décrit en entier dans l'énoncé"],
  ['atelier_3e_cas-utilisation-sysml.html', 'Explique pourquoi le diagramme', "question de connaissance : ce que ce diagramme ne montre pas"],
  ['cahier_3e_representations.html', 'Explique pourquoi le diagramme', "question de connaissance : ce que ce diagramme ne montre pas"],
  ['sequence_3e_C2_pekin_borne.html', 'Explique pourquoi le diagramme', "question de connaissance : ce que ce diagramme ne montre pas"],
  ['atelier_4e_cas-utilisation-sysml.html', 'Kenza est agacée', "question de connaissance : un ressenti ne se dessine pas"],
  ['cahier_4e_representations.html', 'Kenza est agacée', "question de connaissance : un ressenti ne se dessine pas"],
  ['sequence_4e_C2_hangzhou_borne.html', 'Comparé aux verbatims', "question de connaissance ; le graphique est la production de l'élève"],
  ['sequence_3e_C4.7-C4.8_internet_sainte_luce.html', 'Sur une feuille de brouillon', "le schéma fléché est la production de l'élève"],
  ['sequence_5e_C7.5_eclairage-du-preau.html', 'Emboîter le Base Shield', "un rang dans l'ordre des gestes, pas un schéma à lire"],
  ['sequence_5e_C7.5_eclairage-du-preau.html', 'Relire chaque port', "un rang dans l'ordre des gestes, pas un schéma à lire"],
  ['sequence_5e_C1.1-C1.6_chengdu_air.html', 'Écris les quatre anomalies', "les données sont dans le fichier du tableur que l'élève a ouvert"],
  ['sequence_5e_C1.1-C1.6_chengdu_air.html', 'Moyenne ', "les données sont dans le fichier du tableur que l'élève a ouvert"],
  ['sequence_3e_C9.2-C8.3_station_2_programmer.html', 'Après chaque palier', "le journal des essais : l'élève regarde son simulateur"],
  ['sequence_3e_C9.2-C8.3_station_alerte_cyclonique.html', 'Après chaque palier', "le journal des essais : l'élève regarde son simulateur"],
];

const voir = (d) => fs.statSync(d).isFile() ? [d] : fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => IGNORES.test(e.name) ? [] :
  e.isDirectory() ? voir(path.join(d, e.name)) : e.name.endsWith('.html') ? [path.join(d, e.name)] : []);
let pages = [];
try { pages = (chemins.length ? chemins.map((c) => path.resolve(c)) : fs.readdirSync(RACINE).filter((n) => n.startsWith('theme-')).map((n) => path.join(RACINE, n))).flatMap(voir); }
catch (e) { console.log('⛔ EN PANNE (n°299) : ' + e.message); process.exit(2); }
pages = pages.filter((f) => fs.readFileSync(f, 'utf-8').includes('<!-- mode-mission v1 : début'));
let chromium; try { ({ chromium } = await import('playwright')); } catch { console.log('⛔ EN PANNE (n°299) : Playwright introuvable'); process.exit(2); }

/* dans la page : ce que montre l'écran courant */
function lire() {
  const M = document.documentElement._mission, G = M.gabarit(), P = document.querySelector(G.actif) || document.body;
  const CH = 'fieldset, select:not([data-interface]), textarea, input[type=text], input[type=number], input[type=radio], input[type=checkbox]';
  const FIG = 'figure, img, svg, canvas, video, iframe, object, embed, picture, .cac[data-cac]';
  const vu = (x) => x.getClientRects().length > 0 && !x.closest('details:not([open])') ;
  const zone = document.querySelector('main') || document.body;
  const net = (t) => t.replace(/\s+/g, ' ').trim();
  const grande = (x) => { const r = x.getBoundingClientRect(); return r.width >= 120 && r.height >= 60; };
  const estFig = (x) => !x.closest('[aria-hidden=true], .ms-tete, .ms-pied, nav, header.site, footer, .toolbar, .progress-wrap, .epingle, .ms-seul') && !(x.tagName === 'IMG' && x.getAttribute('alt') === '');
  // un exercice incrusté se joue ouvert ; un autre volet fermé ne pose pas encore sa question
  zone.querySelectorAll('details.incruste-repliee:not([open])').forEach((d) => { if (d.getClientRects().length) d.open = true; });
  const figs = [...zone.querySelectorAll(FIG + ', .ms-dessin-seul')].filter((x) => vu(x) && estFig(x) && grande(x));      // .ms-dessin-seul : le document que la page désigne pour cette question (data-schema-pour), un tableau parfois
  const MEM = /billet|bilan|auto-?positionne|passeport|avant de commencer|hypoth[èe]se|probl[ée]matique|piq[ûu]re|reprise|m[ée]moire|identi/i;
  const champs = [...zone.querySelectorAll(CH)].filter((x) => x.offsetParent && !x.closest('details:not([open]),.identite,.identification,.toolbar,.epingle,.positionnement,.ms-tete,.ms-pied,[data-interface]')
    && !(x.parentElement && x.parentElement.closest('fieldset')) && !(x.tagName !== 'FIELDSET' && x.closest('fieldset')));
  const AIDE = 'details.correction,details.corrige,details.correction-complete,details.aide,details.aide1,details.aide2,details.erreurs-repliees';
  /* un exercice incrusté, un écrit de brevet, un volet replié (aide, Bonus) ont leurs propres documents : la figure de
     l'activité autour n'est pas la leur */
  const autonome = (x) => x.closest('.atelier-incruste, .incruste-repliee, .ecrit-brevet, details');
  const qs = champs.map((f) => {
    const l = f.tagName === 'FIELDSET' ? f.querySelector('legend') : (f.id && document.querySelector('label[for="' + CSS.escape(f.id) + '"]')) || f.closest('label');
    const A = f.closest('.activite, .act, section.card, div.carte, .card, section, article') || P, c = A.closest('.activite, .act') || A;
    let av = null;
    c.querySelectorAll(FIG).forEach((x) => { if ((x.compareDocumentPosition(f) & Node.DOCUMENT_POSITION_FOLLOWING) && !x.contains(f) && !x.closest(AIDE + ',details:not([open]),fieldset') && autonome(x) === autonome(f) && estFig(x) && !(x.matches('img,svg') && x.closest('figure'))
      && (x.matches('figure,iframe,video,canvas,object') || (+x.getAttribute('width') || (x.viewBox && x.viewBox.baseVal && x.viewBox.baseVal.width) || x.naturalWidth || 0) >= 120)) av = x; });
    let h = null; c.querySelectorAll('h2,h3,h4,h5').forEach((x) => { if (x.compareDocumentPosition(f) & Node.DOCUMENT_POSITION_FOLLOWING) h = x; });
    const titres = [c.getAttribute('aria-label') || '', c.id || '', c.className || '', (c.querySelector('h2,h3,h4') || { textContent: '' }).textContent].join(' ');
    const im = av && (av.matches('img') ? av : av.querySelector('img'));
    return { id: f.id || f.name || '', q: net((l || f).textContent || f.getAttribute('aria-label') || '').slice(0, 160), titre: h ? net(h.textContent).slice(0, 90) : '', memoire: MEM.test(titres),
      avantVu: !!av && av.getClientRects().length > 0, sienne: !!f.querySelector(FIG),
      avant: av ? ((im && im.getAttribute('src') || '').split('/').pop().slice(0, 60) || net((av.querySelector('figcaption') || av).textContent || av.getAttribute('aria-label') || '').slice(0, 60) || av.tagName) : null };
  });
  // C : la mise en page côte à côte tient-elle, et chaque case reste-t-elle sur son dessin ?
  const casse = [], R = (x) => x.getBoundingClientRect(), nom = (x) => (x.id ? '#' + x.id : '.' + String(x.className.baseVal ?? x.className).trim().split(/\s+/)[0]);
  zone.querySelectorAll('.ms-cote').forEach((c) => { const e = [...c.children].filter((x) => vu(x) && R(x).height > 2);
    for (let i = 0; i < e.length; i++) for (let j = i + 1; j < e.length; j++) { const a = R(e[i]), z = R(e[j]);
      if (Math.min(a.right, z.right) - Math.max(a.left, z.left) > 4 && Math.min(a.bottom, z.bottom) - Math.max(a.top, z.top) > 4) casse.push(`${nom(e[i])} et ${nom(e[j])} se recouvrent`); } });
  zone.querySelectorAll('.ms-dessin').forEach((d) => { const v = d.querySelector('svg, img'); if (!v || !vu(v)) return; const a = R(v);
    [...d.children].filter((x) => x !== v && vu(x) && getComputedStyle(x).position === 'absolute').forEach((x) => { const z = R(x), cx = (z.left + z.right) / 2, cy = (z.top + z.bottom) / 2;
      if (z.width && (cx < a.left || cx > a.right || cy < a.top || cy > a.bottom)) casse.push(`une case est hors du dessin ${nom(v)}`); }); });
  const rail = [...document.querySelectorAll('#msRail [data-k]')], suiv = document.getElementById('msSuiv');
  return { casse: [...new Set(casse)], k: rail.findIndex((x) => x.getAttribute('aria-current')), n: rail.length, titre: net((document.getElementById('msOu').childNodes[0] || {}).textContent || ''), figs: figs.length,
    texte: [...zone.querySelectorAll('table, pre')].filter((x) => vu(x) && grande(x)).length, qs, fin: suiv.hidden || /Séance suivante|Exercice suivant/.test(suiv.textContent) };
}
const NOMME = /\b(sch[ée]mas?|diagrammes?|algorigrammes?|organigrammes?|graphiques?|courbes?|plan (?:du|de la|de l)|sur le plan|sur la photo|sur l['’]image|sur la carte|la figure|fig\. ?\d|cha[îi]ne d['’](?:[ée]nergie|information)|b[êe]te [àa] cornes|pieuvre)\b/i;
const POSS = /\b(ton|ta|tes|mon|ma|mes)\s+(?:propre\s+)?(sch[ée]ma|diagramme|algorigramme|graphique|plan|cha[îi]ne)/i;

const b = await chromium.launch(); const sorties = []; let pannes = 0;
async function une(f) {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); const p = await ctx.newPage(); const r = { page: path.relative(RACINE, f), ecrans: 0, questions: 0, avecFigure: 0, refus: [], juges: [], autres: [] };
  await ctx.route('**/*', (q) => (/^https?:/i.test(q.request().url()) ? q.abort() : q.continue()));
  try {
    await p.goto(pathToFileURL(f).href, { waitUntil: 'load', timeout: 30000 }); await p.waitForTimeout(400);
    await p.evaluate(() => { if (!document.body.classList.contains('ms')) document.getElementById('btnMission').click(); }); await p.waitForTimeout(200);
    const G = await p.evaluate(() => document.documentElement._mission.gabarit());
    const ong = await p.evaluate((G) => G.T ? [...document.querySelectorAll(G.T)].map((t) => t.getAttribute(G.de)) : [...document.querySelectorAll(G.P)].map((x) => x.id), G);
    const vues = new Set();
    for (const id of ong) {
      if (G.T) await p.evaluate(([G, i]) => [...document.querySelectorAll(G.T)].find((t) => t.getAttribute(G.de) === i).click(), [G, id]);
      else if (ong.indexOf(id) > 0) await p.evaluate(() => document.getElementById('msSuiv').click());
      await p.waitForTimeout(200);
      await p.evaluate(() => { const x = document.querySelector('#msRail [data-k="0"]'); if (x && x.click) x.click(); }); await p.waitForTimeout(60);
      for (let g = 0; g < 160; g++) {
        const e = await p.evaluate(lire); r.ecrans++;
        for (const c of e.casse) r.refus.push({ type: 'C', seance: id, ecran: `${e.k + 1}/${e.n}`, titre: e.titre, question: c, figure: null, id: '' });
        for (const q of e.qs) {
          const cle = q.id + '|' + q.q; if (vues.has(cle)) continue; vues.add(cle); if (q.memoire) continue; r.questions++;
          if (e.figs) { r.avecFigure++; if (q.avant && !q.avantVu && !q.sienne) r.autres.push({ seance: id, ecran: `${e.k + 1}/${e.n}`, question: q.q, partie: q.titre, figure: q.avant, id: q.id }); continue; }
          const nomme = NOMME.test(q.q + ' ' + q.titre) && !POSS.test(q.q + ' ' + q.titre), type = q.avant ? 'P' : nomme && !e.texte ? 'N' : null; if (!type) continue;
          const x = { type, nomme, seance: id, ecran: `${e.k + 1}/${e.n}`, titre: e.titre, partie: q.titre, question: q.q, figure: q.avant, id: q.id };
          const j = JUGES.find((y) => r.page.endsWith(y[0]) && q.q.startsWith(y[1])); (j ? r.juges : r.refus).push(j ? { ...x, raison: j[2] } : x);
        }
        if (e.fin) break;
        const av = e.k; await p.evaluate(() => document.getElementById('msSuiv').click()); await p.waitForTimeout(30);
        const ap = await p.evaluate(() => [...document.querySelectorAll('#msRail [data-k]')].findIndex((x) => x.getAttribute('aria-current'))); if (ap <= av) break;
      }
    }
  } catch (e) { r.panne = String(e.message || e).slice(0, 160); pannes++; }
  await ctx.close(); sorties.push(r);
}
for (let i = 0; i < pages.length; i += 6) await Promise.all(pages.slice(i, i + 6).map(une));
await b.close(); sorties.sort((x, y) => x.page.localeCompare(y.page, 'fr'));
let nr = 0, nq = 0, nf = 0, np = 0, nj = 0, na = 0; const par = { P: 0, N: 0, C: 0 };
for (const r of sorties) {
  nq += r.questions; nf += r.avecFigure; nj += r.juges.length;
  if (r.panne) { console.log(`⛔ ${r.page} : ${r.panne}`); continue; }
  na += r.autres.length; if (detail) for (const x of r.autres) console.log(`   A ${r.page.split('/').pop()} ${x.seance} ${x.ecran} · « ${x.question.slice(0, 90)} » — avant : ${x.figure}`);
  if (!r.refus.length) continue; np++; nr += r.refus.length; console.log(`\n✘ ${r.page} — ${r.refus.length} question(s) sans leur schéma, ou mise en page défaite`);
  for (const x of r.refus) { par[x.type]++; if (detail) console.log(`   ${x.type} ${x.seance} écran ${x.ecran} · « ${x.question.slice(0, 90)} »${x.figure ? ' — figure : ' + x.figure : ''}`); }
}
if (JSON_OUT) fs.writeFileSync(JSON_OUT, JSON.stringify(sorties, null, 1));
console.log(`\nn°331, à chaque question : ${sorties.length - pannes} page(s) jouées en mode mission · ${nq} question(s), ${nf} avec une figure à l'écran · ${nr} refus dans ${np} page(s) (P figure perdue ${par.P}, N schéma nommé absent ${par.N}, C mise en page défaite ${par.C}) · ${nj} jugée(s) · ${na} avec une autre figure (A, à l'œil)`);
if (!sorties.length || pannes) { console.log('⛔ EN PANNE (n°299)'); process.exit(2); }
process.exit(nr ? 1 : 0);
