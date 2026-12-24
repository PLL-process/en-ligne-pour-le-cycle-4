// Le rendu réaliste de la vue (24/12/2026, Pascal : « les modèles 3D devraient être réalistes et ultra premium ») : option
// "rendu": "realiste" de la figure, avec un modèle fabriqué par _outils/objet3d/realiste/ (exporter, cuire, emballer).
// Sans cette option, objet3d.src.js n'appelle rien d'ici : les autres objets ne changent pas.
//
// La lumière : un studio construit en code (panneaux doux, murs, sol clair) qui se reflète dans les matières ; une lumière
// principale avec son ombre, calculée une fois (l'objet ne bouge pas) ; et ce que cuire.py a calculé d'avance dans les
// sommets, COLOR_0 : la lumière indirecte qui arrive jusque-là (racine carrée, ÷ k) et, en A, la part de soleil. COLOR_0 ne
// touche que la lumière indirecte : au soleil, une pièce n'est pas assombrie deux fois. _TEINTE : couleur de la pièce, et
// en A sa rugosité — ainsi des pièces de vingt couleurs se dessinent d'un seul geste.
import * as THREE from 'three';
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js';

const LOGICIEL = /swiftshader|llvmpipe|softpipe|software|basic render/i;      // WebGL calculé par le processeur : très lent
const EXPOSITION = 0.86, SOLEIL = 3.1, CIEL = 1.0;

// qui dessine ? (« ANGLE (Intel, …) », « SwiftShader »…) ; vide si le navigateur ne le dit pas
function moteur() {
  try {
    const g = document.createElement('canvas').getContext('webgl2'), i = g.getExtension('WEBGL_debug_renderer_info');
    const nom = String(g.getParameter(i ? i.UNMASKED_RENDERER_WEBGL : g.RENDERER));
    const perdre = g.getExtension('WEBGL_lose_context'); if (perdre) perdre.loseContext();
    return nom;
  } catch (e) { return ''; }
}

// le studio : ce que l'objet reflète, et ce qui l'éclaire de partout. `l` : la direction de la lumière principale.
function studio(l) {
  const s = new THREE.Scene(), az = Math.atan2(l.x, l.z);
  const piece = new THREE.SphereGeometry(30, 48, 32), p = piece.attributes.position, c = new Float32Array(p.count * 3);
  for (let i = 0; i < p.count; i++) {                                     // murs gris doux, plafond clair, sol clair
    const y = p.getY(i) / 30, v = y > 0 ? 0.42 + 0.5 * Math.pow(y, 0.8) : 0.42 + 0.16 * Math.min(1, -y * 3);
    c.set([v * 0.98, v, v * 1.03], i * 3);
  }
  piece.setAttribute('color', new THREE.BufferAttribute(c, 3));
  s.add(new THREE.Mesh(piece, new THREE.MeshBasicMaterial({vertexColors: true, side: THREE.BackSide})));
  const plan = new THREE.PlaneGeometry(1, 1);
  const panneau = (tour, haut, w, h, force, teinte) => {                  // une boîte à lumière, tournée vers l'objet
    const m = new THREE.Mesh(plan, new THREE.MeshBasicMaterial({color: new THREE.Color(teinte).multiplyScalar(force), side: THREE.DoubleSide}));
    const a = az + THREE.MathUtils.degToRad(tour), b = THREE.MathUtils.degToRad(haut);
    m.position.set(Math.sin(a) * Math.cos(b), Math.sin(b), Math.cos(a) * Math.cos(b)).multiplyScalar(12);
    m.scale.set(w, h, 1); m.lookAt(0, 0, 0); s.add(m);
  };
  panneau(0, 48, 11, 8, 5.5, '#fffaf2');                                  // la grande, du côté de la lumière principale
  panneau(88, 22, 3.2, 11, 3.4, '#eef4ff');                               // une colonne sur le côté : le reflet long des tubes
  panneau(196, 26, 9, 3, 4.6, '#dfeaff');                                 // derrière : un liseré sur les bords
  panneau(-78, 14, 2.4, 9, 1.6, '#ffffff');
  return s;
}

