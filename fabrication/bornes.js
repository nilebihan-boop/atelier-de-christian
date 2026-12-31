// Mini et maxi de chaque cote, d'après les machines de l'atelier et les autres cotes du projet
const CLES=p=>['H','D',...(p.E?['E']:[]),...Object.keys(p.A||{})];
// contraintes contournables : [clé, ce qu'il faut faire au-delà]
const DETOUR={rl:'à raboter par lames, avant collage',rh:'trop épais pour la raboteuse',tab:'à couper à la scie à ruban, pas sur table',ol:'à couper à longueur à la scie circulaire',oh:'à couper à longueur en deux fois',per:'grand trou à la défonceuse'};
const detours=(p,v,xs)=>{const o=new Set();for(const x of xs){const b=x.brut;if(!b)continue;if(b.pl&&!b.s){if(b.l>S.m.rl)o.add('rl');if(b.e>S.m.rh)o.add('rh');if((x.ep||b.e)+5>S.m.tab)o.add('tab')}if(b.c||b.pl&&!b.s){if((b.c||b.l)>S.m.ol)o.add('ol');else if((b.c||b.e)>S.m.oh)o.add('oh')}}if(colonne(p,v).length)o.add('per');return o};
let bcle='',bval=null;
const bornes=(p,v)=>{const cle=JSON.stringify([p.id,S.v[p.id],S.m,S.hu,S.bois]);if(cle===bcle)return bval;const r=CLES(p).map(k=>{const[,a,z]=reg(p,k),t={},
  essai=n=>t[n]??=(()=>{const w=compl(p,{...v,[k]:n});if(w[k]!==n)return{non:'les autres cotes l\'empêchent',de:new Set()};const xs=pieces(p,w),q=bloque(p,xs);return{non:q[0]||'',de:detours(p,w,xs)}})(),
  pas=Math.max(1,Math.ceil((z-a)/20)),N=[];for(let n=a;n<z;n+=pas)N.push(n);N.push(z);
  const bon=N.filter(n=>!essai(n).non);if(!bon.length)return{k,a,z,vide:essai(v[k]).non||essai(a).non};
  // cherche au mm près la frontière entre une valeur bonne et une valeur mauvaise
  const front=(x,y,f)=>{while(Math.abs(x-y)>1){const m=Math.round((x+y)/2);f(m)?x=m:y=m}return[x,y]};
  let lo=bon[0],hi=bon[bon.length-1],cl='',ch='';const i=N.indexOf(lo),j=N.indexOf(hi);
  if(i>0){const[x,y]=front(lo,N[i-1],n=>!essai(n).non);lo=x;cl=essai(y).non}
  if(j<N.length-1){const[x,y]=front(hi,N[j+1],n=>!essai(n).non);hi=x;ch=essai(y).non}
  const d0=essai(lo).de,det=[...essai(hi).de].filter(c=>!d0.has(c)).map(c=>{let x=lo,y=hi;for(const n of N)if(n>lo&&n<hi){if(!essai(n).de.has(c))x=n;else{y=n;break}}[x,y]=front(x,y,n=>!essai(n).de.has(c));return[y,DETOUR[c]]}).sort((x,y)=>x[0]-y[0]);
  return{k,a,z,lo,hi,cl,ch,det}});bcle=cle;bval=r;return r};
const ditLim=b=>b.vide?`Aucune valeur ne passe : ${b.vide}.`:[b.cl&&`En dessous de ${b.lo} : ${b.cl}.`,b.ch&&`Au-dessus de ${b.hi} : ${b.ch}.`,...b.det.map(([n,t])=>`Dès ${n} : ${t}.`)].filter(Boolean).join(' ')||'Toute la plage du projet passe sur ses machines.';
let bt=0;
const montreBornes=()=>{clearTimeout(bt);bt=setTimeout(()=>{const p=cur(),v=val(p),l=bornes(p,v);
  for(const b of l){const e=$('bo'+b.k);if(e){e.textContent=b.vide?'Ne passe pas sur les machines':`Possible sur les machines : ${b.lo} à ${b.hi} mm`;e.classList.toggle('hors',!!b.vide||v[b.k]<b.lo||v[b.k]>b.hi)}}
  $('tbo').innerHTML='<thead><tr><th>Cote</th><th>Mini</th><th>Choisie</th><th>Maxi</th></tr></thead><tbody>'+l.map(b=>{const n=nomK(p,b.k),c=(x,m)=>b.vide?'–':`<button class="b" data-k="${b.k}" data-n="${x}" aria-label="${n} : prendre le ${m}, ${x} mm">${x}</button>`;return`<tr><th scope="row">${n}<small>${nbs(ditLim(b))}</small></th><td>${c(b.lo,'mini')}</td><td>${v[b.k]}</td><td>${c(b.hi,'maxi')}</td></tr>`}).join('')+'</tbody>'},120)};
const montreMach=()=>{const m=S.m,r=Math.min(...S.lm.map(l=>({6:27,10:64,13:82}[l]||150))),L=[
  ['Tour','Diamètre du bloc','16, dans les mors de 35',m.swing],['','Longueur entre pointes','–',m.len],['','Vitesse (tr/min)',m.vmin,m.vmax],
  ['Scie à ruban','Hauteur de coupe','–',m.saw],['','Largeur entre lame et bâti','–',m.gor],['','Rayon d\'une courbe',Math.min(...S.lm)<16?r:'droit seulement','–'],
  ['Raboteuse','Largeur','–',m.rl],['','Épaisseur','voir la notice',m.rh],['','Bois enlevé par passe','–',3],
  ['Scie sur table','Hauteur, lame droite','–',m.tab],['','Hauteur, lame à 45°','–',58],['','Largeur à droite de la lame','–',650],
  ['Scie à onglet','Largeur × hauteur, coupe droite','–',`${m.ol} × ${m.oh}`],['','Onglet à 45°','–','210 × 80'],['','Lame penchée à 45°','–','300 × 45'],
  ['Perceuse Bosch','Queue de mèche dans le mandrin','1,5','13'],['','Diamètre du trou dans le bois','–',m.per],['','Profondeur en une fois','–',90],
  ['Combiné Peugeot','Largeur de la bande','–',100],['','Diamètre du disque','–',200]];
  $('tma').innerHTML='<thead><tr><th>Machine</th><th>Mini</th><th>Maxi</th></tr></thead><tbody>'+L.map(([a,b,c,d])=>`<tr${a?' class="deb"':''}><th scope="row">${a?`<b>${a}</b>`:''}${b}</th><td>${c}</td><td>${d}</td></tr>`).join('')+'</tbody>'};
