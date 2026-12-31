// Toutes les cotes principales et réglables changées : le PDF pas à pas les reprend-il ? node t10.js part total dossier
const {chromium}=require('playwright');const fs=require('fs');const part=+process.argv[2],N=+process.argv[3];
const mock=(ex)=>{const docs=ex;window.__pdf=[];const L=[];window.claude={use:async n=>n==='downloads'?{save:async({filename,data})=>{const b=typeof data==='string'?data:await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(data)});window.__pdf.push([filename,b]);return{status:'saved'}}}:n==='user'?{id:async()=>'u_1'}:{doc:p=>({onSnapshot(f){L.push(f);setTimeout(()=>f({exists:!!docs[p],data:()=>docs[p],metadata:{}}),300)},async set(d){docs[p]=d;window.__docs=docs;L.forEach(f=>f({exists:true,data:()=>d,metadata:{}}))}})}}};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage({viewport:{width:1280,height:800},reducedMotion:'reduce'});pg.on('pageerror',e=>console.log('ERR',e.message,(e.stack||'').slice(0,300)));pg.on('console',m=>m.type()=='error'&&!/ERR_|Failed to load/.test(m.text())&&console.log(m.text().slice(0,300)));
await pg.route('**/three.min.js',r=>r.fulfill({path:'node_modules/three/build/three.min.js',contentType:'text/javascript'}));
await pg.route('**/jspdf.umd.min.js',r=>r.fulfill({path:'node_modules/jspdf/dist/jspdf.umd.min.js',contentType:'text/javascript'}));
await pg.addInitScript(mock,{});await pg.goto('file://'+require('path').resolve('../index.html'));
 const N2=+process.argv[3],part2=+process.argv[2],D=process.argv[4]+'/';pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>{if(/ordre :/.test(m.text()))console.log('C',m.text())});
 const ids=(await pg.$$eval('#pick button',a=>a.map(x=>x.dataset.p))).filter((x,i)=>i%N2===part2);
 for(const id of ids){await pg.evaluate(i=>{location.hash=i},id);await pg.waitForFunction(i=>document.querySelector(`[data-p=${i}]`).getAttribute('aria-pressed')==='true',id);
  const r=await pg.evaluate(async()=>{const a=[];for(const k of [...document.querySelectorAll('#ctls input.num')].map(e=>e.id)){const e=document.getElementById(k);const o=+e.value,lo=+e.min,hi=+e.max;const n=Math.round(o+(hi-o)*.4)===o?Math.max(lo,o-1):Math.round(o+(hi-o)*.4);e.value=n;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));a.push([k,o,+document.getElementById(k).value])}
   window.__pdf=[];document.querySelector('#pdf2').click();for(let i=0;i<300&&!window.__pdf.length;i++)await new Promise(r=>setTimeout(r,50));return{a,e:document.querySelector('#ecarts').textContent,p:window.__pdf[0]?.[1],et:[...document.querySelectorAll('#etapes li span')].map(x=>x.lastChild.textContent)}});
  const ch=r.a.filter(q=>q[1]!==q[2]);if(!r.p){console.log('PAS DE PDF',id);continue}
  require('fs').writeFileSync(D+id+'.pdf',Buffer.from(r.p,'base64'));require('fs').writeFileSync(D+id+'.json',JSON.stringify({ch,e:r.e,et:r.et}));}
 await b.close()})();
