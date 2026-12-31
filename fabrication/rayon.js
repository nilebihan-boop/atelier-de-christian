// Plus petit rayon creux (c) et bombé (b) d'un contour, en mm ; les angles vifs ne comptent pas
const rayon=x=>{const o={c:1e9,b:1e9},lit=(a,creux)=>{const n=a.length;let A=0;for(let i=0;i<n;i++){const p=a[i],q=a[(i+1)%n];A+=p[0]*q[1]-q[0]*p[1]}const s=A>0?1:-1,V=[];
  for(let i=0;i<n;i++){const p=a[(i+n-1)%n],q=a[i],r=a[(i+1)%n],u=[q[0]-p[0],q[1]-p[1]],w=[r[0]-q[0],r[1]-q[1]],l=Math.hypot(...u),m=Math.hypot(...w);V.push(l<.01||m<.01?null:{t:s*Math.atan2(u[0]*w[1]-u[1]*w[0],u[0]*w[0]+u[1]*w[1]),l,m})}
  const ok=z=>z&&Math.abs(z.t)>.03&&Math.abs(z.t)<.6;for(let i=0;i<n;i++){const z=V[i],y=V[(i+n-1)%n],w=V[(i+1)%n];if(!ok(z)||!(ok(y)&&y.t*z.t>0||ok(w)&&w.t*z.t>0))continue;const k=creux||z.t<0?'c':'b';o[k]=Math.min(o[k],Math.min(z.l,z.m)/Math.abs(z.t))}};
  lit(x.poly);for(const t of x.trous||[])if(t.length===120)lit(t,1);return{c:o.c<1e8?Math.round(o.c):0,b:o.b<1e8?Math.round(o.b):0}};
// Scie à ruban : rayons mini et dents d'après la notice de la Sabre-300, pages 34 à 36
const LAMES=[[13,82],[10,64],[6,27]],large=r=>r?(LAMES.find(l=>r>=l[1])||LAMES[2])[0]:16,dents=h=>h<=19?6:4;
const haut=x=>{const b=x.brut;return b.c||b.s||(b.d?b.ep:b.e)};
// {l largeur, d dents par pouce, h guides hauts, n remarque} ; k pièces superposées
const scie=(x,k=1)=>{const h=haut(x)*k;let l=16,n='';if(x.brut.d)l=large(x.brut.d/2);else if(!x.brut.c){const{c,b}=rayon(x),R=[c>=26?c:0,b>=26?b:0].filter(Boolean);
    if(R.length)l=large(Math.max(27,Math.min(...R)));if(c&&c<26){l=6;n=c<5?'détails fins à reprendre à la râpe et à la lime':`creux de rayon ${c} à percer ou à entailler avant de scier`}if(b>=4&&b<26)n+=(n?', ':'')+`arrondis de rayon ${b} à finir à la ponceuse`}
  return{l,d:dents(h),h:Math.ceil((h+4)/5)*5,n}};