const SOMMET_0 = `varying vec4 vLum;
#ifdef EAU
varying float vHaut;
#endif
#ifdef OUVERT
attribute vec4 color_1; uniform float uOuvert;
#endif
#ifdef TEINTE
attribute vec4 _teinte; varying vec4 vTeinte;
#endif`, SOMMET_1 = `vLum = color;
#ifdef OUVERT
vLum = mix(color, color_1, uOuvert);
#endif
#ifdef EAU
vHaut = normal.y;
#endif
#ifdef TEINTE
vTeinte = vec4(mix(pow((_teinte.rgb + .055) / 1.055, vec3(2.4)), _teinte.rgb / 12.92, vec3(lessThanEqual(_teinte.rgb, vec3(.04045)))), _teinte.a);
#endif`, FRAG_0 = `varying vec4 vLum; uniform float uK, uCuit;
#ifdef EAU
varying float vHaut;
#endif
#ifdef TEINTE
varying vec4 vTeinte;
#endif`, FRAG_COULEUR = `#ifdef TEINTE
diffuseColor.rgb *= clamp(vTeinte.rgb, 0., 1.);
#endif`, FRAG_RUGOSITE = `#include <roughnessmap_fragment>
#ifdef TEINTE
roughnessFactor = clamp(roughnessFactor * vTeinte.a, .05, 1.);
#endif`, FRAG_LUMIERE = `
vec4 lum = clamp(vLum, 0., 1.);              // hors du triangle, sur un bord adouci, la valeur déborde : des points blancs
vec3 recu = lum.rgb * lum.rgb * uK;
float creux = clamp((recu.r + recu.g + recu.b) / 3., 0., 1.), nv = saturate(dot(geometryNormal, geometryViewDir));
reflectedLight.indirectDiffuse *= recu;
reflectedLight.indirectSpecular *= computeSpecularOcclusion(nv, creux, material.roughness);
#ifdef USE_CLEARCOAT
clearcoatSpecularIndirect *= computeSpecularOcclusion(nv, creux, material.clearcoatRoughness);
#endif
float ensoleille = mix(1., lum.a, uCuit);
reflectedLight.directDiffuse *= ensoleille; reflectedLight.directSpecular *= ensoleille;
#ifdef USE_CLEARCOAT
clearcoatSpecularDirect *= ensoleille;
#endif
#if defined(FEUILLE) && NUM_DIR_LIGHTS > 0
float dos = saturate(-dot(geometryNormal, directionalLights[0].direction));
reflectedLight.directDiffuse += dos * lum.a * .55 * directionalLights[0].color * BRDF_Lambert(diffuseColor.rgb * vec3(1.25, 1.2, .55));
#endif`;
// le verre, le plastique clair, l'eau : la couleur s'efface de face et revient sur les bords ; les reflets, eux, restent entiers.
// Le plastique clair se fonce sur ses bords (on y voit plus d'épaisseur) : il se lit sur un fond clair comme sur un fond sombre.
const FRAG_CLAIR = `
float face = abs(dot(normalize(normal), normalize(vViewPosition)));
float voile = mix(uClair.x, uClair.y, pow(clamp(1. - face, 0., 1.), uClair.z));
#ifdef EAU
voile = 0.; totalSpecular *= .12 + .88 * smoothstep(.3, .9, vHaut);
#else
float bord = pow(clamp(1. - face, 0., 1.), uClair.z);
totalDiffuse *= mix(vec3(1.), diffuseColor.rgb * .32, bord); totalSpecular *= 1. - .72 * bord;
#endif
vec4 sortie = vec4(totalDiffuse * voile + totalSpecular, voile);
#ifdef TONE_MAPPING
sortie.rgb = toneMapping(sortie.rgb);
float plein = max(sortie.a, max(sortie.r, max(sortie.g, sortie.b)));
sortie = vec4(linearToOutputTexel(vec4(sortie.rgb / max(plein, 1e-4), 1.)).rgb * plein, plein);
#endif
gl_FragColor = sortie;`;

