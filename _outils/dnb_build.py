#!/usr/bin/env python3
"""dnb_build.py — construit l'entraînement DNB « algorigrammes » (3e_C6.2) au gabarit maison.

    python3 _outils/dnb_build.py <page.html>

Sources : dnb_exercices.py (les 30 exercices), dnb_schemas.py (les algorigrammes, en SVG dans la page),
dnb_gabarit.html (l'en-tête, le rappel, le vérificateur), _ressources-communes/code-colore/ (copié dans la page).

Après la construction, rejouer sur la page les quatre blocs injectés par les outils du site (ils ne vivent pas dans
le gabarit, chacun a sa source unique) :
    python3 _outils/onglets_clavier.py --ecrire <page>     (n°326)
    python3 _outils/retrait_validation.py --ecrire <page>  (n°340)
    python3 _outils/onglets_seance.py --ecrire <page>
    python3 _outils/entete_telephone.py --ecrire <page>

Révision du 21/11/2026 (audit pédagogique et fonctionnel) :
  · questions en boutons radio dans un <fieldset> (n°300), plus de listes déroulantes ;
  · place de la bonne réponse : la suite fixe PLACES, équilibrée (8/8/7/7) et sans motif — l'ancienne répétait
    2-1-4-3 de la question 1 à la question 30 ;
  · retour par exercice après « Vérifier » (✔ juste, ✘ à revoir, ○ à faire), « Revoir mon erreur », avancement et
    réussite séparés dans le bandeau ;
  · une cinquième page, l'épreuve écrite de l'abri à vélos, sans propositions.
"""
import html
import json
import pathlib
import random
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from dnb_exercices import E, FORMES  # noqa: E402
import dnb_schemas as S  # noqa: E402

MANCHES = {
    1: dict(titre="Symboles", seuil=6,
            intro="Ce qu'on doit savoir reconnaître avant de savoir lire."),
    2: dict(titre="Déroulement", seuil=6,
            intro="On prédit, puis on vérifie : on suit les flèches et on note ce que devient chaque variable."),
    3: dict(titre="Auto-test", seuil=4,
            intro="Chaque matin à 7 h, la station d'alerte de Sainte-Luce teste ses quatre organes — anémomètre, "
                  "gyrophare, sirène, liaison radio —, compte les défauts et envoie un seul bilan au gardien."),
    4: dict(titre="Transfert", seuil=6,
            intro="Des situations nouvelles, comme au brevet : un algorigramme à parcourir, une condition à essayer, "
                  "une justification à choisir."),
}
NB = len(E)


def e(x):
    return html.escape(x, quote=True)


def fr(t):
    """Espaces insécables de la typographie française (« », ? ! : ;) ; une instruction citée entre guillemets
    (« defauts ← defauts + 1 ») ne se coupe pas en fin de ligne."""
    t = re.sub(r" ([?!:;»])", "\u00a0\\1", t)
    t = t.replace("« ", "«\u00a0")
    return re.sub(r"«\u00a0[^«»]*[←=<>≤≥+][^«»]*\u00a0»", lambda m: m.group(0).replace(" ", "\u00a0"), t)


def places(graine=2111):
    """La place de la bonne réponse (0 à 3), exercice par exercice, tirée une fois pour toutes (graine fixe : la page
    est reproductible, et la place d'une réponse ne change pas d'une génération à l'autre). Contraintes vérifiées :
      · dans chaque manche, chaque place sert deux fois (manches de 8) ou une à deux fois (manche de 6) — répondre
        toujours la même place ne valide aucune manche ;
      · jamais trois fois de suite la même place ;
      · aucun motif périodique : pas de période 2 sur 5 exercices, 3 sur 7, 4 sur 9 (l'ancienne suite répétait
        2-1-4-3 sur les trente exercices)."""
    alea = random.Random(graine)
    tailles = [sum(1 for x in E if x["m"] == m) for m in MANCHES]
    while True:
        p = []
        for t in tailles:
            bloc = [k % 4 for k in range(t)]
            alea.shuffle(bloc)
            p += bloc
        n = len(p)
        if any(p[i] == p[i + 1] == p[i + 2] for i in range(n - 2)):
            continue
        if any(all(p[i + k] == p[i + k + per] for k in range(lg - per))
               for per, lg in ((2, 5), (3, 7), (4, 9)) for i in range(n - lg + 1)):
            continue
        if sorted(p.count(k) for k in range(4)) != [7, 7, 8, 8]:
            continue
        return p


PLACES = places()


def doc_html(x, i):
    d = x["doc"]
    if not d:
        return ""
    if "pre" in d:
        return f'<pre class="algo" data-code-colore="algo">{e(d["pre"])}</pre>'
    if "svg" in d:
        svg = S.SCHEMAS[d["svg"]]()
        desc = re.search(r"<desc[^>]*>(.*?)</desc>", svg).group(1)
        # le même texte que la description lue par un lecteur d'écran, une étape par ligne (ni plus, ni moins d'indices)
        etapes = "".join(f"<li>{x}</li>" for x in re.split(r"(?<=[.?])\s+(?=[A-ZÉÀÈ«])", desc) if x.strip())
        return (f'<div class="doc"><p class="doc-titre">📄 {e(fr(d["legende"]))}</p>{svg}'
                f'<p class="loupe-indice">🔍 Touche ou clique le schéma pour l\'agrandir.</p>'
                f'<details class="desc-schema"><summary>📝 Le schéma, en texte</summary><ol>{etapes}</ol></details></div>')
    if d.get("trace"):
        lignes = [("—", "avant la boucle", "—", "0")]
        orgs = [("anémomètre", "fonctionne"), ("gyrophare", "en panne"), ("sirène", "en panne"),
                ("liaison radio", "fonctionne")]
        corps = "<tr><td>—</td><td>avant la boucle</td><td>—</td><td>0</td></tr>"
        for k, (o, r) in enumerate(orgs, 1):
            corps += (f'<tr><td>{k}</td><td>{o}</td><td>{r}</td><td><input type="number" inputmode="numeric" '
                      f'id="tr_{k}" aria-label="defauts après le tour {k}"><span class="marque" id="m_tr_{k}"></span>'
                      f'</td></tr>')
        return (f'<div class="doc trace-a-completer"><p class="doc-titre">📄 {e(fr(d["legende"]))}</p>'
                f'<div class="tableau-defile"><table class="trace"><thead><tr><th scope="col">Tour</th>'
                f'<th scope="col">Organe testé</th><th scope="col">Résultat du test</th>'
                f'<th scope="col">defauts après ce tour</th></tr></thead><tbody>{corps}</tbody></table></div></div>')
    if "html" in d:
        return d["html"]
    return ""


