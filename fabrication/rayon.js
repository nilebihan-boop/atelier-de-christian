// Plus petit rayon creux (c) et bombé (b) d'un contour, en mm ; les angles vifs ne comptent pas
const rayon=x=>{const o={c:1e9,b:1e9},lit=(a,creux)=>{const n=a.length;let A=0;for(let i=0;i<n;i++){const p=a[i],q=a[(i+1)%n];A+=p[0]*q[1]-q[0]*p[1]}const s=A>0?1:-1,V=[];
  for(let i=0;i<n;i++){const p=a[(i+n-1)%n],q=a[i],r=a[(i+1)%n],u=[q[0]-p[0],q[1]-p[1]],w=[r[0]-q[0],r[1]-q[1]],l=Math.hypot(...u),m=Math.hypot(...w);V.push(l<.01||m<.01?null:{t:s*Math.atan2(u[0]*w[1]-u[1]*w[0],u[0]*w[0]+u[1]*w[1]),l,m})}
  const ok=z=>z&&Math.abs(z.t)>.03&&Math.abs(z.t)<.6;for(let i=0;i<n;i++){const z=V[i],y=V[(i+n-1)%n],w=V[(i+1)%n];if(!ok(z)||!(ok(y)&&y.t*z.t>0||ok(w)&&w.t*z.t>0))continue;const k=creux||z.t<0?'c':'b';o[k]=Math.min(o[k],Math.min(z.l,z.m)/Math.abs(z.t))}};
  lit(x.poly);for(const t of x.trous||[])if(t.length===120)lit(t,1);return{c:o.c<1e8?Math.round(o.c):0,b:o.b<1e8?Math.round(o.b):0}};
const LAMES=[[19,140],[16,100],[13,65],[10,40],[6,20]],large=r=>(LAMES.find(l=>r>=l[1])||LAMES[4])[0];
const lame=x=>{if(x.brut.d)return`lame de ${large(x.brut.d/2)} mm${x.brut.d<40?', avec des entailles de dégagement':''}`;const{c,b}=rayon(x),R=[c,b>=20?b:0].filter(Boolean),fin=b>=4&&b<20?`, arrondis de rayon ${b} à finir à la ponceuse`:'';
  return(R.length?`lame de ${large(Math.min(...R))} mm`:'lame de 13 à 19 mm')+(c&&c<5?', détails fins à reprendre à la râpe et à la lime':c&&c<20?`, creux de rayon ${c} à percer ou à entailler avant de scier`:'')+fin};
const longues=xs=>xs.some(q=>q.brut&&q.brut.L>S.m.gor)?` Pièces de plus de ${S.m.gor} mm : les couper à longueur à la scie à onglet, circulaire ou à main. Le bâti de la scie à ruban arrête la planche.`:'';