// L'eau n'est pas un voile bleu clair : elle MULTIPLIE ce qu'on voit au travers (une pompe rouge y reste rouge, plus sombre).
// Trois dessins : ce qui est derrière elle dans la scène est teinté ; là où il n'y a rien derrière, elle teinte le fond de la
// page ; puis sa surface reflète le studio.
function eauDe(m, clair, gamma) {
  const uniforms = {c: {value: m.color}, v: {value: clair}, g: {value: gamma}}, vertexShader = `#include <clipping_planes_pars_vertex>
varying vec3 n, q; void main() { vec4 mvPosition = modelViewMatrix * vec4(position, 1.); n = normalMatrix * normal; q = -mvPosition.xyz; gl_Position = projectionMatrix * mvPosition;
#include <clipping_planes_vertex>
}`, tete = `#include <clipping_planes_pars_fragment>
uniform vec3 c, v; uniform float g; varying vec3 n, q;
vec3 passe() { float f = abs(dot(normalize(n), normalize(q))); return pow(1. - (1. - pow(c, vec3(.45))) * min(1., 1.25 * mix(v.y, v.x, pow(f, v.z))), vec3(g)); }
void main() {
#include <clipping_planes_fragment>
vec3 t = passe(); float m = min(t.r, min(t.g, t.b)); `, base = { vertexShader, transparent: true, depthWrite: false, clipping: true, toneMapped: false, blending: THREE.CustomBlending, side: m.side};
  return [new THREE.ShaderMaterial(Object.assign({}, base, {uniforms, fragmentShader: tete + 'gl_FragColor = vec4(t, 1.); }', blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor})),
    new THREE.ShaderMaterial(Object.assign({}, base, {uniforms: Object.assign({}, uniforms, {g: {value: Math.max(gamma, .72)}}), fragmentShader: tete + 'gl_FragColor = vec4(.8 * (t - m), 1. - m); }', blendSrc: THREE.OneMinusDstAlphaFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneMinusDstAlphaFactor, blendDstAlpha: THREE.OneFactor})), m];
}

function injecter(m, uniformes, ajouts, ouvert) {
  const x = m.userData, clair = !!x.clair, defs = [];
  if (!x.lueur && !clair) defs.push('TEINTE');
  if (x.feuille) defs.push('FEUILLE');
  if (x.eau) defs.push('EAU');
  if (ouvert) defs.push('OUVERT');
  const tete = defs.map(d => '#define ' + d).join('\n') + '\n';
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, uniformes, ajouts);
    s.vertexShader = tete + s.vertexShader.replace('#include <color_pars_vertex>', SOMMET_0).replace('#include <color_vertex>', SOMMET_1);
    s.fragmentShader = tete + s.fragmentShader.replace('#include <color_pars_fragment>', FRAG_0 + (clair ? '\nuniform vec3 uClair;' : ''))
      .replace('#include <color_fragment>', FRAG_COULEUR).replace('#include <roughnessmap_fragment>', FRAG_RUGOSITE)
      .replace('#include <aomap_fragment>', FRAG_LUMIERE);
    if (clair) s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', FRAG_CLAIR).replace('#include <tonemapping_fragment>', '').replace('#include <colorspace_fragment>', '');
  };
  m.customProgramCacheKey = () => 'realiste ' + defs.join(' ') + (clair ? ' clair' : '');
}