def corr_doc(x):
    c = x["corr"]
    if not c:
        return ""
    if "svg" in c:
        svg = S.SCHEMAS[c["svg"]]()
        return f'<div class="doc"><p class="doc-titre">📄 {e(fr(c["legende"]))}</p>{svg}</div>'
    return c["html"]


AUTO_TEST_STYLE = r'''#dnb17{--teal:#08645d;--ink:#143842;--accent:#97390c;--line:#b6cccc;color:var(--ink)}
#dnb17 h1,#dnb17 h2,#dnb17 p{margin-block:0 .6em}#dnb17 h1{font-size:clamp(1.7rem,5vw,3rem);line-height:1.05}#dnb17 h2{font-size:1.14rem;color:var(--ink)}#dnb17 .eyebrow{font-weight:750;color:#08645d}#dnb17 .dnb-layout{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:14px;align-items:start}.dnb-card{padding:clamp(10px,2vw,20px);background:#fff;border:1px solid var(--line);border-radius:16px;min-width:0}.dnb-graph{display:block;width:100%;max-width:570px;height:auto;margin:auto}.dnb-graph text{fill:var(--ink);font:600 16px system-ui,sans-serif;text-anchor:middle;pointer-events:none}.dnb-graph .edge{fill:none;stroke:#375965;stroke-width:2;marker-end:url(#dnb17-arrow)}.dnb-graph .plain{marker-end:none}.dnb-graph .shape{stroke:#375965;stroke-width:2;fill:#f4faf9}.dnb-graph .decision{fill:#fff9e4}.dnb-graph .join{fill:#375965}.dnb-graph [role=button]{cursor:pointer}.dnb-graph [role=button] rect{stroke-dasharray:6 4}.dnb-graph [role=button]:focus-visible{outline:none}.dnb-graph [role=button]:focus-visible rect{stroke:#0b4aab;stroke-width:4}.dnb-graph [role=button][aria-pressed=true] rect{fill:#caeee4;stroke:#08645d;stroke-dasharray:none}.dnb-graph .active .shape{fill:#ffe4bb;stroke:var(--accent);stroke-width:4}.dnb-graph .edge.active{stroke:var(--accent);stroke-width:4;stroke-dasharray:8 3;marker-end:url(#dnb17-arrow-active)}.dnb-graph .edge.plain.active{marker-end:none}.dnb-buttonrow{display:flex;flex-wrap:wrap;gap:6px;margin-block:8px}.dnb-buttonrow button{font:inherit;padding:5px 9px;min-height:44px;background:white;color:#143842;border:1px solid #6c9194;border-radius:7px;cursor:pointer}.dnb-buttonrow button:focus-visible,#dnb17 input:focus-visible{outline:3px solid #0b4aab;outline-offset:2px}.dnb-buttonrow button[data-dnb-run]{background:#08645d;color:white}.dnb-buttonrow button:disabled{opacity:.55;cursor:not-allowed}.dnb-data{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:7px;margin:10px 0}.dnb-counter{padding:8px;background:#dceded;border-radius:7px}.dnb-counter strong{display:block;font-size:1.4rem}.dnb-organs{margin:8px 0;padding:0 8px;border:1px solid var(--line);border-radius:8px}.dnb-organs label{display:flex;gap:8px;align-items:center;min-height:44px}.dnb-organs input{width:20px;height:20px;accent-color:#08645d}.dnb-organs label.active{font-weight:bold;background:#fff0d3}.dnb-bilan{padding:10px;background:#f1f7f6;border-left:4px solid #08645d;overflow-wrap:anywhere}.dnb-paper{display:none}.dnb-pred{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.dnb-pred input{font:inherit;width:75px;min-height:44px;background:white;color:#143842;border:1px solid #6c9194;border-radius:7px;padding:5px}
@media(max-width:730px){#dnb17 .dnb-layout{grid-template-columns:minmax(0,1fr)}}

.dnb26-demo button{margin:3px;min-height:44px}.dnb26-demo rect[role=button]{cursor:pointer}.dnb26-demo rect[role=button]:focus-visible{outline:2px solid #fff;outline-offset:3px}.dnb26-demo .dnb26-lit{stroke:#ffd76b;stroke-width:4;stroke-dasharray:8 3}.dnb26-machine{padding:10px;border:1px solid currentColor;border-radius:8px}.dnb26-demo button[aria-pressed=true]{border:2px solid currentColor;font-weight:bold}
@media print{.dnb17-demo,.dnb26-demo{display:none!important}}
'''

