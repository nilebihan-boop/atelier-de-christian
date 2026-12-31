// contrôle des assemblages : échantillonne chaque pièce et cherche recouvrements et pièces isolées
const fs=require('fs');const js=fs.readFileSync('_all.js','utf8');const end=js.indexOf('const KEY=');const pi=js.indexOf('const pieces='),pe=js.indexOf('\n',js.indexOf('const tous='));
const T=require('./node_modules/three/build/three.min.js');
const mode=process.argv[2]||'def',only=process.argv[3];
new Function('T','mode','only',js.slice(0,end).replace('{','')+js.slice(pi,pe)+`
const val0=p=>({H:p.H[0],D:p.D[0],E:p.E?p.E[0]:0,...(p.T?{T:p.T[0]}:{})});
const inP=(a,x,y)=>{let c=0;for(let i=0,j=a.length-1;i<a.length;j=i++)if((a[i][1]>y)!==(a[j][1]>y)&&x<(a[j][0]-a[i][0])*(y-a[i][1])/(a[j][1]-a[i][1])+a[i][0])c=!c;return c};
const at=(a,z)=>{for(let i=1;i<a.length;i++)if(a[i][0]>=z&&a[i-1][0]<=z&&a[i][0]>a[i-1][0])return a[i-1][1]+(a[i][1]-a[i-1][1])*(z-a[i-1][0])/(a[i][0]-a[i-1][0]);return 0};
const inS=(x,q,m)=>{if(x.poly)return Math.abs(q.z)<x.ep/2-m&&inP(x.poly,q.x,q.y)&&!(x.trous||[]).some(t=>inP(t,q.x,q.y));if(q.y<m||q.y>x.H-m)return false;const r=Math.hypot(q.x,q.z);if(r>at(x.o,q.y)-m)return false;if(x.inn&&r<at(x.inn,q.y))return false;return true};
const vs=mode==='def'?p=>[val0(p)]:p=>{const o=[];for(const k of['H','D','E','T'])if(p[k])for(const n of[p[k][1],p[k][2]])o.push({...val0(p),[k]:n});const a=val0(p),b=val0(p);for(const k of['H','D','E','T'])if(p[k]){a[k]=p[k][1];b[k]=p[k][2]}return[...o,a,b]};
const R=Math.PI/180;let tot=0;
for(const p of P){if(only&&!only.split(',').includes(p.id))continue;const ms={};for(const v of vs(p)){const xs=pieces(p,v);if(!xs[0].pos)continue;const inst=[];
 for(const x of xs)x.pos.forEach((q,i)=>{const e=new T.Euler(q[3]*R,q[4]*R,q[5]*R,q[7]||'XYZ'),m=new T.Matrix4().compose(new T.Vector3(q[0],q[1],q[2]),new T.Quaternion().setFromEuler(e),new T.Vector3(1,1,1)),inv=m.clone().invert();const pts=[];
  if(x.poly){const a=Math.min(...x.poly.map(q=>q[0])),b=Math.max(...x.poly.map(q=>q[0])),n1=Math.min(60,Math.max(5,Math.round((b-a)/5))),n2=Math.min(60,Math.max(5,Math.round(x.H/5)));for(let i=0;i<=n1;i++)for(let j=0;j<=n2;j++){const X=a+(b-a)*(i+.01)/(n1+.02),Y=x.H*(j+.01)/(n2+.02);if(inP(x.poly,X,Y)&&!(x.trous||[]).some(t=>inP(t,X,Y)))for(const z of[-.499,-.25,0,.25,.499])pts.push(new T.Vector3(X,Y,z*x.ep))}}
  else for(let j=0;j<=30;j++){const Y=x.H*(j+.01)/30.02,r=at(x.o,Y);for(const k of[0,.5,.98])for(let a=0;a<16;a++)pts.push(new T.Vector3(r*k*Math.cos(a*Math.PI/8),Y,r*k*Math.sin(a*Math.PI/8)))}
  const w=pts.filter(q=>inS(x,q,-.6)).map(q=>q.clone().applyMatrix4(m));const bb=new T.Box3().setFromPoints(w);inst.push({x,i,m,inv,w,bb,c:0})});
 const t=new T.Vector3();
 for(let a=0;a<inst.length;a++)for(let b=0;b<inst.length;b++){if(a===b)continue;const A=inst[a],B=inst[b];if(!A.bb.clone().expandByScalar(1.2).intersectsBox(B.bb))continue;let n=0,c=0;const bx=new T.Box3();for(const q of A.w){t.copy(q).applyMatrix4(B.inv);if(inS(B.x,t,.6)){n++;bx.expandByPoint(q)}else if(!c&&inS(B.x,t,-1.1))c=1}
  if(n||c){A.c=B.c=1}if(n){const s=bx.getSize(new T.Vector3());const k=A.x.n+' dans '+B.x.n;const d=Math.max(s.x,s.y,s.z);if(!ms[k]||ms[k].d<d)ms[k]={d,s:[s.x,s.y,s.z].map(Math.round).join('x'),v:JSON.stringify(v)}}}
 for(const A of inst)if(!A.c)ms['ISOLÉ '+A.x.n]={s:'',v:JSON.stringify(v)}}
 const e=Object.entries(ms);if(e.length){tot++;console.log('#'+p.id);for(const[k,o]of e)console.log('  '+k+' '+o.s+(mode==='def'?'':' '+o.v))}}
console.log('projets signalés',tot);`)(T,mode,only);
