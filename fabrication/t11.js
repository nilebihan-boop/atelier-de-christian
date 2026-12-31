// Reprise d'une ancienne sauvegarde (étapes renumérotées), lames et rabotage réglables.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+require('path').resolve('../index.html'));await p.evaluate(()=>localStorage.setItem('carnet-tournage-1',JSON.stringify({p:'puissance',fait:{puissance:[0,4],bol:[6]},tu:{puissance:6},t:5})));await p.reload();await p.waitForTimeout(400);
const etat=()=>p.evaluate(()=>[...document.querySelectorAll('#etapes input')].map((x,i)=>x.checked?i:'').join(' ').trim());
console.log('coches 0,4 → 0,6 :',await etat());await p.reload();await p.waitForTimeout(400);console.log('inchangé après relecture :',await etat());
await p.evaluate(()=>{location.hash='service'});await p.waitForTimeout(200);await p.click('#t-machines');const r=()=>p.evaluate(()=>[document.querySelector('#regl').textContent.slice(0,70),document.querySelector('#debit .big').textContent]);
console.log(await r());await p.check('#lm [value="19"]');await p.uncheck('#lm [value="6"]');await p.fill('#m-rab','8');console.log(await r());console.log(await p.evaluate(()=>[document.documentElement.scrollWidth,document.querySelector('#regl').textContent.match(/courbe serrée[^.]*/)?.[0]]));
const w=await p.$('.mach');await w.screenshot({path:process.argv[2]+'/mach.png'});await p.click('#t-etapes');await (await p.$('#o-etapes')).screenshot({path:process.argv[2]+'/eta.png'});await b.close()})()