AUTO_TEST_ATELIER = r'''<details class="dnb17-demo"><summary>🧪 Essayer mon algorigramme sur la station</summary><div id="dnb17"><div class="dnb-layout"><section class="dnb-card" aria-labelledby="dnb17-titre"><h2 id="dnb17-titre">Complète l’algorigramme</h2><p class="dnb-screen">Touche, sur le dessin, l’un des trois emplacements numérotés.<br>Puis prédis le bilan et lance un essai.</p><p class="dnb-paper">Inscris « défauts ← 0 » dans une seule case. Si les organes 1 et 3 sont en panne, note le bilan attendu et justifie ta réponse.</p>
<svg class="dnb-graph" data-loupe="non" viewBox="0 0 480 760" role="group" aria-labelledby="dnb17-svgt dnb17-svgd">
<title id="dnb17-svgt">Chaîne de décisions de l’auto-test</title><desc id="dnb17-svgd">Trois emplacements possibles : avant la boucle, au début de chaque tour, après la boucle. Si un organe ne répond pas, le compteur augmente. Une fois les quatre essais terminés, le bilan est envoyé.</desc>
<defs><marker id="dnb17-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#375965"/></marker><marker id="dnb17-arrow-active" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="24" markerHeight="24" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#97390c"/></marker></defs>
<path class="edge" d="M240 48V67"/><path class="edge plain" d="M240 107V128"/><path class="edge" d="M240 128V149"/><path class="edge" d="M240 189V210"/><path class="edge" d="M240 256V272"/><path class="edge" data-dnb-edge="pass" d="M369 321H451V426H240"/><path class="edge" data-dnb-edge="fault" d="M240 370V385"/><path class="edge plain" d="M240 413V426"/><path class="edge" d="M240 426V444"/><path class="edge" data-dnb-edge="loop" d="M111 490H25V128H240"/><path class="edge" data-dnb-edge="exit" d="M240 536V556"/><path class="edge" data-dnb-edge="send" d="M240 596V618"/><path class="edge" d="M240 674V696"/>
<circle class="join" cx="240" cy="128" r="4"/><circle class="join" cx="240" cy="426" r="4"/>
<g><rect class="shape" x="170" y="12" width="140" height="36" rx="18"/><text x="240" y="35">DÉBUT · 7 h</text></g>
<g role="button" tabindex="0" data-dnb-slot="1" data-dnb-highlight="pre" aria-pressed="false" aria-label="Placer la remise à zéro avant la boucle"><rect class="shape" x="111" y="67" width="258" height="40" rx="5"/><text x="143" y="93">①</text><text x="244" y="93" data-dnb-selection="1"></text></g>
<g role="button" tabindex="0" data-dnb-slot="2" data-dnb-highlight="start" aria-pressed="false" aria-label="Placer la remise à zéro au début de chaque tour"><rect class="shape" x="111" y="149" width="258" height="40" rx="5"/><text x="143" y="175">②</text><text x="244" y="175" data-dnb-selection="2"></text></g>
<g><rect class="shape" x="111" y="210" width="258" height="46"/><text x="240" y="240">Passer à l’organe suivant</text></g>
<g data-dnb-highlight="inspect"><polygon class="shape decision" points="240,272 369,321 240,370 111,321"/><text x="240" y="316">L’organe répond-il</text><text x="240" y="338">correctement ?</text></g><text x="401" y="310">Oui</text><text x="270" y="384">Non</text>
<g><rect class="shape" x="110" y="385" width="260" height="28"/><text x="240" y="405">défauts ← défauts + 1</text></g>
<g><polygon class="shape decision" points="240,444 369,490 240,536 111,490"/><text x="240" y="496">Reste-t-il un organe ?</text></g><text x="75" y="480">Oui</text><text x="274" y="552">Non</text>
<g role="button" tabindex="0" data-dnb-slot="3" data-dnb-highlight="end" aria-pressed="false" aria-label="Placer la remise à zéro après la boucle"><rect class="shape" x="111" y="556" width="258" height="40" rx="5"/><text x="143" y="582">③</text><text x="244" y="582" data-dnb-selection="3"></text></g>
<g data-dnb-highlight="send"><polygon class="shape" points="122,618 383,618 358,674 97,674"/><text x="240" y="642">Envoyer un bilan</text><text x="240" y="662">au gardien</text></g>
<g><rect class="shape" x="180" y="696" width="120" height="36" rx="18"/><text x="240" y="719">FIN</text></g>
</svg></section>
<section class="dnb-card" data-dnb-controls aria-labelledby="dnb17-sim"><h2 id="dnb17-sim">Jumeau numérique · station</h2>
<p>Coche les organes en panne. Une case décochée signifie que l’organe répond correctement.</p>
<div class="dnb-buttonrow" aria-label="Cas d’essai"><button type="button" data-dnb-preset="early">Pannes 1 et 3</button><button type="button" data-dnb-preset="last">Panne 4</button><button type="button" data-dnb-preset="none">Aucune panne</button></div>
<div class="dnb-organs" role="group" aria-labelledby="dnb17-organes"><strong id="dnb17-organes">Organes en panne</strong><label><input type="checkbox" data-dnb-organ="1"> 1. Anémomètre</label><label><input type="checkbox" data-dnb-organ="2"> 2. Gyrophare</label><label><input type="checkbox" data-dnb-organ="3"> 3. Sirène</label><label><input type="checkbox" data-dnb-organ="4"> 4. Liaison radio</label></div>
<label class="dnb-pred">Ma prévision (facultative) : <input type="number" min="0" max="4" step="1" data-dnb-predict> défaut(s)</label>
<div class="dnb-buttonrow"><button type="button" data-dnb-run disabled>Jouer l’auto-test</button><button type="button" data-dnb-step disabled>Pas suivant</button><button type="button" data-dnb-reset>Recommencer</button></div>
<div class="dnb-data"><div class="dnb-counter">Défauts comptés<strong data-dnb-count>—</strong></div><div class="dnb-counter">Organes testés<strong data-dnb-checked>0 / 4</strong></div></div>
<div class="dnb-bilan" aria-live="polite" aria-atomic="true"><strong data-dnb-phase>En attente</strong><p data-dnb-trace>Place l’instruction de remise à zéro dans le schéma.</p><p data-dnb-feedback></p><p><strong>Message :</strong> <span data-dnb-message>Aucun message envoyé</span></p></div>
</section></div></div><script id="dnb17-model">
function dnb17Trace(slot, faults){
 const names=['Anémomètre','Gyrophare','Sirène','Liaison radio'];
 let count=0, checked=0;
 const trace=[];
 const add=(phase,detail,edge=null,message=null)=>trace.push({phase,detail,edge,message,count,checked});
 if(slot===1){add('pre','Le compteur est remis à zéro avant le premier organe.');}
 for(let i=0;i<4;i++){
  if(i>0)add('loop','Il reste un organe : retour au début du tour suivant.','loop');
  if(slot===2){count=0;add('start','Début du tour '+(i+1)+' : le compteur repart à zéro.');}
  checked++;
  if(faults[i]) count++;
  add('inspect',names[i]+(faults[i]?' : panne détectée. Le compteur augmente de 1.':' : répond correctement. Le compteur ne change pas.'),faults[i]?'fault':'pass');
 }
 add('exit','Il ne reste aucun organe à tester : la boucle se termine.','exit');
 if(slot===3){count=0;add('end','Après les quatre contrôles, le compteur est remis à zéro.');}
 add('send',faults[3]?'La station prépare un seul bilan. La liaison radio est en panne : le gardien ne le reçoit pas.':'La station a terminé les quatre contrôles et n’envoie qu’un bilan.','send',count?'Défaut sur '+count+' organe(s)':'Station opérationnelle');
 return trace;
}
</script><script>
(()=>{const root=document.querySelector('#dnb17');
const el=k=>root.querySelector('[data-dnb-'+k+']'), all=k=>[...root.querySelectorAll('[data-dnb-'+k+']')];
let selected=0,trace=[],at=0,timer=null;
const phases={pre:'Avant la boucle',start:'Début du tour',inspect:'Contrôle de l’organe',loop:'Tour suivant',exit:'Sortie de la boucle',end:'Après la boucle',send:'Bilan préparé'};
function stop(){if(timer!==null)clearInterval(timer);timer=null;el('run').textContent='Jouer l’auto-test';}
function reset(){stop();trace=[];at=0;root.querySelectorAll('.active').forEach(n=>n.classList.remove('active'));el('count').textContent='—';el('checked').textContent='0 / 4';el('message').textContent='Aucun message envoyé';el('feedback').textContent='';el('phase').textContent='En attente';el('trace').textContent=selected?'Prédis le bilan, puis lance l’auto-test.':'Place l’instruction de remise à zéro dans le schéma.';el('run').disabled=el('step').disabled=!selected;}
function advance(){if(!selected)return;if(at>=trace.length){at=0;trace=dnb17Trace(selected,all('organ').map(n=>n.checked));}const step=trace[at++];root.querySelectorAll('.active').forEach(n=>n.classList.remove('active'));root.querySelector('[data-dnb-highlight="'+step.phase+'"]')?.classList.add('active');if(step.edge)root.querySelector('[data-dnb-edge="'+step.edge+'"]')?.classList.add('active');if(step.phase==='inspect')all('organ')[step.checked-1].closest('label').classList.add('active');el('count').textContent=step.count;el('checked').textContent=step.checked+' / 4';el('phase').textContent=phases[step.phase];el('trace').textContent=step.detail;el('message').textContent=step.message||'Aucun message envoyé';el('feedback').textContent='';if(step.message){const field=el('predict');if(field.value && field.validity.valid)el('feedback').textContent=Number(field.value)===step.count?'Ton résultat observé correspond à ta prévision.':'Ta prévision diffère du résultat observé. Rejoue l’essai et repère la remise à zéro.';}if(at===trace.length)stop();}
all('slot').forEach(node=>{function choose(){selected=Number(node.dataset.dnbSlot);all('slot').forEach(n=>n.setAttribute('aria-pressed',String(n===node))); all('selection').forEach(n=>n.textContent=Number(n.dataset.dnbSelection)===selected?'défauts ← 0':'');reset();}node.addEventListener('click',choose);node.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();choose();}});});
all('preset').forEach(n=>n.addEventListener('click',()=>{all('organ').forEach((input,i)=>input.checked=n.dataset.dnbPreset==='early'?[0,2].includes(i):n.dataset.dnbPreset==='last'&&i===3);reset();}));
all('organ').forEach(n=>n.addEventListener('change',reset));
el('run').addEventListener('click',()=>{if(timer!==null){stop();return;}timer=setInterval(advance,650);el('run').textContent='Pause';advance();});
el('step').addEventListener('click',()=>{stop();advance();});el('reset').addEventListener('click',reset);
})();
</script></details>'''


