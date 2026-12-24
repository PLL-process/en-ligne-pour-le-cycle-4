import {chromium} from 'playwright'; import fs from 'node:fs'; import path from 'node:path'; import {pathToFileURL} from 'node:url';
const html=`<!DOCTYPE html><html lang="fr"><meta charset="utf-8"><textarea id="b"></textarea><button id="btnReset">x</button><script>
var e=document.getElementById('b');var v=localStorage.getItem('rep_voisin');if(v!==null)e.value=v;e.addEventListener('input',()=>localStorage.setItem('rep_voisin',e.value));
document.getElementById('btnReset').onclick=()=>{localStorage.removeItem('seq');location.reload()};</script>`;
const d=fs.mkdtempSync('/tmp/race-'); const f=path.join(d,'page.html'); fs.writeFileSync(f,html);
import('node:http');const http=(await import('node:http')).default;const srv=http.createServer((q,r)=>{r.setHeader('content-type','text/html; charset=utf-8');r.end(fs.readFileSync(decodeURIComponent(q.url)))});await new Promise(o=>srv.listen(0,'127.0.0.1',o));const U='http://127.0.0.1:'+srv.address().port;const b=await chromium.launch(); let perdus=0;
for(let i=0;i<20;i++){const c=await b.newContext();const p=await c.newPage();await p.goto(process.argv[2]==='http'?U+f:pathToFileURL(f).href);await p.evaluate(()=>{localStorage.clear()});await p.reload();await p.waitForTimeout(350);
 await p.evaluate(()=>{const e=document.getElementById('b');e.value='TEMOIN';e.dispatchEvent(new Event('input',{bubbles:true}))});await p.waitForTimeout(1300);
 const a=await p.evaluate(()=>localStorage.getItem('rep_voisin'));await p.evaluate(()=>document.getElementById('btnReset').click());await p.waitForTimeout(450);await p.waitForLoadState('load');await p.waitForTimeout(700);
 const z=await p.evaluate(()=>localStorage.getItem('rep_voisin'));if(z!=='TEMOIN'){perdus++;await p.waitForTimeout(1500);console.log(i,'avant',a,'après',z,'puis',await p.evaluate(()=>localStorage.getItem('rep_voisin')))}
 await c.close();}
console.log('perdus',perdus,'/ 20');await b.close();srv.close();
