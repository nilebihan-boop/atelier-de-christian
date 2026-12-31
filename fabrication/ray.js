const fs=require('fs');const h=fs.readFileSync('../index.html','utf8');const js=h.slice(h.lastIndexOf('<script>')+8,h.lastIndexOf('</script>'));
const cut=(a,b)=>{const i=js.indexOf(a);if(i<0)throw a;return js.slice(i,js.indexOf(b,i))};
const src=js.slice(js.indexOf('{')+1,js.indexOf('const KEY='))+'let S={v:{},bois:"Noyer",pl:{L:2000,l:200,p:0}};'+cut('let AJ=null','const vit=');
const rayon=fs.readFileSync('rayon.js','utf8');
new Function(src+rayon+`
const v0=p=>{const o={H:p.H[0],D:p.D[0],E:p.E?p.E[0]:0,prj:p};for(const k in p.A||{})o[k]=p.A[k][0];return o};
for(const p of P){const xs=pieces(p,compl?compl(p,v0(p)):v0(p));for(const x of xs){if(!x.poly)continue;const r=rayon(x);console.log(p.id.padEnd(12),x.n.padEnd(26),(x.H||'')+'x'+Math.round(x.dm),'ep',x.ep,'pts',x.poly.length,JSON.stringify(r),'trous',JSON.stringify((x.trous||[]).map(t=>t.length)),JSON.stringify(x.brut||null))}}
console.log(Object.keys(pieces(P.find(p=>p.id==='chantournee'),v0(P.find(p=>p.id==='chantournee')))[0]))`)();