TRI_ATELIER = r'''<details class="dnb26-demo">
 <summary>🧪 Transfert guidé : tester la branche oubliée</summary>
 <p>Touche la case « ? » et place une instruction. Avant de lancer le tri, décide si ton choix convient aussi au carton. Essaie d’abord un objet connu, puis le carton.</p>
 <div id="dnb26-figure">@@TRI_ATELIER@@</div>
 <div id="dnb26-choix" role="group" aria-label="Instruction à placer" hidden>
  <button type="button" class="btn" data-dnb26-choice="refus">Vers le bac refus</button>
  <button type="button" class="btn" data-dnb26-choice="plastique">Vers le bac plastique</button>
  <button type="button" class="btn" data-dnb26-choice="arrêt">Arrêter le convoyeur</button>
  <button type="button" class="btn" data-dnb26-choice="boucle">Revenir au premier test</button>
 </div>
 <div role="group" aria-label="Matière du prochain objet">
  <button type="button" class="btn" data-dnb26-material="métal" aria-pressed="false">Métal</button>
  <button type="button" class="btn" data-dnb26-material="plastique" aria-pressed="false">Plastique</button>
  <button type="button" class="btn" data-dnb26-material="verre" aria-pressed="false">Verre</button>
  <button type="button" class="btn" data-dnb26-material="carton" aria-pressed="true">Carton</button>
 </div>
 <p><button type="button" class="btn" data-dnb26-step disabled>Pas suivant</button> <button type="button" class="btn" data-dnb26-play disabled>Jouer le tri</button></p>
 <p class="dnb26-machine">Convoyeur : <strong data-dnb26-state>Prêt</strong> · Sortie : <strong data-dnb26-out>—</strong></p>
 <p data-dnb26-trace role="status">Choisis une instruction pour compléter le schéma.</p>
 <p><strong>À justifier :</strong> pourquoi un essai avec du verre ne suffit-il pas à valider la branche ajoutée ?</p>
</details>
<script id="dnb26-model">
function dnb26Parcours(matiere,choix) {
 const tags=['métal','plastique','verre'], tr=[];
 const probe=()=>{ for(let i=0;i<tags.length;i++){const yes=matiere===tags[i];tr.push({question:tags[i]+' ?',yes,edge:[yes?[2,5,8][i]:[4,7,10][i]]});if(yes)return i;}return -1;};
 const i=probe();
 if(i>=0){tr.push({sortie:tags[i],edge:[3,6,9][i]===3?[3,12,13]:[[6,12,13],[9,12,13]][i-1]});}
 else if(choix==='boucle'){tr.push({recommence:true,edge:[0,1]});probe();tr.push({sortie:'boucle',edge:[10]});}
 else {tr.push({sortie:choix,edge:choix==='arrêt'?[10]:[11,13]});}
 return tr;
}
</script>
<script>
(()=>{const root=document.querySelector('.dnb26-demo'), figure=root.querySelector('svg');
const paths=Array.from(figure.querySelectorAll(':scope > path')), slot=figure.querySelector('rect[stroke-dasharray]');
const label=Array.from(figure.querySelectorAll('text')).find(n=>n.textContent==='?');
const panel=root.querySelector('#dnb26-choix'), choices=[...root.querySelectorAll('[data-dnb26-choice]')], materials=[...root.querySelectorAll('[data-dnb26-material]')];
const q=k=>root.querySelector('[data-dnb26-'+k+']'), step=q('step'),play=q('play'),state=q('state'),out=q('out'),journal=q('trace');
const words={refus:'Bac refus',plastique:'Bac plastique','arrêt':'Arrêter le convoyeur',boucle:'Revenir au 1er test'};
let picked='',matter='carton',at=0,steps=[],timer=null;
function stop(){if(timer!==null)clearInterval(timer);timer=null;play.textContent='Jouer le tri';}
function reset(){stop();at=0;steps=[];paths.forEach(p=>p.classList.remove('dnb26-lit'));state.textContent='Prêt';out.textContent='—';journal.textContent=picked?'Prédis le résultat pour '+matter+', puis lance un essai.':'Choisis une instruction pour compléter le schéma.';play.disabled=step.disabled=!picked;}
function open(){panel.hidden=!panel.hidden;if(!panel.hidden)(choices.find(n=>n.dataset.dnb26Choice===picked)||choices[0]).focus();}
slot.setAttribute('role','button');slot.setAttribute('tabindex','0');slot.setAttribute('aria-label','Compléter la branche oubliée');slot.setAttribute('aria-controls',panel.id);
slot.addEventListener('click',open);slot.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open();}});
label.setAttribute('pointer-events','none');
choices.forEach(b=>b.addEventListener('click',()=>{picked=b.dataset.dnb26Choice;label.textContent=words[picked];slot.setAttribute('aria-label','Case complétée : '+words[picked]+'. Changer l’instruction.');panel.hidden=true;slot.focus();reset();}));
materials.forEach(b=>b.addEventListener('click',()=>{matter=b.dataset.dnb26Material;materials.forEach(n=>n.setAttribute('aria-pressed',String(n===b)));reset();}));
function go(){if(!picked)return;if(at>=steps.length){steps=dnb26Parcours(matter,picked);at=0;out.textContent='—';}const s=steps[at++];paths.forEach((p,i)=>p.classList.toggle('dnb26-lit',s.edge.includes(i)));
 if(s.question){state.textContent='En cours';journal.textContent=s.question+' → '+(s.yes?'Oui':'Non');}
 if(s.recommence){state.textContent='Retour au premier test';journal.textContent='Le même objet repasse dans le tri : sa matière n’a pas changé.';}
 if(s.sortie){
  stop();
  if(s.sortie==='boucle'){state.textContent='Boucle détectée';journal.textContent='Deux passages identiques : le simulateur s’arrête. L’objet n’a pas été trié.';}
  else if(s.sortie==='arrêt'){state.textContent='À l’arrêt';journal.textContent='Aucun bac atteint : le prochain objet ne pourra pas avancer.';}
  else {state.textContent='Prêt pour le prochain objet';out.textContent='Bac '+s.sortie;journal.textContent='Le convoyeur a envoyé l’objet vers le bac '+s.sortie+'.';}
 }
}
step.addEventListener('click',()=>{stop();go();});play.addEventListener('click',()=>{if(timer!==null){stop();return;}play.textContent='Pause';timer=setInterval(go,650);go();});})();
</script>'''

