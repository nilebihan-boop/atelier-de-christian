// cotes modifiables : on change des cases réelles dans la page et on contrôle ce qui suit
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage({viewport:{width:1280,height:900},reducedMotion:'reduce'});pg.on('pageerror',e=>console.log('ERR',e.message,(e.stack||'').slice(0,300)));
await pg.route('**/three.min.js',r=>r.fulfill({path:'node_modules/three/build/three.min.js',contentType:'text/javascript'}));
await pg.addInitScript(()=>{const o=window.setTimeout;window.setTimeout=(f,t,...a)=>t===30||t===200?0:o(f,t,...a)});
pg.setDefaultTimeout(6000);await pg.goto('file://'+require('path').resolve('../index.html'));await pg.click('#t-plan');
const va=async(id,part)=>{await pg.evaluate(i=>{location.hash=i},id);await pg.waitForFunction(i=>document.querySelector(`[data-p=${i}]`).getAttribute('aria-pressed')==='true',id);if(part)await pg.click(`#parts [data-i="${part}"]`)};
const met=async(i,t,n)=>{const s=`#cotes [data-i="${i}"][data-t="${t}"]`;await pg.fill(s,String(n));await pg.press(s,'Enter');await pg.waitForTimeout(60);return[await pg.inputValue(s),await pg.textContent('#suivi')]};
const etat=async()=>pg.evaluate(()=>({H:document.querySelector('#nH').value,D:document.querySelector('#nD').value,ch:[...document.querySelectorAll('#lch li')].map(l=>[...l.querySelectorAll('span b')].map(x=>x.textContent).join('+')+'='+l.querySelector('p b').textContent)}));
await va('caisse',1);console.log('côté 444->500',await met(0,'c',500),JSON.stringify(await etat()));await pg.click('#parts [data-i="0"]');console.log('ép 18->22',await met(6,'c',22),JSON.stringify(await etat()));
await va('banc',2);console.log('épaulement->700',await met(1,'c',700),JSON.stringify(await etat()));
await va('bougeoir');console.log(await pg.$$eval('#cotes tr',a=>a.map(r=>r.textContent.slice(0,22)+'|'+[...r.querySelectorAll('input')].map(x=>x.value))));console.log('ventre',await met(3,'r',44));console.log('ventre z',await met(3,'z',90));console.log('pied Ø',await met(5,'r',100));
await pg.screenshot({path:'u1.png',fullPage:true});
await va('pateres');console.log('tenon',await met(3,'r',18),await met(3,'z',24));
await va('bol');console.log('pied',await met(4,'r',96),(await pg.textContent('#etapes')).match(/pied de Ø \d+/));
console.log('limite',await met(1,'r',900));
await pg.reload();console.log('après rechargement',await pg.inputValue('#cotes [data-i="4"][data-t="r"]'));
await pg.click('#raz');console.log('origine',await pg.inputValue('#cotes [data-i="4"][data-t="r"]'));
// part des cotes modifiables
const ids=await pg.$$eval('#pick button',a=>a.map(x=>x.dataset.p));let tot=0,ed=0;const li=[];for(const id of ids){await va(id);const n=await pg.$$eval('#parts button',a=>a.length)||1;for(let k=0;k<n;k++){if(n>1)await pg.evaluate(k=>document.querySelectorAll('#parts button')[k].click(),k);const r=await pg.$$eval('#cotes tr',a=>a.map(r=>[r.querySelectorAll('input').length,r.querySelectorAll('strong').length,r.children[1].textContent+' '+[...r.querySelectorAll('strong')].map(x=>x.textContent)]));for(const q of r){tot+=q[0]+q[1];ed+=q[0];if(q[1])li.push(id+':'+q[2])}}}console.log('cases',tot,'modifiables',ed);console.log(li.join(' ; ').slice(0,5000));
await b.close()})()