const lame=(x,k)=>{const q=scie(x,k);return`lame de ${q.l} mm à ${q.d} dents par pouce, guides hauts à ${q.h} mm de la table${q.n?', '+q.n:''}`};
const trop=xs=>xs.some(q=>q.brut&&q.brut.L>S.m.gor),longues=xs=>trop(xs)?`Pièces de plus de ${S.m.gor} mm : les couper à longueur à la scie à onglet, circulaire ou à main. Le bâti de la scie à ruban arrête la planche.`:'';
// Tour : crans de courroie d'après la notice du Coronet Envoy, page 19
const CRANS=[[1,100,750],[2,220,1650],[3,520,3800]],r50=n=>Math.round(n/50)*50;
const vit=x=>{const g=x.brut.c?x.brut.c*Math.SQRT2:x.brut.d,b=(n,M)=>Math.max(S.m.vmin,Math.min(S.m.vmax,M,r50(n)));const L=x.brut.L>300?2000:2800;return[b(150000/g,L>2000?2000:1500),b(200000/x.dm,g>150?1650:L)]};
const tour=x=>{const[e,f]=vit(x),c=CRANS.find(c=>f<=c[2])||CRANS[2];return{c:c[0],a:c[1],z:c[2],s:Math.ceil(c[1]/50)*50,e:Math.min(f,Math.max(e,c[1])),f,p:Math.min(f,1000,Math.max(r50(f*.6),Math.ceil(c[1]/50)*50))}};
const reglTour=x=>{const r=tour(x);return`courroie au cran ${r.c}. Démarrer à ${r.s} tr/min, ébaucher vers ${r.e}, finir vers ${r.f}, poncer vers ${r.p}.`};
const entre=(p,v)=>{const t=etapes(p,v);return!t.some(e=>/mandrin/.test(e.t)||e.g==='percertour')};
const prise=(x,ep)=>{const b=x.brut;if(b.c&&ep&&(b.L>300||ep===2))return'entre pointes, avec la pointe à quatre dents côté moteur et la contre-pointe à l\'autre bout';if(b.d)return b.d<=250&&b.ep<=100?'vis à bois du mandrin, avant-trou Ø 8 (Ø 7 en bois tendre), profondeur 17 mm':'plateau vissé de 82 mm, avec quatre vis et un cercle de Ø 82 tracé pour le centrer';
  return b.c>51?'mors de 50 mm, tenon de Ø 43 à 45, long de 8 à 10 mm':b.c>=30?'mors de 50 mm, le carrelet se serre directement, sans tenon':b.c>=16?'mors de 35 mm, le carrelet se serre directement':'mors à broches ou entre pointes'};
const vf=d=>d>40?'à 250 tr/min au plus':`vers ${foret(d)} tr/min`;
const foret=d=>d<=10?800:d<=26?500:250;
const mors=(D,f)=>D>61?`Pied de Ø ${D} : trop large pour être serré par l'extérieur avec les mors de 50 mm, 61 mm maximum. Creuser dedans une prise de Ø 53 à 55, profonde de 4 mm${f-4<6?', et augmenter le fond pour garder au moins 6 mm de bois':` : il reste ${f-4} mm de fond`}.`:D>=42?`Pied de Ø ${D} : il se serre par l'extérieur dans les mors de 50 mm.`:`Pied de Ø ${D} : trop petit pour les mors de 50 mm, 42 mm minimum. Prendre les mors de 35 mm.`;
const DIV={horloge:[12,'Les douze heures'],gueridon:[3,'Les trois pieds, sur l\'embase de la colonne'],tabouret:[3,'Les trois pieds, sous l\'assise montée sur le tour'],echecs:[4,'Les quatre créneaux de la tour']};
const divi=n=>Array.from({length:n},(_,i)=>1+i*24/n).join(', ');
const ds=t=>/trous de 3 à 10/.test(t)?[3,10]:[...(t=t.replace(/tenon Ø \d+/g,'')).matchAll(/Ø (\d+(?:,\d+)?)/g),...t.matchAll(/trous? de (\d+)(?: mm)?/g)].map(m=>parseFloat(m[1].replace(',','.'))).filter(d=>d<=90);
const grp=(xs,f)=>{const o=new Map();for(const x of xs){const k=f(x);o.set(k,[...(o.get(k)||[]),x.brut.nb||x.n])}return[...o].map(([k,n])=>[n.length>4?n.length+' pièces':n.join(', '),k])};
const forages=(p,v)=>[...new Set(etapes(p,v).filter(e=>/^percer/.test(e.g)).flatMap(e=>ds(e.t)))].sort((a,b)=>a-b);
const aScier=xs=>xs.filter(x=>x.brut),aTourner=xs=>xs.filter(x=>x.brut&&!x.brut.pl);
const EP=(p,v)=>entre(p,v)?(/entre pointes/.test(etapes(p,v).map(e=>e.t).join())?2:1):0;
const enVrac=(p,v,xs)=>{const o=[];const D=DIV[p.id],P0={bol:1,plat:1}[p.id];for(const[n,k]of grp(aTourner(xs),x=>prise(x,EP(p,v))))o.push(['Prise',(xs.length>1?n+' : ':'')+k+'.']);if(P0)o.push(['Reprise',mors(v.dia('Pied'),v.b)]);
  const fo=forages(p,v);if(fo.length)o.push(['Perçage',fo.map(d=>`Ø ${String(d).replace('.',',')} ${vf(d)}`).join(', ')+'.']);if(D)o.push(['Division',`${D[1]} : crans ${divi(D[0])} du diviseur.`]);if(trop(xs))o.push(['À longueur',longues(xs)]);return o.map(([a,b])=>[a,b[0].toUpperCase()+b.slice(1)])};