MAITRISE = r'''<section class="card dnb-maitrise" aria-labelledby="titre-maitrise">
<h3 id="titre-maitrise">🎓 Défi de maîtrise : concevoir, prouver, corriger</h3>
<p>À faire <strong>sans propositions ni simulateur</strong>, sur feuille. Temps conseillé : 20 minutes. Garde le schéma et tes essais : ce sont tes preuves, pas seulement la réponse finale.</p>
<h4>1. Construis l’algorigramme</h4>
<p>À l’atelier, une machine contrôle exactement <strong>quatre pièces</strong>. Après chaque contrôle, elle reçoit « conforme » ou « défectueuse ». Elle compte les défauts. Quand les quatre pièces sont examinées, elle envoie <strong>un seul message</strong> : « Lot à contrôler » s’il y a <strong>au moins deux défauts</strong>, sinon « Lot accepté ». L’algorithme se termine.</p>
<p>Sur ton schéma, montre l’initialisation, les lectures et la sortie, le retour de boucle, ainsi que les branches Oui et Non. La décision sur le lot doit pouvoir se suivre sans deviner.</p>
<h4>2. Prouve que le schéma fonctionne</h4>
<p>Pour chacun de ces lots, trace le nombre de défauts après les pièces 1, 2, 3 et 4. Écris ensuite le nombre de messages envoyés et recopie le message obtenu.</p>
<ul><li>A : quatre pièces conformes.</li><li>B : pièce 1 défectueuse, les autres conformes.</li><li>C : pièces 1 et 3 défectueuses.</li><li>D : quatre pièces défectueuses.</li></ul>
<h4>3. Débusque deux erreurs</h4>
<p>Sur le lot C, explique ce qui changerait si le compteur de défauts était remis à zéro <strong>au début de chaque tour</strong>. Puis trouve le lot qui met en défaut le remplacement de « au moins deux » par « plus de deux ». Justifie chaque réponse par les nombres de ton tableau.</p>
<p><strong>Je maîtrise si je peux :</strong> choisir les bonnes formes ; tracer chaque tour et la sortie de boucle ; compter les défauts sans perte ; vérifier le cas limite ; expliquer pourquoi le message n’est envoyé qu’une fois.</p>
<details class="correction">
 <summary>📖 Corrigé et critères de maîtrise, après mon essai</summary>
 <p><strong>Construction possible :</strong> DÉBUT → initialiser « défauts » et « pièces testées » à 0 → lire l’état de la pièce → « Défectueuse ? » Oui : ajouter 1 à « défauts » ; Non : ne rien ajouter. Les deux branches se rejoignent avant d’ajouter 1 à « pièces testées ». Tester « Pièces testées &lt; 4 ? » : Oui, retour juste avant la lecture ; Non, passer au test « Défauts ≥ 2 ? ». Envoyer le message de la branche choisie, puis FIN.</p>
 <p>Les initialisations et les incréments sont des traitements (rectangles). La lecture et les messages sont des entrées/sorties (parallélogrammes). Les questions sont dans des losanges.</p>
 <ul><li>A : 0 → 0 → 0 → 0 ; un seul « Lot accepté ».</li><li>B : 1 → 1 → 1 → 1 ; un seul « Lot accepté ».</li><li>C : 1 → 1 → 2 → 2 ; un seul « Lot à contrôler ».</li><li>D : 1 → 2 → 3 → 4 ; un seul « Lot à contrôler ».</li></ul>
 <p>Avec une remise à zéro à chaque tour, le lot C finit à 0 et serait accepté à tort. Avec le test <code>&gt; 2</code> au lieu de <code>≥ 2</code>, C est aussi accepté à tort : 2 n’est pas strictement supérieur à 2. Le lot D ne permet pas de déceler cette erreur.</p>
</details>
</section>'''


