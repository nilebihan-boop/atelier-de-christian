const fs=require('fs');const h=fs.readFileSync('../index.html','utf8');const js=h.slice(h.lastIndexOf('<script>')+8,h.lastIndexOf('</script>'));fs.writeFileSync('_all.js',js);
const T=require('./node_modules/three/build/three.min.js');const mode=process.argv[2]||'def',only=process.argv[3];
const cut=(a,b)=>{const i=js.indexOf(a);if(i<0)throw a;return js.slice(i,js.indexOf(b,i))};
const src=js.slice(js.indexOf('{')+1,js.indexOf('const KEY='))+'let S={m:{per:40},v:{},bois:"Noyer",pl:{L:2000,l:200,p:0}};'+cut('let AJ=null','const vit=')+cut('const CHA={','const chaines')+cut('const chaines','const nf');
const asm=fs.readFileSync('asm.js','utf8');const body=asm.slice(asm.indexOf('const inP='),asm.indexOf('const vs=')).replace("inP(x.poly,q.x,q.y)","(inP(x.poly,q.x,q.y)||m<0&&pres(x.poly,q.x,q.y,-m))");
const run=asm.slice(asm.indexOf('const R=Math.PI'),asm.indexOf('`)(T,mode'));
new Function('T','mode','only',src+`
const pres=(a,x,y,d)=>{for(let i=0,j=a.length-1;i<a.length;j=i++){const[X,Y]=a[j],u=a[i][0]-X,w=a[i][1]-Y,L=u*u+w*w,t=L?Math.max(0,Math.min(1,((x-X)*u+(y-Y)*w)/L)):0;if(Math.hypot(x-X-t*u,y-Y-t*w)<=d)return true}return false};
const val0=p=>{const o={H:p.H[0],D:p.D[0],E:p.E?p.E[0]:0};for(const k in p.A||{})o[k]=p.A[k][0];return o};
`+body+`
const ks=p=>['H','D','E',...Object.keys(p.A||{})].filter(k=>k.length>1?0:(p[k]&&p[k].length)||p.A?.[k]),rg=(p,k)=>'HDE'.includes(k)?p[k]:p.A[k];
const vs=p=>{const o=[val0(p)];if(mode==='def')return o;for(const k of ks(p))for(const n of[1,2])o.push({...val0(p),[k]:rg(p,k)[n]});for(const n of[1,2]){const a=val0(p);for(const k of ks(p))a[k]=rg(p,k)[n];o.push(a)}const g=s=>{let x=s;return()=>(x=(x*16807)%2147483647)/2147483647};const r=g(7);for(let i=0;i<(mode==='geo'?40:6);i++){const a=val0(p);for(const k of ks(p)){const q=rg(p,k);a[k]=Math.round(q[1]+r()*(q[2]-q[1]))}o.push(a)}return o};
if(mode==='geo'||mode==='def'){let nch=0,bad={},nv=0;const min={};
for(const p of P)for(const v0 of vs(p)){nv++;const v=compl(p,v0),sv=JSON.stringify(v0);let xs;try{xs=pieces(p,v)}catch(e){bad[p.id+' ERR '+e.message]=sv;continue}
 const txt=[...etapes(p,v).map(e=>e.t+(G[e.g]?'':'??')),...(DET[p.id]?Object.values(DET[p.id](v)).flatMap(o=>[...(o.l||[]),(o.s||'').replace(/<[^>]*>/g,' ')]):[]),p.dit?p.dit(v):'',p.aussi?p.aussi(v):''].join(' ');const m=txt.match(/.{15}(undefined|NaN|\\?\\?|\\$\\{|\\d\\.\\d{3,}).{0,10}/);if(m&&!/ [MLd]/.test(m[0].slice(0,3))&&!/^[^<]*(path|rect|M|L)/.test(m[0]))bad[p.id+' TEXTE '+m[0]]=sv;if(FORCE[p.id]&&FORCE[p.id].split(' ').length!==p.e(v).length)bad[p.id+' FORCE']=1;
 for(const x of xs){const k=p.id+' '+x.n;if(x.poly){const a=[...x.poly,...(x.trous||[]).flat()];if(a.some(q=>!isFinite(q[0]+q[1])||q[1]<-.01||q[1]>x.H+.01||Math.abs(q[0]-x.cx)>x.l/2+.01))bad[k+' poly']=sv;for(const c of x.cc)if(typeof c[1]==='number'?!isFinite(c[1])||c[1]<=0:/undefined|NaN/.test(c[1]))bad[k+' cc '+c]=sv;continue}
  const o=x.o;for(let i=1;i<o.length;i++)if(!(o[i][0]>=o[i-1][0]-1e-6)||!(o[i][1]>=0))bad[k+' z']=sv;
  if(x.inn){const n=x.inn.map(q=>q[0]),lo=Math.min(...n),hi=Math.max(...n);let m=99;for(let z=lo+.3;z<hi;z+=.5){const i=at(x.inn,z);if(i<0)bad[k+' neg']=sv;m=Math.min(m,at(o,z)-i)}if(m<3&&(!min[k]||m<min[k][0]))min[k]=[+m.toFixed(1),sv]}}
 for(const[n,t,...s]of chaines(p,v)){nch++;const y=s.reduce((a,q)=>a+q[1],0);if(!(Math.abs(y-t)<.55)||s.some(q=>!(q[1]>=0)))bad[p.id+' CHAINE '+n]=t+' / '+s.map(q=>q[1]).join('+')+' '+sv}}
console.log(nv,'jeux de cotes,',nch,'chaînes');console.log(bad);console.log('parois minces',min)}
else {`+run+`}`)(T,mode,only);
