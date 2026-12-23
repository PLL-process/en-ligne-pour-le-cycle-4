// Recette locale de la rafale : exécute la source exacte dans une VM Node.
// node test_rafale.cjs [source.ep] ; le navigateur réel reste une recette séparée.
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const ep=fs.readFileSync(process.argv[2] || require('path').join(__dirname,'ep-dnb-rafale.ep'),'utf8');
const js=ep.match(/<script>([\s\S]*?)<\/script>/)[1];
const desc=ep.match(/<desc id="epraD">(.*?)<\/desc>/)[1];
const els={};const node=()=>({attr:{},textContent:'',hidden:false,children:[],setAttribute(k,v){this.attr[k]=v},appendChild(n){this.children.push(n)},set innerHTML(v){this.children=[]}});
['ep-dnb-rafale','epraVent','epraPts','epraMes','epraD','epraEcrit','epraEcritAttente'].forEach(id=>els[id]=node());els.epraD.textContent=desc;
let opt;
let ctx={document:{getElementById:id=>els[id],createElementNS:()=>node()},window:{EssaiPredit:true},EssaiPredit:(f,o)=>opt=o,console};vm.runInNewContext(js,ctx);
let failures=0,passed=0;
function check(name,good){if(good)passed++;else{console.log('FAIL',name);failures++;}}
for(let t of [0,10,20,30,40,50,60]){
 opt.appliquer({pas:10,n:t/10+1,courbe:true});let points=els.epraPts.children.filter((_,i)=>i%2===0);
 const vals=[40,40,63,110,63,40,40].slice(0,t/10+1);
 check('mesures et géométrie '+t,JSON.stringify(points.map(p=>[p.attr.cx,p.attr.cy,p.attr.class]))===JSON.stringify(vals.map((v,i)=>[40+50*i,196-1.25*v,'pt'+(v>90?' alerte':'')])));
}
for(let n=0;n<3;n++){
 opt.appliquer({pas:60,n,courbe:false});
 check('cacher courbe '+n,els.epraVent.attr.class==='vent cache');
 check('pas de révélation des données non vues '+n,!/110|18|42/.test(els.epraD.textContent));
 check('question écrite après essai '+n,els.epraEcrit.hidden&& !els.epraEcritAttente.hidden);
}
opt.appliquer({pas:60,n:2,courbe:true});
check('2 points 40',els.epraPts.children.length===4 && !els.epraPts.children.some(p=>p.attr.class==='pt alerte'));
check('description révélée juste',/18 s à 42 s/.test(els.epraD.textContent)&&/24 s à 36 s/.test(els.epraD.textContent));
check('question révélée',!els.epraEcrit.hidden&&els.epraEcritAttente.hidden);
check('texte révélation pointe',/24 s à 36 s/.test(opt.essais[0].etapes[2].texte));
check('impression état visible',opt.imprimer.courbe===true&&opt.imprimer.n===7);
check('clés intactes',opt.essais[0].juste===1&&opt.essais[1].juste===1);
check('grille graduations présentes',ep.includes('M34 196H40M34 146H40M34 96H40M34 46H40'));
check('axe temps 7 graduations alignées', [0,10,20,30,40,50,60].every(t=>new RegExp('<text class="t" x="'+(40+5*t)+'" y="218"[^>]+>'+t+' s</text>').test(ep)));
console.log({passed,failures});if(failures)process.exitCode=1;