def tri_atelier():
    graphe = S.tri().replace('sv-tri', 'sv-tri-demo').replace('<svg ', '<svg data-loupe="non" ', 1)
    return TRI_ATELIER.replace('@@TRI_ATELIER@@', graphe)


def bloc_exercice(i, x):
    qid = f"q{i}"
    bonne = fr(x["bonne"])
    intrus = [(fr(t), fr(p)) for t, p in x["intrus"]]
    place = PLACES[i - 1]
    opts = [None] * 4
    opts[place] = (bonne, None)
    reste = iter(intrus)
    for k in range(4):
        if opts[k] is None:
            opts[k] = next(reste)
    lignes = []
    for k, (t, pq) in enumerate(opts, 1):
        ic = S.icone(FORMES[x["bonne"] if pq is None else [a for a, b in x["intrus"] if fr(a) == t][0]]) \
            if x["icones"] else ""
        pourquoi = f' data-pourquoi="{e(pq)}"' if pq else ""
        lignes.append(f'<div class="qcm-option"><input type="radio" name="{qid}" id="{qid}__{k}" value="{e(t)}"'
                      f'{pourquoi}>{ic}<label for="{qid}__{k}">{e(t)}</label></div>')
    voile = ""
    pred = ""
    if x["pred"]:
        voile = " voile"
        pred = (f'<div class="prediction"><label for="pred-{qid}">🔮 Prédis d\'abord, sans regarder les '
                f'propositions&nbsp;: qu\'attends-tu&nbsp;?</label><div class="ligne"><input type="text" '
                f'id="pred-{qid}" autocomplete="off" placeholder="ma prédiction"><button type="button" '
                f'class="btn ghost" data-montrer="{qid}">👀 Voir les propositions</button></div></div>')
    tag = ""
    if x["cle"] is True:
        tag = '<span class="tag cle">🔑 indispensable</span>'
    elif x["cle"] is False:
        tag = '<span class="tag rev">🔁 révision</span>'
    refut = "".join(f"<li>«&nbsp;{e(t)}&nbsp;» — {e(p)}</li>" for t, p in intrus)
    apres = f'<p class="apres">{fr(x["apres"])}</p>' if x["apres"] else ""
    return f"""
    <article class="exo" id="exo{i}">
      <div class="exo-tete"><h3>Exercice {i} — {e(fr(x["t"]))}</h3>{tag}<span class="etat" id="etat-{qid}"></span></div>
      {doc_html(x, i)}{pred}
      <fieldset class="qcm-groupe{voile}" id="{qid}">
        <legend>{e(fr(x["q"]))}</legend>
        {"".join(lignes)}
      </fieldset>
      <div class="revoir" id="revoir-{qid}" role="status" hidden></div>
      <details class="aide aide1"><summary>💡 Aide 1 — un indice</summary><p>{e(fr(x["a1"]))}</p></details>
      <details class="aide aide2"><summary>💡💡 Aide 2 — la démarche</summary><p>{e(fr(x["a2"]))}</p></details>
      <details class="correction"><summary>📖 Correction complète</summary>
        <p><b>✅ Réponse&nbsp;:</b> «&nbsp;{e(bonne)}&nbsp;»</p>
        <p class="copie"><b>✍️ Sur ta copie, on peut écrire&nbsp;:</b> «&nbsp;{e(fr(x["copie"]))}&nbsp;»</p>
        {corr_doc(x)}
        <p><b>Pourquoi pas les autres propositions&nbsp;?</b></p>
        <ul>{refut}</ul>
        {apres}
        <p class="retenir">🧠 À retenir&nbsp;: {e(fr(x["ret"]))}</p>
      </details>
    {AUTO_TEST_ATELIER if i == 17 else tri_atelier() if i == 26 else ""}</article>"""


SUIVANTE = {1: ("m2", "Manche 2 — Déroulement ›"), 2: ("m3", "Manche 3 — Auto-test ›"),
            3: ("m4", "Manche 4 — Transfert ›"), 4: ("ep", "Épreuve écrite — l'abri à vélos ›")}

BANC = """
<section class="card banc" id="versBanc">
  <h3>🩺 Et maintenant&nbsp;: éprouve l'algorithme au banc d'essai</h3>
  <p>Le banc d'essai de l'atelier 3e_C6.2 fait tourner l'auto-test pour de vrai&nbsp;: tu choisis les organes en panne, tu lances, tu lis le journal.</p>
  <p>Rejoue le matin des exercices 18 et 19 (gyrophare et sirène en panne)&nbsp;: le journal donne-t-il le même compteur que ta trace&nbsp;?
  <br>Puis fais les deux essais que demande l'atelier&nbsp;: un matin sans aucune panne, et un matin avec au moins deux pannes.</p>
  <p>➡ <a href="sequence_3e_C6.2_auto_test_station.html#banc-essai">Atelier C6.2 – Auto-test&nbsp;: le banc d'essai (activité 4)</a></p>
</section>"""

EPREUVE_QUESTIONS = [
    ("À 79 lux, avec une présence&nbsp;: indique le trajet suivi dans l'algorigramme, et justifie la commande de la lampe.",
     "À 79 lux, «&nbsp;79 &lt; 80&nbsp;» est …… ; une présence est …… ; donc «&nbsp;L &lt; 80 ET présence&nbsp;» est …… . "
     "Je suis la branche «&nbsp;……&nbsp;», qui …… la lampe."),
    ("À 80 lux, avec une présence&nbsp;: prévois l'état de la lampe, et justifie-le par le signe du comparateur.",
     "«&nbsp;80 &lt; 80&nbsp;» est …… , car le signe &lt; …… l'égalité. La condition est donc …… : je suis la branche "
     "«&nbsp;……&nbsp;», et la lampe …… ."),
    ("Le nouveau besoin demande l'allumage aussi à 80 lux, avec une présence. Modifie la condition (document 2), puis "
     "propose un essai qui distingue l'ancienne version de la nouvelle.",
     "Nouvelle condition&nbsp;: L …… 80 ET présence. Essai&nbsp;: …… lux, avec une présence → l'ancienne version …… , la "
     "nouvelle …… ."),
    ("Propose un autre essai qui vérifie que la présence reste obligatoire dans la nouvelle version.",
     "Essai&nbsp;: …… lux, …… présence → la lampe doit rester …… , dans les deux versions."),
]