// boite, scene, camera, options : ceux de monter(). Rend l'objet que monter() interroge à la place du rendu simple.
export function creerRealiste(boite, scene, camera, options) {
  const force = options.finesse, logiciel = LOGICIEL.test(moteur());
  let simple = force === 'basse' || (force !== 'haute' && logiciel);      // poste lent : dessin direct, sans ombre calculée
  const rendu = new THREE.WebGLRenderer({antialias: simple, alpha: true, stencil: !!options.coupe, powerPreference: 'high-performance'});
  const tons = {agx: THREE.AgXToneMapping, aces: THREE.ACESFilmicToneMapping, neutre: THREE.NeutralToneMapping}[options.tons] || THREE.NeutralToneMapping;
  rendu.outputColorSpace = THREE.SRGBColorSpace; rendu.toneMapping = tons; rendu.toneMappingExposure = options.exposition || EXPOSITION;
  if (!rendu.extensions.has('EXT_color_buffer_float') && !rendu.extensions.has('EXT_color_buffer_half_float')) simple = true;      // pas de toile de travail en lumière brute
  const direct = simple; rendu.shadowMap.enabled = !simple; rendu.shadowMap.type = THREE.PCFShadowMap; rendu.shadowMap.autoUpdate = false;
  let finesse = simple ? 1 : Math.min(devicePixelRatio || 1, 2), geste = 1, lenteur = 0, posee = 0, dernier = -1e9;      // geste : part de la finesse gardée pendant qu'on tourne, sur un poste lent
  let pret = false; const solides = [], uniformes = {uK: {value: 1.25}, uCuit: {value: simple ? 1 : 0}, uOuvert: {value: 0}}, u = {soleil: null, versSoleil: new THREE.Vector3(-0.4, 0.8, 0.5), rayon: 1, centre: new THREE.Vector3()};

  /* ── l'image se compose dans une toile de travail (lumière brute), puis la courbe de tons la rend à l'écran ── */
  let extremes = [], depart = 1, pivot = null;
  const N = options.passes || 16, plat = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); quad.frustumCulled = false;
  let toile = null, somme = null, jeton = 0, attente = 0, ombreFausse = true, passes = 0;
  const nomTons = {[THREE.AgXToneMapping]: 'AgX', [THREE.ACESFilmicToneMapping]: 'ACESFilmic', [THREE.NeutralToneMapping]: 'Neutral'}[tons];
  const passe = (fragment, uniforms, extra) => new THREE.ShaderMaterial(Object.assign({uniforms, depthTest: false, depthWrite: false, toneMapped: false,
    vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'varying vec2 u;uniform sampler2D t;uniform float k, grain;' + fragment}, extra));
  // une vitre claire sous un reflet vif laisse passer peu de fond : on relève l'opacité jusqu'à l'éclat ; un grain d'un demi-niveau évite les bandes dans les ombres douces
  const fin = passe(`
#include <tonemapping_pars_fragment>
    void main(){vec4 c=texture2D(t,u)*k;vec3 y=${nomTons}ToneMapping(max(c.rgb,vec3(0.)));float a=clamp(c.a,0.,1.),b=clamp(max(a,max(y.r,max(y.g,y.b))),0.,1.);
    vec3 v=min(y/max(b,1e-4),1.);v=mix(1.055*pow(v,vec3(1./2.4))-.055,v*12.92,vec3(lessThanEqual(v,vec3(.0031308))));
    float g=(fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5)*grain/255.;gl_FragColor=vec4(clamp(v*b+g*step(.001,b),0.,1.),clamp(b+g*step(.001,b),0.,1.));}`,
  {t: {value: null}, k: {value: 1}, grain: {value: force === 'haute' ? 0 : 1}, toneMappingExposure: {value: rendu.toneMappingExposure}}, {blending: THREE.NoBlending});
  const plus = passe('void main(){vec4 c=texture2D(t,u);gl_FragColor=all(lessThan(abs(c),vec4(1e5)))?min(c,vec4(24.)):vec4(0.);}', {t: {value: null}, k: {value: 1}},
    {blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation, transparent: true});
  const tirer = (m, vers) => { quad.material = m; rendu.setRenderTarget(vers); const a = rendu.autoClear; rendu.autoClear = false; rendu.render(quad, plat); rendu.autoClear = a; };
  const montrer = (texture, k) => { fin.uniforms.t.value = texture; fin.uniforms.k.value = k; tirer(fin, null); };

  const poserSoleil = (dx, dy) => {
    if (!u.soleil) return;
    const d = u.versSoleil, a = new THREE.Vector3(-d.z, 0, d.x).normalize(), b = new THREE.Vector3().crossVectors(d, a);
    u.soleil.position.copy(u.centre).addScaledVector(d, 4 * u.rayon).addScaledVector(a, 4 * u.rayon * dx).addScaledVector(b, 4 * u.rayon * dy);
    u.soleil.updateMatrixWorld(); if (rendu.shadowMap.enabled) rendu.shadowMap.needsUpdate = true;
  };
  // le plan proche suit la caméra : sans cela, une étiquette posée à 0,3 mm d'une pièce scintille
  const regler = () => { const d = camera.position.distanceTo(u.centre); camera.near = Math.max(0.02 * u.rayon, d - 1.6 * u.rayon); camera.far = d + 4 * u.rayon; tenir(); camera.updateProjectionMatrix(); };
  // un objet long, vu par le bout, déborderait de l'image : l'objectif recule juste ce qu'il faut (sauf si l'élève s'est approché)
  const tenir = () => {
    if (!pivot) return;
    const vers = camera.position.clone().sub(pivot), d = vers.length(); vers.divideScalar(d); camera.updateMatrixWorld();
    const e = camera.matrixWorld.elements, tV = Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2) * 0.97, tH = tV * camera.aspect; let z = 1;
    for (const p of extremes) { const f = d - p.dot(vers); if (f < 0.05 * d) continue; z = Math.min(z, tH * f / Math.max(1e-9, Math.abs(p.x * e[0] + p.y * e[1] + p.z * e[2])), tV * f / Math.max(1e-9, Math.abs(p.x * e[4] + p.y * e[5] + p.z * e[6]))); }
    camera.zoom = 1 + (z - 1) * THREE.MathUtils.smoothstep(d / depart, 0.8, 0.98);
  };
  const image = () => { rendu.setRenderTarget(toile); rendu.render(scene, camera); };

  // quand l'élève lâche l'objet, l'image s'affine : seize fois la même vue, la lampe et le point de vue à peine décalés — bords nets, ombres douces — puis plus rien ne se calcule
  const affiner = () => {
    const moi = ++jeton, l = toile.width, h = toile.height; let i = 0;
    const pas = () => {
      if (moi !== jeton) return;
      const r = Math.sqrt((i + 0.5) / N), a = i * 2.399963, dx = ((i * 0.7548777 + 0.5) % 1) - 0.5, dy = ((i * 0.5698403 + 0.5) % 1) - 0.5;
      poserSoleil(0.055 * r * Math.cos(a), 0.055 * r * Math.sin(a)); ombreFausse = true;
      camera.setViewOffset(l, h, dx, dy, l, h); image(); camera.clearViewOffset();
      if (!i) { rendu.setRenderTarget(somme); rendu.setClearColor(0, 0); rendu.clear(); }
      plus.uniforms.t.value = toile.texture; tirer(plus, somme); i++;
      passes = i; if (i === N || i > 3) montrer(somme.texture, 1 / i);
      if (i < N) requestAnimationFrame(pas);
    };
    pas();
  };
  const dessiner = () => {
    if (!pret) return;                                                    // le modèle se lit encore
    jeton++; clearTimeout(attente); regler(); passes = 0;
    if (simple && geste < 1) {                                            // un poste lent : on tourne une image moins fine, et la fine revient quand la main s'arrête
      const vite = performance.now() - dernier < Math.min(1600, 300 + 2 * lenteur); tailler(vite ? finesse * geste : finesse);
      if (vite) attente = setTimeout(() => { dernier = -1e9; dessiner(); dernier = -1e9; }, 240);
    }
    if (ombreFausse) { poserSoleil(0, 0); ombreFausse = false; }
    if (direct) { rendu.setRenderTarget(null); rendu.render(scene, camera); } else { image(); montrer(toile.texture, 1); }
    dernier = performance.now();
    if (!simple && N > 1) attente = setTimeout(affiner, 160);
  };
  let large = 4, haute = 3;
  const taille = (l, h) => { large = l; haute = h; posee = 0; tailler(finesse); dernier = -1e9; };      // changer de taille n'est pas un geste : image fine tout de suite
  const tailler = (f) => {
    if (f === posee) return; posee = f;
    rendu.setPixelRatio(f); rendu.setSize(large, haute); if (direct) return;
    const w = Math.max(1, Math.floor(large * f)), t = Math.max(1, Math.floor(haute * f));
    if (toile) { toile.dispose(); if (somme) somme.dispose(); }
    toile = new THREE.WebGLRenderTarget(w, t, {type: THREE.HalfFloatType, samples: simple ? 2 : 4, stencilBuffer: !!options.coupe});
    somme = simple ? null : new THREE.WebGLRenderTarget(w, t, {type: THREE.HalfFloatType, depthBuffer: false});
  };

  // le cadrage : comme celui de la vue simple (tous les points dans l'image), mais l'objet est aussi CENTRÉ dans l'image —
  // la vue tourne alors autour du milieu de ce qu'on voit. Rend {centre, distance}
  const cadrer = (objet, dir, aspect) => {
    const pts = [], v = new THREE.Vector3(), avant = dir.clone().negate(), droite = new THREE.Vector3().crossVectors(avant, new THREE.Vector3(0, 1, 0)).normalize(), haut = new THREE.Vector3().crossVectors(droite, avant), centre = u.centre.clone();
    objet.traverse(o => { if (!o.isMesh) return; const q = o.geometry.attributes.position, n = Math.max(1, Math.floor(q.count / 1500)); for (let i = 0; i < q.count; i += n) { v.fromBufferAttribute(q, i).applyMatrix4(o.matrixWorld); pts.push(v.x, v.y, v.z); } });
    const tanV = Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2) * 0.9, tanH = tanV * aspect; let distance = 0;
    for (let tour = 0; tour < 8; tour++) {
      distance = 0; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
      for (let i = 0; i < pts.length; i += 3) { v.set(pts[i], pts[i + 1], pts[i + 2]).sub(centre); const p = v.dot(dir); distance = Math.max(distance, p + Math.abs(v.dot(droite)) / tanH, p + Math.abs(v.dot(haut)) / tanV); }
      for (let i = 0; i < pts.length; i += 3) { v.set(pts[i], pts[i + 1], pts[i + 2]).sub(centre); const p = distance - v.dot(dir), x = v.dot(droite) / p, y = v.dot(haut) / p; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
      centre.addScaledVector(droite, (x0 + x1) / 2 * distance).addScaledVector(haut, (y0 + y1) / 2 * distance);
    }
    // les points les plus avancés dans deux cents directions suffisent à dire si l'objet déborde
    pivot = centre.clone(); depart = distance; const vus = new Set();
    for (let i = 0; i < 200; i++) { const y = 1 - 2 * (i + 0.5) / 200, r = Math.sqrt(1 - y * y), a = i * 2.399963, dx = r * Math.cos(a), dz = r * Math.sin(a); let k = 0, mieux = -1e9; for (let j = 0; j < pts.length; j += 3) { const q = pts[j] * dx + pts[j + 1] * y + pts[j + 2] * dz; if (q > mieux) { mieux = q; k = j; } } vus.add(k); }
    extremes = [...vus].map(k => new THREE.Vector3(pts[k], pts[k + 1], pts[k + 2]).sub(pivot));
    return {centre, distance};
  };
  // poste lent : ce qui se voit le moins s'en va d'abord (vernis, grain du plastique) ; le bois, la terre et les images restent
  const alleger = m => { if (m.clearcoat) m.clearcoat = 0; if (/^(grain|metal|verni)$/.test(m.userData.base) && !m.map) m.normalMap = m.roughnessMap = null; };
  function habiller(modele, dit) {
    const matieres = new Set(), eaux = new Map();
    modele.traverse(o => {
      if (!o.isMesh) return;
      const m = o.material, x = m.userData; o.castShadow = !x.clair; o.receiveShadow = !x.clair; if (x.ordre) o.renderOrder = x.ordre; else if (x.clair) o.renderOrder = 5;
      if (x.eau) { if (!eaux.has(m)) eaux.set(m, eauDe(m, new THREE.Vector3(...x.clair), direct ? 1 / 2.2 : 1)); const g = o.geometry, n = g.index ? g.index.count : g.attributes.position.count; g.clearGroups(); [0, 1, 2].forEach(i => g.addGroup(0, n, i)); o.material = eaux.get(m); }
      if (matieres.has(m)) return; matieres.add(m);
      if (x.gain && !x.lueur) m.color.multiplyScalar(x.gain);
      m.roughness = (x.rug || 1) * (x.clair ? m.roughness : 1);
      const ajouts = {};
      if (x.clair) { ajouts.uClair = {value: new THREE.Vector3(...x.clair)}; m.transparent = true; m.depthWrite = false; m.blending = THREE.CustomBlending; m.blendSrc = THREE.OneFactor; m.blendDst = THREE.OneMinusSrcAlphaFactor; m.blendSrcAlpha = THREE.OneFactor; m.blendDstAlpha = THREE.OneMinusSrcAlphaFactor; }
      if (x.lueur && !x.ecran) { m.color.copy(m.emissive).multiplyScalar(0.25); m.emissiveIntensity *= 0.6; }
      for (const t of [m.map, m.normalMap, m.roughnessMap, m.emissiveMap]) if (t) t.anisotropy = simple ? 2 : 8;
      if (simple) alleger(m);
      injecter(m, uniformes, ajouts, !!o.geometry.attributes.color_1);
    });
    uniformes.uK.value = dit.k || 1.25;
  }

  return {
    rendu, taille, dessiner, cadrer,
    chargeur(c) { c.setMeshoptDecoder(MeshoptDecoder);                    // les images par <img>, pas par fetch() : une page en file:// s'en porte mieux
      c.register(p => { p.textureLoader = new THREE.TextureLoader(p.options.manager); return {name: 'objet3d_images'}; }); },
    // le modèle vient d'être lu : matières, lumière, ombre au sol ; puis tout se compile, sans figer la page
    preparer(gltf) {
      const modele = gltf.scene, dit = modele.userData, boite3 = new THREE.Box3();
      const sol = modele.getObjectByName('_sol'); if (sol) sol.removeFromParent();      // il ne compte ni dans le cadrage, ni dans la coupe
      modele.updateMatrixWorld(true);
      modele.children.filter(o => o.userData.solide).forEach(o => { const g = new THREE.BufferGeometry(), q = o.geometry.toNonIndexed().attributes.position, p = new Float32Array(q.count * 3), v = new THREE.Vector3(); for (let i = 0; i < q.count; i++) v.fromBufferAttribute(q, i).applyMatrix4(o.matrixWorld).toArray(p, i * 3); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); solides.push({geo: g, couleur: o.userData.solide}); o.removeFromParent(); });      // pour la coupe : ils ne se dessinent pas
      boite3.setFromObject(modele); boite3.getCenter(u.centre); u.rayon = boite3.getSize(new THREE.Vector3()).length() / 2;
      if (dit.lumiere) u.versSoleil.set(...dit.lumiere).normalize();
      habiller(modele, dit);
      if (sol) { const t = sol.material.map; t.colorSpace = THREE.NoColorSpace; sol.material = new THREE.MeshBasicMaterial({color: '#050b18', alphaMap: t, transparent: true, depthWrite: false, opacity: 0.92, toneMapped: false}); sol.renderOrder = -10; scene.add(sol); }
      const s = u.soleil = new THREE.DirectionalLight('#fff5e9', SOLEIL), o = s.shadow, R = u.rayon * 1.02; s.target.position.copy(u.centre); scene.add(s, s.target);
      if (!simple) { s.castShadow = true; o.mapSize.set(2048, 2048); Object.assign(o.camera, {left: -R, right: R, top: R, bottom: -R, near: 2.6 * R, far: 5.4 * R}); o.camera.updateProjectionMatrix(); o.bias = -0.0006; o.normalBias = 0.0022 * R; o.radius = 2.2; }
      const pm = new THREE.PMREMGenerator(rendu), st = studio(u.versSoleil); scene.environment = pm.fromScene(st, 0.018, 0.1, 100, {size: simple ? 64 : 256}).texture; scene.environmentIntensity = CIEL; pm.dispose();
      st.traverse(q => { if (q.isMesh) { q.geometry.dispose(); q.material.dispose(); } });
      poserSoleil(0, 0); taille(boite.clientWidth || 4, boite.clientHeight || 3);
      rendu.setRenderTarget(direct ? null : toile);
      return MeshoptDecoder.ready.then(() => rendu.compileAsync(scene, camera)).then(() => { rendu.setRenderTarget(null); pret = true; });
    },
    // la première image, chronométrée jusqu'au bout : si le poste peine, moins fin, puis sans ombre calculée (celle des sommets la remplace), sans le dire. Rend « le poste est lent »
    jauger(premiere) {
      if (force === 'haute') { premiere(); return false; }
      const g = rendu.getContext(), px = new Uint8Array(4), finir = () => g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px);
      const mesurer = () => { dernier = -1e9; const t = performance.now(); dessiner(); finir(); return performance.now() - t; };
      const debut = performance.now(); premiere(); finir(); let ms = performance.now() - debut;
      if (simple) ms *= 0.6; else if (ms > 60) ms = mesurer();              // la première compile aussi les matières et porte les textures : la deuxième dit vrai
      if (ms < 70) return simple;
      if (!simple) finesse = Math.min(finesse, 1);
      if (!simple && ms > 250) {                                          // vraiment lent : plus d'ombre calculée, moins de matières (il faut recompiler)
        rendu.shadowMap.enabled = false; if (u.soleil) u.soleil.castShadow = false; uniformes.uCuit.value = 1;
        scene.traverse(q => { if (q.isMesh) for (const m of [].concat(q.material)) { alleger(m); m.needsUpdate = true; } });
      }
      if (!simple) { simple = true; clearTimeout(attente); taille(boite.clientWidth, boite.clientHeight); mesurer(); ms = mesurer(); }
      lenteur = ms; geste = Math.max(0.35, Math.min(1, Math.sqrt(45 / ms))); return true;
    },
    refaireOmbre() { ombreFausse = true; },
    ouvrir(oui) { uniformes.uOuvert.value = oui ? 1 : 0; },                // la coupe : la lumière de l'objet ouvert (COLOR_1)
    solides,
    etat: () => ({simple, direct, finesse, geste, logiciel, affine: simple ? posee === finesse : N < 2 || passes >= N, dessins: rendu.info.render.calls, triangles: rendu.info.render.triangles, programmes: rendu.info.programs.length}),
  };
}

// d'où un numéro est-il caché ? 32 hauteurs × 64 tours, un bit par direction (cuire.py) : plus de rayon à lancer à chaque image
export function lireCache(b64) {
  const s = atob(b64), o = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) o[i] = s.charCodeAt(i);
  return v => { const l = v.length() || 1, i = Math.min(31, Math.floor(Math.acos(Math.max(-1, Math.min(1, v.y / l))) / Math.PI * 32)), j = Math.min(63, Math.floor((Math.atan2(v.z, v.x) + Math.PI) / (2 * Math.PI) * 64)), k = i * 64 + j; return !!(o[k >> 3] & (128 >> (k & 7))); };
}