// Rappel des réglages utiles à une étape du tuto
const rappel=(p,v,xs,e)=>{const t=e.t.toLowerCase(),rac=x=>(x.brut.nb||x.n).toLowerCase().split(/[ ,]/)[0].replace(/[sx]$/,''),seul={train:['roues','Roue'],camion:['vitre','Cabine'],service:['poignée','Petit côté à poignée']}[p.id],vise=a=>{if(p.id==='mortier'&&!t.includes('pilon'))return a.slice(0,1);if(seul&&t.includes(seul[0]))return a.filter(x=>x.n===seul[1]);const m=a.filter(x=>t.includes(rac(x)));if(m.length){if(e.g!=='ruban')return m;const i=Math.min(...m.map(x=>t.indexOf(rac(x))));return m.filter(x=>t.indexOf(rac(x))===i)}const g=a.filter(x=>!(x.brut.c<=30));return g.length?g:a},nom=(l,n)=>l.length>1||xs.length>1?n+' : ':'',o=[],T=aTourner(xs),M=s=>s[0].toUpperCase()+s.slice(1);
  if(/^(ruban|contour)$/.test(e.g)&&!/bambou|scie sauteuse|cale, puis|choisir|fendre la planche/.test(t)){const k=/ensemble|superpos/.test(t)?2:1,a=vise(aScier(xs).filter(x=>e.g==='ruban'||!x.brut.c)),g=grp(a,x=>lame(x,k));for(const[n,s]of g)o.push(M(nom(g,n)+s+'.'));if(k>1&&g.length)o.push('Hauteur comptée pour deux pièces superposées.')}
  if(e.g==='refendre')o.push('Lame de 16 mm à 4 dents par pouce pour trancher droit, guides hauts au ras du bloc.');
  if(T.length&&/^(rond|profil|gorges|creuser|poncer|troncon)$/.test(e.g)){const g=grp(vise(T),x=>{const r=tour(x),c=`courroie au cran ${r.c}`;return e.g==='rond'?`${c}, démarrer à ${r.s} tr/min, puis ébaucher vers ${r.e}`:e.g==='poncer'?`${c}, poncer vers ${r.p} tr/min`:e.g==='creuser'?`${c}, creuser vers ${r.e} tr/min`:e.g==='troncon'?`${c}, tronçonner vers ${r50(Math.max(r.a,r.e*.6))} tr/min`:`${c}, finir vers ${r.f} tr/min`});for(const[n,s]of g)o.push(M(nom(g,n)+s+'.'))}
  if(e.g==='mandrin'&&T.length){const g=grp(vise(T),x=>prise(x,EP(p,v)));for(const[n,s]of g)o.push(M(nom(g,n)+s+'.'));}
  if(/pied de ø/.test(t)&&(p.id==='bol'||p.id==='plat')){if(p.id==='plat')o.length=0;o.push(mors(v.dia('Pied'),v.b))}
  if(/^percer/.test(e.g)){const d=[...new Set(ds(e.t))];if(d.length)o.push(d.map(d=>`Ø ${String(d).replace('.',',')} ${vf(d)}`).join(', ')+(e.g==='percertour'?`, courroie au cran ${d.some(q=>foret(q)>750)?2:1}`:'')+'.')}
  const D=DIV[p.id];if(D&&/^(tracer|percer|contour)$/.test(e.g)&&/120°|douze|créneaux|triangle|trois points|trois pieds/.test(t))o.push(`Diviseur du tour : crans ${divi(D[0])}.`);return o};