EPREUVE_CORRECTION = [
    ("«&nbsp;79 &lt; 80&nbsp;» est vrai, et une présence est détectée&nbsp;: les deux conditions sont vraies, donc «&nbsp;L &lt; 80 ET "
     "présence&nbsp;» est vraie. Je suis la branche «&nbsp;oui&nbsp;», qui commande l'allumage de la lampe.",
     "la branche nommée («&nbsp;oui&nbsp;») <b>et</b> les deux conditions évaluées avec la valeur 79.",
     ["«&nbsp;La lampe s'allume car il fait sombre.&nbsp;» — une seule condition, et sans la valeur."]),
    ("«&nbsp;80 &lt; 80&nbsp;» est faux&nbsp;: le signe &lt; est strict, il exclut l'égalité. La condition ET est donc fausse, même "
     "avec une présence&nbsp;: je suis la branche «&nbsp;non&nbsp;», la lampe s'éteint.",
     "le signe &lt; cité, l'égalité exclue, et l'état «&nbsp;éteinte&nbsp;».",
     ["«&nbsp;Elle s'allume, 80 lux c'est sombre.&nbsp;» — le comparateur n'est pas utilisé."]),
    ("Nouvelle condition&nbsp;: <b>L ≤ 80 ET présence</b> («&nbsp;ET présence&nbsp;» est gardé). Essai qui distingue les deux "
     "versions&nbsp;: <b>80 lux avec une présence</b> — l'ancienne version éteint, la nouvelle allume.",
     "≤ à la place de &lt;, «&nbsp;ET présence&nbsp;» conservé&nbsp;; un essai pile sur 80 lux, avec une présence, et le résultat "
     "des deux versions.",
     ["«&nbsp;L ≤ 80 OU présence&nbsp;» — la présence ne serait plus obligatoire.",
      "«&nbsp;Essai à 50 lux avec une présence&nbsp;» — les deux versions allument&nbsp;: l'essai ne distingue rien."]),
    ("Par exemple <b>79 lux sans présence</b>&nbsp;: la lampe doit rester éteinte, dans les deux versions (80 lux sans "
     "présence convient aussi).",
     "un essai <b>sans</b> présence, à une luminosité où la lampe s'allumerait avec une présence&nbsp;; le résultat "
     "attendu&nbsp;: éteinte.",
     ["«&nbsp;79 lux avec une présence&nbsp;» — la présence est là&nbsp;: l'essai ne prouve pas qu'elle est obligatoire.",
      "«&nbsp;120 lux sans présence&nbsp;» — la lampe serait éteinte de toute façon, à cause de la luminosité&nbsp;: l'essai "
      "ne teste pas la présence."]),
]


def epreuve():
    qs = ""
    for k, (q, et) in enumerate(EPREUVE_QUESTIONS, 1):
        qs += (f'<div class="question-ecrite"><label class="q" for="ep{k}">{k}. {q}</label>'
               f'<textarea id="ep{k}" rows="4" placeholder="Ta réponse, en phrases complètes"></textarea>'
               f'<details class="aide etayee"><summary>🪜 Coup de pouce — la phrase à compléter</summary>'
               f'<p>{et}</p></details></div>')
    corr = ""
    for k, (att, crit, contres) in enumerate(EPREUVE_CORRECTION, 1):
        cs = "".join(f'<li class="contre">✘ {c}</li>' for c in contres)
        corr += (f'<h4>Question {k}</h4><p class="copie"><b>✍️ Une réponse possible&nbsp;:</b> {att}</p>'
                 f'<p><b>🎯 Ce qui est attendu&nbsp;:</b> {crit}</p><ul>{cs}</ul>')
    return f"""
<div class="seance-panel" id="ep" role="tabpanel" aria-labelledby="tab-ep">
<section class="card">
  <h2>✍️ Épreuve écrite — l'éclairage de l'abri à vélos</h2>
  <p>Ici, <b>aucune proposition</b>&nbsp;: tu rédiges, comme au brevet. Compte une dizaine de minutes.</p>
  <p class="complement">Au brevet, l'épreuve de sciences porte sur deux disciplines sur trois, annoncées deux mois avant. À partir de la session 2027, si la technologie est choisie, elle compte pour <b>10 points</b>, en 30 minutes environ, dont <b>1 point</b> pour la maîtrise de la langue&nbsp;: écris des phrases complètes, avec les valeurs.
  <br>Ce mini-sujet n'est pas une épreuve entière&nbsp;: il entraîne trois gestes — suivre une branche, justifier avec les données, modifier et vérifier.</p>
  <h3>La situation</h3>
  <p><i>Situation fictive.</i> Au Lamentin, un contrôleur commande la lampe d'un abri à vélos. Toutes les secondes, il lit la luminosité L, en lux, et la présence d'un usager.
  <br>La lampe <b>s'allume</b> lorsque la luminosité est <b>strictement inférieure à 80 lux</b> <b>et</b> qu'une présence est détectée. Dans les autres cas, elle <b>s'éteint</b>.
  <br>Le contrôleur recommence ensuite une mesure.</p>
  <div class="doc"><p class="doc-titre">📄 Document 1 — l'algorigramme du contrôleur</p>{S.abri()}
  <p class="loupe-indice">🔍 Touche ou clique le schéma pour l'agrandir.</p></div>
  <div class="doc"><p class="doc-titre">📄 Document 2 — la condition d'origine, pour la question 3</p>
  <pre class="algo" data-code-colore="algo">L &lt; 80 ET présence</pre></div>
  {qs}
  <p class="note-relue">✍ Tes réponses seront relues par ton professeur&nbsp;: aucun bouton ne les note. Compare-les à la correction, puis coche la grille.</p>
  <details class="correction" id="epCorrection"><summary>📖 Correction complète — à ouvrir quand tes quatre réponses sont écrites</summary>
    {corr}
    <p class="retenir">🧠 À retenir&nbsp;: une justification cite la branche suivie, les valeurs et le signe du comparateur. Un bon essai est celui dont le résultat change selon ce qu'on veut vérifier.</p>
  </details>
  <div class="grille">
    <h3>☑ Ma grille — ce que ma copie montre</h3>
    <label><input type="checkbox" id="crit1"><span><b>Suivre la branche</b>&nbsp;: je nomme la branche suivie (questions 1 et 2).</span></label>
    <label><input type="checkbox" id="crit2"><span><b>Justifier avec les données</b>&nbsp;: j'écris les valeurs et le signe du comparateur (questions 1 et 2).</span></label>
    <label><input type="checkbox" id="crit3"><span><b>Modifier et vérifier</b>&nbsp;: je modifie la condition et je propose des essais qui vérifient (questions 3 et 4).</span></label>
  </div>
</section>
</div>"""


