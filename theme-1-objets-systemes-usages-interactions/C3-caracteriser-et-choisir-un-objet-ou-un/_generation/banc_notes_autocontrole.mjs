import {readFileSync} from "node:fs";
import vm from "node:vm";
import assert from "node:assert/strict";
let ok=0, total=0;
for (const path of process.argv.slice(2)) {
  const page=readFileSync(path,"utf8");
  const check=page.match(/const CHECKS = \{([\s\S]*?)\n\};/)[0];
  const short=path.includes("hangzhou")
    ? "F4 : 58 kg éq., 5,6 g/km. Limite : 18,9 kg. À Fort-de-France, exiger la tenue à la corrosion."
    : "S1+S2+S6 : baisse 11,5 °C. Chiffrer coût, énergie et serveurs retirés. Vérifier en place; à Fort-de-France, tenir compte de l'air chaud.";
  let written="", flags=[false,false,false,false];
  const ctx=vm.createContext({val:()=>written,$:id=>({checked:flags[Number(id.slice(-1))-1]}),document:{querySelectorAll:()=>flags.map(checked=>({checked}))},window:{__exp:{}}});
  vm.runInContext(check+"\nresult=()=>CHECKS[5]()",ctx);
  const cases=[
    ["vide", "", [false,false,false,false],false],
    ["vide, cases déclarées", "   ", [true,true,true,true],false],
    ["numéros répétés", "12. ".repeat(45), [false,false,false,false],false],
    ["note concise, non relue", short, [false,false,false,false],false],
    ["note concise, relecture déclarée", short, [true,true,true,true],true],
    ["relecture incomplète", short,[true,true,false,true],false],
    ["longue note, pas relue",short.repeat(3),[false,false,false,false],false],
    ["contenu libre, relecture déclarée", "Une proposition à discuter avec le professeur.",[true,true,true,true],true]
  ];
  for (const [label,text,checks,ready] of cases){
    written=text; flags=checks;
    const r=ctx.result();
    total++;
    try{assert.equal(r.valide,ready);assert.equal(r.total,1);assert.equal(r.score,ready?1:0); ok++;}
    catch(e){console.log(path.split("/").at(-1),label,"FAIL",r.valide,r.extra);}
  }
  total++;
  if(/autocontrôle|relecture/i.test(ctx.result().extra)&&!/note (contient|tient)/i.test(ctx.result().extra)) ok++;
  else console.log(path.split("/").at(-1),"statut explicite FAIL");
}
console.log(ok+"/"+total);
if(ok!==total)process.exitCode=1;
