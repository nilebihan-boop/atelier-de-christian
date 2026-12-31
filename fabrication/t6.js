const {chromium}=require('playwright');const fs=require('fs');const part=+process.argv[2],N=+process.argv[3];
const mock=(ex)=>{const docs=ex;window.__pdf=[];const L=[];window.claude={use:async n=>n==='downloads'?{save:async({filename,data})=>{const b=typeof data==='string'?data:await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(data)});window.__pdf.push([filename,b]);return{status:'saved'}}}:n==='user'?{id:async()=>'u_1'}:{doc:p=>({onSnapshot(f){L.push(f);setTimeout(()=>f({exists:!!docs[p],data:()=>docs[p],metadata:{}}),300)},async set(d){docs[p]=d;window.__docs=docs;L.forEach(f=>f({exists:true,data:()=>d,metadata:{}}))}})}}};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage({viewport:{width:1280,height:800},reducedMotion:'reduce'});pg.on('pageerror',e=>console.log('ERR',e.message,(e.stack||'').slice(0,300)));pg.on('console',m=>m.type()=='error'&&!/ERR_|Failed to load/.test(m.text())&&console.log(m.text().slice(0,300)));
await pg.route('**/three.min.js',r=>r.fulfill({path:'node_modules/three/build/three.min.js',contentType:'text/javascript'}));
await pg.route('**/jspdf.umd.min.js',r=>r.fulfill({path:'node_modules/jspdf/dist/jspdf.umd.min.js',contentType:'text/javascript'}));
await pg.addInitScript(mock,{});await pg.goto('file://'+require('path').resolve('../index.html'));
const ids=(await pg.$$eval('#pick button',a=>a.map(x=>x.dataset.p))).map((x,i)=>[x,i]).filter(([x,i])=>process.argv[4]?process.argv[4].split(',').includes(x):i%N==part);
fs.mkdirSync('pdf',{recursive:true});await pg.evaluate(()=>{const o=window.setTimeout;window.setTimeout=(f,t,...a)=>t===30||t===200?0:o(f,t,...a)});
if(part===0&&!process.argv[4]){const k=await pg.evaluate(async()=>{window.__pdf=[];document.querySelector("#pdfm").click();for(let i=0;i<200&&!window.__pdf.length;i++)await new Promise(r=>setTimeout(r,50));return window.__pdf[0]});if(k)fs.writeFileSync("../carnet-reglage-machines.pdf",Buffer.from(k[1],"base64"));else console.log("RATE carnet",await pg.textContent("#infom"))}
for(const[id,i]of ids){await pg.evaluate(id=>{location.hash=id},id);await pg.waitForFunction(id=>document.querySelector(`[data-p=${id}]`).getAttribute('aria-pressed')==='true',id);
 // essence conseillée
 const k=await pg.evaluate(async()=>{window.__pdf=[];document.querySelector('#pdf').click();for(let i=0;i<200&&!window.__pdf.length;i++)await new Promise(r=>setTimeout(r,50));return window.__pdf[0]});
 if(!k){console.log('RATE',id,await pg.textContent('#info'));continue}fs.writeFileSync(`pdf/${String(i).padStart(2,'0')}-${id}.pdf`,Buffer.from(k[1],'base64'))}
await b.close()})()