def main():
    par_manche = {m: [(i + 1, x) for i, x in enumerate(E) if x["m"] == m] for m in MANCHES}
    onglets, panneaux, checks, mjs = [], [], [], {}
    for m, M in MANCHES.items():
        exs = par_manche[m]
        total = len(exs)
        actif = " active" if m == 1 else ""
        onglets.append(f'<button class="seance-tab{actif}" role="tab" aria-selected="{"true" if m == 1 else "false"}" '
                       f'data-panel="m{m}" id="tab-m{m}" type="button">Manche {m}<small>{M["titre"]}</small>'
                       f'<span class="done" id="done-m{m}"></span></button>')
        nb_cles = sum(1 for _, x in exs if x["cle"])
        compte = f"{total} exercices" + (f", dont {nb_cles} indispensables 🔑" if nb_cles else "")
        corps = "".join(bloc_exercice(i, x) for i, x in exs)
        nxt, lib = SUIVANTE[m]
        panneaux.append(f"""
<div class="seance-panel{actif}" id="m{m}" role="tabpanel" aria-labelledby="tab-m{m}">
<section class="card">
  <h2>Manche {m} — {M["titre"]}</h2>
  <p>{e(fr(M["intro"]))} <b>{compte}.</b></p>
  <p class="complement">✍️ Après avoir choisi, entraîne-toi à expliquer ton cheminement en une ou deux phrases, sur une feuille de brouillon.</p>
  {corps}
  <p class="critere">🎯 <b>Critère de réussite&nbsp;:</b> au moins {M["seuil"]} réponses justes sur {total}.</p>
  <button class="btn check" data-check="{m}" type="button">✅ Vérifier la manche {m}</button>
  <div class="feedback" id="fb{m}" role="status"></div>
</section>{BANC if m == 3 else ""}{MAITRISE if m == 4 else ""}
<p class="page-suivante"><button class="btn vers-seance" data-vers="{nxt}" type="button">{lib}</button></p>
</div>""")
        att = ",".join(f"{json.dumps(f'q{i}')}:{json.dumps(fr(x['bonne']), ensure_ascii=False)}" for i, x in exs)
        checks.append(f"""  {m}: function(){{
    const att={{{att}}};
    const r=corriger(att);
    return {{score:r.ok, total:{total}, vides:r.vides, detail:r.detail, valide: r.ok >= {M["seuil"]}}};
  }}""")
        mjs[m] = dict(titre=M["titre"], seuil=M["seuil"], total=total, ids=[f"q{i}" for i, _ in exs],
                      titres={f"q{i}": fr(x["t"]) for i, x in exs})
    onglets.append('<button class="seance-tab" role="tab" aria-selected="false" data-panel="ep" id="tab-ep" '
                   'type="button">Épreuve<small>écrite</small><span class="done" id="done-ep"></span></button>')
    panneaux.append(epreuve())

    src = (ICI / "dnb_gabarit.html").read_text(encoding="utf-8")
    cc = ICI.parent / "_ressources-communes" / "code-colore"
    remplace = {
        "@@ONGLETS@@": "\n  ".join(onglets),
        "@@PANNEAUX@@": "\n".join(panneaux),
        "@@CHECKS@@": ",\n".join(checks),
        "@@MANCHES_JS@@": json.dumps({str(k): v for k, v in mjs.items()}, ensure_ascii=False),
        "@@TOTAL@@": str(NB),
        "@@NBMANCHES@@": str(len(MANCHES)),
        "@@CODE_COLORE_CSS@@": (cc / "code-colore.css").read_text(encoding="utf-8").strip(),
        # « </script> » écrit dans un commentaire du fichier fermerait la balise : on l'écrit « <\/script> »
        "@@CODE_COLORE_JS@@": (cc / "code-colore.js").read_text(encoding="utf-8").strip().replace("</script", "<\\/script"),
        "@@SVG:voyants@@": S.SCHEMAS["voyants"](),
    }
    for forme in ("terminal", "rectangle", "losange", "parallelogramme"):
        remplace[f"@@ICONE:{forme}@@"] = S.icone(forme).replace('width="52" height="32"', 'width="64" height="40"')
    for k, v in remplace.items():
        assert k in src, k
        src = src.replace(k, v)
    src = src.replace("</head>", "<style id=\"dnb17-style\">" + AUTO_TEST_STYLE + "</style>\n</head>", 1)
    lien = (
        '<p class="sous"><a href="atelier_toulouse_algorigrammes.html">'
        '🧩 Atelier complémentaire : algorigrammes et tableaux, 9 situations</a>'
        ' · avec jumeaux numériques, sans effet sur la note.</p>\n'
    )
    src = src.replace('<div class="badges">', lien + '<div class="badges">', 1)
    reste = re.findall(r"@@[A-Z_:a-z]+@@", src)
    assert not reste, reste
    cible = pathlib.Path(sys.argv[1])
    cible.write_text(src, encoding="utf-8")
    comptes = [PLACES.count(k) for k in range(4)]
    print(f"{cible.name} — {NB} exercices, {len(MANCHES)} manches + l'épreuve écrite, {len(src)} octets")
    print(f"places de la bonne réponse (1 à 4) : {' '.join(str(p + 1) for p in PLACES)} · répartition {comptes}")
    print("À rejouer maintenant : onglets_clavier, retrait_validation, onglets_seance, entete_telephone (--ecrire).")


if __name__ == "__main__":
    main()
