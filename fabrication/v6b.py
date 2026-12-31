# Moteur : cotes modifiables, chaînes, sauvegarde
import re
h=open('v6a.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
R("const val=p=>{const s=S.v[p.id]||{};return{H:s.H??p.H[0],D:s.D??p.D[0],E:p.E?s.E??p.E[0]:0}};",
"""// Une seule source : H, D, E, les cotes de détail (p.A) et les retouches de profil (cx). Tout le reste en découle.
let AJ=null;
const ajuste=(k,pts)=>{if(pts.fait||!AJ)return pts;const c=AJ[k];pts.fait=1;if(!c)return pts;const n=pts.length,H=pts[n-1][0],rep=pts.map((q,i)=>i).filter(i=>pts[i][3]),fr=i=>c[pts[i][3]]?.r??1;
  const an=[[0,0],...rep.filter(i=>c[pts[i][3]]?.z).map(i=>[pts[i][0],Math.min(H,pts[i][0]*c[pts[i][3]].z)]),[H,H]].sort((a,b)=>a[0]-b[0]);for(let i=1;i<an.length;i++)an[i][1]=Math.max(an[i][1],an[i-1][1]);
  const fz=z=>{for(let i=1;i<an.length;i++)if(z<=an[i][0]&&an[i][0]>an[i-1][0])return an[i-1][1]+(an[i][1]-an[i-1][1])*(z-an[i-1][0])/(an[i][0]-an[i-1][0]);return H};
  const fk=i=>{if(!rep.length)return 1;let a=rep.filter(j=>j<=i).pop(),b=rep.find(j=>j>=i);a??=b;b??=a;return a===b?fr(a):fr(a)+(fr(b)-fr(a))*(i-a)/(b-a)};
  const o=pts.map((q,i)=>[fz(q[0]),q[1]*fk(i),q[2],q[3]]);o.fait=1;return o};
const compl=(p,v)=>{const o={...v,prj:p,dia(n){return mm(2*trouve(this,n)[1])},haut(n){return mm(trouve(this,n)[0])}};o.cx??={};for(const k in p.A||{})o[k]??=p.A[k][0];p.lim?.(o);for(const k in p.A||{})o[k]=Math.max(k==='R'?1:Math.min(p.A[k][1],o[k]),o[k]);return o};
const trouve=(v,n)=>{const p=v.prj;for(const x of tous(p,v))for(const q of x.pts||[])if(q[3]===n)return q;return[0,0]};
const val=p=>{const s=S.v[p.id]||{},o={H:s.H??p.H[0],D:s.D??p.D[0],E:p.E?s.E??p.E[0]:0,cx:s.cx||{}};for(const k in p.A||{})o[k]=s[k]??p.A[k][0];return compl(p,o)};""")
R("const tous=(p,v)=>p.f(v.H,v.D,v.E).map(x=>Array.isArray(x.fil)?x:x.poly?{...x,H:x.H??1,dm:x.l||1,o:[[0,1],[x.H,1]]}:({...x,o:outer(x.pts),dm:2*Math.max(...x.pts.map(q=>q[1]))}));",
"const tous=(p,v0)=>{const v=compl(p,v0);AJ=v.cx;const l=p.f(v.H,v.D,v.E,v).map((x,i)=>{if(Array.isArray(x.fil))return x;if(x.poly)return{...x,H:x.H??1,dm:x.l||1,o:[[0,1],[x.H,1]]};const pts=x.deco?x.pts:ajuste(i,x.pts),dm=2*Math.max(...pts.map(q=>q[1])),b=x.brut;return{...x,pts,o:outer(pts),dm,brut:b&&b.c&&v.cx[i]&&dm+6>b.c?{...b,c:up5(dm+6)}:b&&b.d&&v.cx[i]&&dm+10>b.d?{...b,d:up5(dm+10)}:b}});AJ=null;return l};")
R("if(p.aussi)$('debit').insertAdjacentHTML('beforeend',`<p>${p.aussi}</p>`);","if(p.aussi)$('debit').insertAdjacentHTML('beforeend',`<p>${p.aussi(v)}</p>`);montreCotes(p,v,xs);")
R("${p.aussi?`<p class=\"as\">${p.aussi}</p>`:''}","${p.aussi?`<p class=\"as\">${p.aussi(v)}</p>`:''}")
R("txt(p.aussi,M,LP,10)","txt(p.aussi(v),M,LP,10)")
# tableau des cotes : cellules modifiables
R("x.cc.map(c=>`<tr><td></td><td>${c[0]}</td><td><strong>${c[1]}</strong></td></tr>`).join(''):cotes(x).map(c=>`<tr><td><b>${c.l}</b></td><td>${c.n}</td><td>${mm(c.z)}</td><td>${mm(c.r*2)}</td><td>${mm(c.r*2)+2}</td></tr>`).join('');",
  "x.cc.map((c,i)=>`<tr><td></td><td>${c[0]}</td><td>${celule(p,v,S.part,i,'c',c[0],c[1])}</td></tr>`).join(''):`<tr><td></td><td>Hauteur totale</td><td>${celule(p,v,S.part,-1,'h','Hauteur totale',x.H)}</td><td></td><td></td></tr>`+cotes(x).map((c,i)=>`<tr><td><b>${c.l}</b></td><td>${c.n}</td><td>${celule(p,v,S.part,i,'z',c.n+', hauteur',c.z)}</td><td>${celule(p,v,S.part,i,'r',c.n+', diamètre',c.r*2)}</td><td>${mm(c.r*2)+2}</td></tr>`).join('');")
R("'En millimètres. Le débit garde","'Les cases se modifient : toutes les autres cotes suivent. Le débit garde")
R("\"En millimètres. L'ébauche garde","\"Les cases se modifient : la forme, le débit, les étapes et le bois à acheter suivent. L'ébauche garde",1)
# réglages complémentaires
R("""max="${r[2]}" value="${v[k]}"></div></div>`).join('');""","""max="${r[2]}" value="${v[k]}"></div></div>`).join('')+(p.A?`<details id="plus"${plusOuvert?' open':''}><summary>Autres cotes réglables</summary><div class="gplus">${Object.entries(p.A).map(([k,r])=>`<label for="n${k}">${r[3]}<input class="num" type="number" inputmode="numeric" id="n${k}" data-k="${k}" min="${r[1]}" max="${r[2]}" value="${v[k]}"></label>`).join('')}</div></details>`:'');const pq=$('plus');if(pq)pq.ontoggle=()=>{plusOuvert=pq.open};""")
R("const p=cur(),r=p[k];let n=","const p=cur(),r=p[k]||p.A[k],avant=val(p);let n=")
R("S.v[p.id]={...S.v[p.id],[k]:n};$('r'+k).value=n;if(fin||e.target.id[0]==='r')$('n'+k).value=n;maj()};",
  """S.v[p.id]={...S.v[p.id],[k]:n};const w=val(p);if($('r'+k))$('r'+k).value=n;if(fin||e.target.id[0]==='r')$('n'+k).value=w[k];if(fin&&w[k]!==n){S.v[p.id][k]=w[k];annonce(`${nomK(p,k)} : ${w[k]} mm, la limite avec les autres cotes.`)}else if(fin)annonce(suivi(p,avant,w));maj();rafraichit(p)};""")
R("$('raz').onclick=()=>{delete S.v[S.p];ouvre()};","$('raz').onclick=()=>{delete S.v[S.p];ouvre();annonce('Cotes d\\'origine rétablies.')};")
R("// --- Bois à acheter","""// --- Modifier n'importe quelle cote : on cherche le réglage qui la commande, puis tout est recalculé
let plusOuvert=false;const annonce=t=>{$('suivi').textContent=t;$('info').textContent=t},reg=(p,k)=>p[k]&&Array.isArray(p[k])?p[k]:p.A?.[k];
const nomK=(p,k)=>k==='H'?p.nH||(p.lg||/rouleau|maillet/.test(p.id)?'Longueur':'Hauteur'):k==='D'?p.nD||(p.id==='tabouret'?'Ø de l\\'assise':'Diamètre'):reg(p,k)[3];
const lireC=(p,v,part,i,t)=>{const x=pieces(p,v)[part];if(!x)return NaN;if(t==='h')return x.H;if(t==='c')return x.cc[i]?.[1];const c=cotes(x)[i];return c?t==='z'?c.z:2*c.r:NaN};
const LIE=/^(Tenon|Embase|Épaulement|Joint|Axe|Portée|Collet|Essieu|Pointe, long|Barre$|Côté|Bande|Tranche|Cerclage|Poignée$|Rouleau$|Bas de galbe)/;
// réglage qui commande la cote, ou 'cx' pour une retouche libre du profil, ou rien si elle est fixée par un outil
const commande=(p,v,part,i,t)=>{const x0=lireC(p,v,part,i,t);if(typeof x0!=='number'||!isFinite(x0))return null;const x=pieces(p,v)[part];let nom='';if(t==='z'||t==='r'){const l=cotes(x),c=l[i];nom=c.n;
    if(!LIE.test(nom)&&!(t==='r'&&Math.abs(2*c.r-x.dm)<.01&&!v.cx[part]?.[nom]?.r)&&!(t==='z'&&(c.z<.5||c.z>x.H-.5))&&!(t==='z'&&l.filter(q=>q.n===nom).length>1))return'cx'}
  let best=null;for(const k of['H','D','E',...Object.keys(p.A||{})]){const r=reg(p,k);if(!r)continue;const g=Math.max(...[4,-4].filter(d=>v[k]+d>=r[1]&&v[k]+d<=r[2]||r[2]-r[1]<8).map(d=>Math.abs((lireC(p,{...v,[k]:v[k]+d},part,i,t)-x0)/d)));if(!(g>.03))continue;const n=(k.length===1&&'HDE'.includes(k)&&g>.45?10:0)+Math.min(1,g);if(!best||n>best[0])best=[n,k]}
  return best?best[1]:null};
const celule=(p,v,part,i,t,nom,y)=>typeof y==='number'&&commande(p,v,part,i,t)?`<input class="num cote" type="number" inputmode="numeric" data-i="${i}" data-t="${t}" value="${mm(y)}" aria-label="${nom.replace(/"/g,'')}, en mm">`:`<strong>${typeof y==='number'?mm(y):y}</strong>`;
const toutes=(p,v)=>pieces(p,v).flatMap(x=>[x.brut?brut(x.brut):'',...(x.poly?x.cc.map(c=>String(typeof c[1]==='number'?mm(c[1]):c[1])):[mm(x.H),...cotes(x).flatMap(c=>[mm(c.z),mm(2*c.r)])])]);
const suivi=(p,a,b)=>{const x=toutes(p,a),y=toutes(p,b),l=y.filter((c,i)=>c!==x[i]).length,q=['H','D','E',...Object.keys(p.A||{})].filter(k=>a[k]!==b[k]).map(k=>`${nomK(p,k)} : ${a[k]} devient ${b[k]}`);return(q.length?q.join('. ')+'. ':'')+(l?`${l} cote${l>1?'s ont suivi':' a suivi'} dans le plan et le débit.`:'Rien d\\'autre ne change.')};
const rafraichit=p=>{const v=val(p);document.querySelectorAll('#ctls [data-k]').forEach(e=>{if(e!==document.activeElement)e.value=v[e.dataset.k]})};
$('cotes').addEventListener('change',e=>{const{i,t}=e.target.dataset;if(!t)return;const p=cur(),v=val(p),part=S.part,k=commande(p,v,part,+i,t),y=+e.target.value,x0=lireC(p,v,part,+i,t);const fini=m=>{maj();rafraichit(p);annonce(m);$('cotes').querySelector(`[data-i="${i}"][data-t="${t}"]`)?.focus({preventScroll:true})};
  if(!k||e.target.value===''||!isFinite(y)||mm(x0)===mm(y)){fini('');return}
  if(k==='cx'){const x=pieces(p,v)[part],l=cotes(x),c=l[+i],cx=JSON.parse(JSON.stringify(v.cx)),o=(cx[part]??={})[c.n]??={},v0={...v,cx:{...v.cx,[part]:{...v.cx[part],[c.n]:undefined}}};let a,b;
    if(t==='r'){const inn=x.inn&&!/^(bol|plat|mortier)$/.test(p.id)?Math.max(0,...x.inn.filter(q=>Math.abs(q[0]-c.z)<4||x.inn.some((s,j)=>j&&Math.min(x.inn[j-1][0],s[0])<=c.z&&Math.max(x.inn[j-1][0],s[0])>=c.z&&(q===s||q===x.inn[j-1]))).map(q=>q[1])):0,g=c.r/(o.r||1)*2;a=Math.ceil(Math.max(g*.6,inn*2+6,3));b=Math.floor(Math.min(g*1.5,Math.max(v.D,c.r*2)));if(a>b)a=b;const n=Math.min(b,Math.max(a,y));o.r=n/g;S.v[p.id]={...S.v[p.id],cx};fini(n===y?`${c.n} : Ø ${n}. La courbe se raccorde aux repères voisins, qui gardent leur cote.`:`${c.n} : Ø ${n}, la limite ici. Possible de ${a} à ${b}.`);return}
    const z0=cotes(pieces(p,v0)[part]).find(q=>q.n===c.n).z,h=l.filter(q=>q.z>c.z+.01).pop()?.z??x.H,m=l.find(q=>q.z<c.z-.01)?.z??0;a=Math.ceil(m+2);b=Math.floor(h-2);const n=Math.min(b,Math.max(a,y));
    // les repères voisins sont tenus en place : la chaîne se referme toujours sur la hauteur totale
    for(const q of l)if(q.n!==c.n&&l.filter(s=>s.n===q.n).length===1){const f0=cotes(pieces(p,{...v,cx:{}})[part]).find(s=>s.n===q.n).z;if(f0>.5&&q.z<x.H-.5)(cx[part][q.n]??={}).z=q.z/f0}
    const zo=cotes(pieces(p,{...v,cx:{}})[part]).find(q=>q.n===c.n).z;o.z=n/zo;S.v[p.id]={...S.v[p.id],cx};fini(n===y?`${c.n} : à ${n} mm du bas. Les segments voisins compensent, la hauteur totale reste ${mm(x.H)}.`:`${c.n} : ${n} mm, la limite entre ses voisins. Possible de ${a} à ${b}.`);return}
  const r=reg(p,k);let m=null;for(let n=r[1];n<=r[2];n++){const w=compl(p,{...v,[k]:n});if(w[k]!==n)continue;const d=Math.abs(lireC(p,w,part,+i,t)-y);if(!m||d<m[0]-1e-9||Math.abs(d-m[0])<1e-9&&Math.abs(n-v[k])<Math.abs(m[1]-v[k]))m=[d,n]}
  if(!m){fini('');return}S.v[p.id]={...S.v[p.id],[k]:m[1]};const w=val(p),z=lireC(p,w,part,+i,t);fini((m[0]>.6?`Cote possible la plus proche : ${mm(z)}. `:'')+suivi(p,v,w))});
$('ctls').addEventListener('keydown',e=>{if(e.key==='Enter')e.target.blur()});$('cotes').addEventListener('keydown',e=>{if(e.key==='Enter')e.target.dispatchEvent(new Event('change',{bubbles:true}))});
// --- Chaînes de cotes : chaque ligne relit les pièces réelles et doit retomber sur le total
const CHA={
boite:(v,c)=>[['Hauteur fermée',v.H,['corps sans tenon',c('Corps','H')-v.t],['couvercle',c('Couvercle','H')]],['Feuillure du couvercle',v.t+1,['tenon',v.t],['jeu au fond',1]]],
tabouret:(v,c)=>[['Hauteur',v.H,['pieds, inclinés à 12°',mm((c('Pied','H')-v.l)*COS)],['assise',c('Assise','H')]],['Assise, sous le tenon',v.a,['perçage',v.l],['bois restant',v.a-v.l]]],
moulin:(v,c)=>[['Hauteur',v.H,['corps',c('Corps','H')],['tête sans tenon',c('Tête','H')-8]]],
pateres:(v,c)=>[['Longueur de la planche',170+3*v.n,['bord',85],['3 entraxes',3*v.n],['bord',85]],['Patère',v.H,['tenon',v.l],['partie visible',v.H-v.l]]],
bol:(v,c)=>[['Hauteur',v.H,['fond',v.b],['creux',v.H-v.b]]],plat:(v,c)=>[['Hauteur',v.H,['fond',v.b],['creux',v.H-v.b]]],mortier:(v,c)=>[['Hauteur',v.H,['fond',v.f],['creux',v.H-v.f]]],
horloge:(v,c)=>[['Épaisseur',c('Cadran','H'),['logement',v.H-v.m],['bois devant',v.m]]],
yoyo:(v,c)=>[['Longueur de l\\'axe',c('Axe','H'),['moitié',10],['écart',v.j],['moitié',10]],['Largeur totale',2*v.H+v.j,['moitié',c('Moitié','H')],['écart',v.j],['moitié',c('Moitié','H')]]],
nichoir:(v,c)=>[['Largeur de façade',c('Façade','Largeur'),['côté',c('Côté','Épaisseur')],['fond',c('Fond','Côté du carré')],['côté',c('Côté','Épaisseur')]],['Profondeur hors tout',v.D+2*v.e,['dos',c('Dos','Épaisseur')],['côté',c('Côté','Largeur')],['façade',c('Façade','Épaisseur')]]],
caisse:(v,c)=>[['Longueur',v.D,['joue',c('Joue','Épaisseur')],['côté',c('Côté','Longueur')],['joue',c('Joue','Épaisseur')]],['Largeur',c('Joue','Largeur en bas'),['côté',c('Côté','Épaisseur')],['fond',c('Fond','Largeur')],['côté',c('Côté','Épaisseur')]],['Poignée',c('Poignée','H'),['dépasse',6],['longueur de caisse',v.D],['dépasse',6]]],
camion:(v,c)=>[['Longueur du châssis',c('Châssis','Longueur'),['bord',5],['benne',c('Côté de benne','Longueur')],['écart',11],['cabine',c('Cabine','Longueur')],['bord',5]],['Essieu',c('Essieu','H'),['dépasse',3],['roue',c('Roue','H')],['jeu',2],['châssis',c('Châssis','Largeur')],['jeu',2],['roue',c('Roue','H')],['dépasse',3]],['Largeur de benne',v.l,['côté',12],['bout',c('Bout de benne','Longueur')],['côté',12]]],
decouper:(v,c)=>[['Largeur',v.H,['5 lamelles de '+String(v.H/5).replace('.',','),v.H]]],
banc:(v,c)=>[['Hauteur',v.H,['pied',c('Pied','Hauteur')],['assise',c('Assise','Épaisseur')]],['Traverse',c('Traverse','Longueur totale'),['tenon',c('Pied','Épaisseur')],['entre épaulements',c('Traverse','Longueur entre épaulements')],['tenon',c('Pied','Épaisseur')]],['Longueur d\\'assise',c('Assise','Longueur'),['débord',(v.D-c('Traverse','Longueur totale'))/2],['traverse avec tenons',c('Traverse','Longueur totale')],['débord',(v.D-c('Traverse','Longueur totale'))/2]]],
chantournee:(v,c)=>[['Profondeur',v.E,['dos',c('Dos','Tranche du bloc, épaisseur')],['corps',c('Corps','Profondeur sans le dos')]],['Tiroir',c('Corps','Profondeur sans le dos'),['façade',12],['cœur',c('Cœur du tiroir','Profondeur')],['arrière',12],['2 traits de scie',2]],['Hauteur',v.H,['paroi',v.p],['ouverture',v.H-2*v.p],['paroi',v.p]]],
bouteilles:(v,c)=>[['Longueur',v.D,['montant',c('Montant','Épaisseur')],['berceau',c('Berceau avant','Longueur')],['montant',c('Montant','Épaisseur')]]],
cadre:(v,c)=>[['Largeur hors tout',c('Traverse','Longueur'),['baguette',v.E],['ouverture',v.D+6-2*v.f],['baguette',v.E]],['Hauteur hors tout',c('Montant','Longueur'),['baguette',v.E],['ouverture',v.H+6-2*v.f],['baguette',v.E]],['Fond de feuillure',v.D+6,['feuillure',v.f],['ouverture',v.D+6-2*v.f],['feuillure',v.f]],['Place de la photo',v.D+6,['jeu',3],['photo',v.D],['jeu',3]]],
puissance:(v,c)=>[['Largeur hors tout',7*(v.D+15)+12+2*v.e,['pied',c('Pied','Épaisseur')],['grille',c('Grille','Longueur')],['pied',c('Pied','Épaisseur')]],['Grille',c('Grille','Longueur'),['8 séparateurs de 12',96],['7 passages de '+(v.D+3),7*(v.D+3)]],['Passage d\\'un pion',v.D+3,['pion',2*mm(v.D/2-1)===v.D-2?v.D-2:v.D-2],['jeu',5]],['Épaisseur entre les grilles',c('Séparateur','Épaisseur'),['pion',c('Pion','H')],['jeu',2]]],
train:(v,c)=>[['Longueur du train',3*v.D+44,['châssis',c('Châssis','Longueur')],['écart',22],['châssis',c('Châssis','Longueur')],['écart',22],['châssis',c('Châssis','Longueur')]],['Essieu',c('Essieu','H'),['dépasse',1],['roue',c('Roue','H')],['jeu',1],['châssis',c('Châssis','Largeur')],['jeu',1],['roue',c('Roue','H')],['dépasse',1]]],
jardiniere:(v,c)=>[['Largeur',v.E,['lame longue',c('Lame longue','Épaisseur')],['lame courte',c('Lame courte','Longueur')],['lame longue',c('Lame longue','Épaisseur')]],['Hauteur',v.H,['vide dessous',v.H-3*v.b-10],['3 lames',3*c('Lame longue','Largeur')],['2 jours de 5',10]],['Latte de fond',v.E-2*v.e,['jeu',1],['latte',c('Latte de fond','Longueur')],['jeu',1]],['Tasseau',v.D-2*v.e,['montant',v.m],['jeu',2],['tasseau',c('Tasseau','Longueur')],['jeu',2],['montant',v.m]]],
mangeoire:(v,c)=>[['Rebord long',c('Rebord long','Longueur'),['rebord court',12],['plateau',v.D],['rebord court',12]],['Hauteur sous les pignons',v.H+v.e,['plateau',v.e],['poteau',c('Poteau','Longueur')]]],
serrejoint:(v,c)=>[['Épaisseur de mâchoire',c('Mâchoire fixe','Épaisseur'),['joue',(v.E-v.t)/2],['barre',c('Barre','Épaisseur')],['joue',(v.E-v.t)/2]]],
ratelier:(v,c)=>[['Longueur',c('Fond','Longueur'),['joue',c('Joue','Épaisseur')],['tablette',c('Tablette haute','Longueur')],['joue',c('Joue','Épaisseur')]],['Profondeur hors tout',v.E+v.e,['fond',c('Fond','Épaisseur')],['tablette',v.E]]],
livres:(v,c)=>[['Hauteur',v.H,['base',c('Base','Épaisseur')],['montant',v.H-c('Base','Épaisseur')]]],
insectes:(v,c)=>[['Largeur',v.D,['côté',c('Côté','Épaisseur')],['étage',c('Étage','Longueur')],['côté',c('Côté','Épaisseur')]],['Hauteur des côtés',v.H,['3 étages',3*v.e],['plafond',v.e],['vides',v.H-4*v.e]]],
etagere:(v,c)=>[['Hauteur hors tout',v.H+v.t,['console',c('Console','H')],['tablette',c('Tablette','Épaisseur')]]],
marchepied:(v,c)=>[['Hauteur',v.H,['flanc',c('Flanc','H')],['marche',c('Marche','Épaisseur')]],['Première marche',mm(v.H/2-v.e)+v.e,['flanc',c('Flanc','Hauteur de la première marche')],['marche',c('Marche','Épaisseur')]],['Largeur',v.D,['débord',21],['flanc',c('Flanc','Épaisseur')],['traverse',c('Traverse arrière','Longueur')],['flanc',c('Flanc','Épaisseur')],['débord',21]]],
service:(v,c)=>[['Largeur',v.E,['bord',c('Grand côté','Épaisseur')],['petit côté',c('Petit côté à poignée','Longueur')],['bord',c('Grand côté','Épaisseur')]],['Fond dans sa rainure',v.E-2*v.e+2*v.r,['jeu',2],['fond',c('Fond','Largeur')],['jeu',2]]],
telephone:(v,c)=>[['Épaisseur de base',c('Base','Épaisseur'),['sous la rainure',v.b-v.j],['rainure',c('Base','Profondeur de rainure')]]],
gueridon:(v,c)=>[['Hauteur',v.H,['bas de colonne',70],['colonne sans tenon',c('Colonne','H')-18],['platine',c('Platine','H')],['plateau',c('Plateau','H')]],['Platine',c('Platine','H'),['tenon',18],['jeu',2]]],
echecs:(v,c)=>[['Plateau',c('Plateau','Longueur'),['bordure',c('Plateau','Bordure')],['8 cases',8*c('Plateau','Côté d\\'une case')],['bordure',c('Plateau','Bordure')]]],
cheval:(v,c)=>[['Hauteur d\\'assise',v.H,['bas du flanc',35],['flanc',c('Flanc','H')],['assise',c('Assise','Épaisseur')]],['Largeur aux patins',v.E+v.p,['patin',c('Patin','Épaisseur')],['flanc',c('Flanc','Épaisseur')],['vide',v.E-v.p-2*v.e],['flanc',c('Flanc','Épaisseur')],['patin',c('Patin','Épaisseur')]]],
fauteuil:(v,c)=>{const w=c('Latte de dossier centrale','Largeur');return[['Largeur d\\'assise',c('Latte d\\'assise','Longueur'),['longeron',c('Longeron','Épaisseur')],['traverse basse',c('Traverse basse','Longueur')],['longeron',c('Longeron','Épaisseur')]],['Dossier',5*w+32,['5 lattes de '+w,5*w],['4 jours de 8',32]],['Largeur hors tout',v.D+2*v.g+132-1*0,['accoudoir',c('Accoudoir','Largeur')],['entre accoudoirs',v.D+v.g+7-150+(v.g-0)-(2*v.g-0)+v.g+125-0],['accoudoir',c('Accoudoir','Largeur')]]]},
etabli:(v,c)=>[['Hauteur',v.H,['pied',c('Pied','Longueur')],['plateau',c('Plateau','Épaisseur')]],['Traverse longue',c('Traverse longue','Longueur'),['tenon',v.m],['entre épaulements',c('Traverse longue','Longueur entre épaulements')],['tenon',v.m]],['Longueur du plateau',v.D,['débord',150-v.p/2],['pied',v.p],['entre épaulements',c('Traverse longue','Longueur entre épaulements')],['pied',v.p],['débord',150-v.p/2]],['Profondeur du plateau',v.E,['débord',30],['pied',v.p],['entre épaulements',c('Traverse courte','Longueur entre épaulements')],['pied',v.p],['débord',30]]]};
const chaines=(p,v)=>{const xs=pieces(p,v),c=(n,k)=>{const x=xs.find(x=>x.n===n);return k==='H'?x.H:x.cc.find(q=>q[0]===k)[1]};return CHA[p.id]?CHA[p.id](v,c):[]};
const nf=x=>String(Math.round(x*10)/10).replace('.',',');
const montreCotes=(p,v,xs)=>{const l=chaines(p,v);$('chaines').hidden=!l.length;$('lch').innerHTML=l.map(([n,t,...s])=>`<li><h3>${n}</h3><div class="cch">${s.map(([m,y])=>`<span style="flex-grow:${Math.max(.01,y)}"><b>${nf(y)}</b>${m}</span>`).join('')}</div><p><b>${nf(t)}</b> au total</p></li>`).join('')};

// --- Bois à acheter""")
# fauteuil : largeur hors tout écrite simplement
R("['Largeur hors tout',v.D+2*v.g+132-1*0,['accoudoir',c('Accoudoir','Largeur')],['entre accoudoirs',v.D+v.g+7-150+(v.g-0)-(2*v.g-0)+v.g+125-0],['accoudoir',c('Accoudoir','Largeur')]]","['Largeur hors tout',v.D+v.g+157,['accoudoir',c('Accoudoir','Largeur')],['entre accoudoirs',v.D+v.g-143],['accoudoir',c('Accoudoir','Largeur')]]")
R("${v.D+2*v.g+132}","${v.D+v.g+157}")
R("['pion',2*mm(v.D/2-1)===v.D-2?v.D-2:v.D-2]","['pion',v.D-2]")
# sauvegarde
R("if(n!==undefined)s[k]=n}return s});","if(n!==undefined)s[k]=n}for(const k in p.A||{}){const n=nb(q?.[k],p.A[k][1],p.A[k][2]);if(n!==undefined)s[k]=n}const cx={};if(q?.cx&&typeof q.cx==='object')pieces(p,compl(p,{H:p.H[0],D:p.D[0],E:p.E?p.E[0]:0})).forEach((x,i)=>{for(const m of x.pts||[])if(m[3]&&q.cx[i]&&Object.hasOwn(q.cx[i],m[3])){const c=q.cx[i][m[3]],r=nb(c?.r,.3,3),z=nb(c?.z,.05,20);if(r||z)(cx[i]??={})[m[3]]={...(r?{r}:{}),...(z?{z}:{})}}});if(Object.keys(cx).length)s.cx=cx;return s});")
# pages : section des chaînes et message de suivi
R('</table><p class="note" id="nt">','</table><p id="suivi" role="status"></p><p class="note" id="nt">')
R('<section class="band wood">','<section class="band" id="chaines"><h2>Chaînes de cotes</h2><p class="note">Chaque ligne additionne les pièces telles qu\'elles sont cotées. Le total doit retomber sur la cote du projet.</p><ul id="lch"></ul></section>\n<section class="band wood">')
R("</style>",""".cote{width:86px;height:40px;text-align:right;background:var(--bg);color:var(--ink);border:1px solid var(--line);font-weight:700;font-variant-numeric:tabular-nums}.cote:hover{border-color:var(--link)}#cotes td{padding-top:6px;padding-bottom:6px}#suivi{margin-top:14px;font-weight:500;color:var(--link);min-height:1.5em}
#plus{margin-top:14px}#plus summary{cursor:pointer;font-weight:500;min-height:44px;padding-top:9px}.gplus{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px 26px}.gplus label{display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:15px}
#lch{list-style:none;margin:20px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:26px clamp(32px,5vw,72px)}#lch p{color:var(--soft);border-top:2px solid var(--link);padding-top:6px;margin-top:8px;text-align:center}#lch p b{color:var(--ink);font-size:19px}#lch h3{margin-bottom:8px}
.cch{display:flex;gap:3px}.cch span{flex-basis:0;min-width:min-content;background:var(--tint);padding:8px 7px;font-size:13px;line-height:1.25;text-align:center;border-radius:6px;overflow-wrap:break-word}.cch b{display:block;font-size:17px}
@media(max-width:860px){#cotes .cote{width:72px;padding:0 6px}}
</style>""")
# plan : chaîne de cotes à gauche et en bas, contours cachés
R("const dessin=(x,W,Hh)=>{const ml=58,mr=126,mt=16,mb=48,","""// niveaux d'une chaîne : repères du tournage, ou arêtes et axes de perçage d'une pièce plate
const unis=a=>[...new Set(a.map(z=>Math.round(z*10)/10))].sort((x,y)=>x-y).filter((z,i,l)=>!i||z-l[i-1]>.6);
const niveaux=x=>{if(!x.poly)return[unis([0,x.H,...cotes(x).map(c=>c.z)]),[]];const a=x.cx-x.l/2,ax=[0,x.l],ay=[0,x.H];if(x.poly.length<=12)for(const q of x.poly){ax.push(q[0]-a);ay.push(q[1])}
  for(const t of[...(x.trous||[]),...(x.cache||[])]){const u=t.map(q=>q[0]-a),w=t.map(q=>q[1]);if(t.length===40){ax.push((Math.min(...u)+Math.max(...u))/2);ay.push((Math.min(...w)+Math.max(...w))/2)}else{ax.push(Math.min(...u),Math.max(...u));ay.push(Math.min(...w),Math.max(...w))}}
  return[unis(ay),unis(ax)].map(l=>l.length>2&&l.length<=12?l:[])};
const segs=l=>l.slice(1).map((z,i)=>({a:l[i],b:z,t:mm(z)-mm(l[i])}));
const etale=(l,pas,a,b)=>{l.forEach((s,i)=>s.p=Math.max(s.m,i?l[i-1].p+pas(s,l[i-1]):a));for(let i=l.length-1,m=b;i>=0;i--){l[i].p=Math.min(l[i].p,m);m=l[i].p-(i?pas(l[i],l[i-1]):0)}return l};
const dessin=(x,W,Hh)=>{const[ny,nx]=niveaux(x),ml=ny.length>2?104:58,mr=126,mt=16,mb=nx.length>2?78:48,""")
R("xl=cx-w/2-18,xr=","xl=cx-w/2-(ny.length>2?62:18),xc=cx-w/2-16,yb=y0+(nx.length>2?52:22),xr=")
R("M${cx-w/2} ${+Y(0)+22}H${cx+w/2}M${cx-w/2} ${+Y(0)+16}v12M${cx+w/2} ${+Y(0)+16}v12\"","M${cx-w/2} ${yb}H${cx+w/2}M${cx-w/2} ${yb-6}v12M${cx+w/2} ${yb-6}v12\"")
R("<text x=\"${cx}\" y=\"${+Y(0)+41}\"","<text x=\"${cx}\" y=\"${yb+19}\"")
R("""carreaux de "+pasQ(x):""}</text>`+""","""carreaux de "+pasQ(x):""}</text>`+
  (ny.length>2?`<path d="M${xc} ${Y(0)}V${Y(x.H)}${ny.map(z=>`M${xc-4} ${Y(z)}h8`).join('')}" stroke="var(--link)" stroke-width="1.2" fill="none"/>`+etale(segs(ny).map(s=>({...s,m:-(+Y(s.a)+ +Y(s.b))/2})),()=>13.5,-1e4,-mt).map(s=>(Math.abs(s.p-s.m)>3?`<path d="M${xc-1} ${-s.m}L${xc-6} ${-s.p}" stroke="var(--soft)" stroke-width=".8"/>`:'')+`<text x="${xc-8}" y="${(4.5-s.p).toFixed(1)}" text-anchor="end" style="font-size:13px" font-size="13">${s.t}</text>`).join(''):'')+
  (nx.length>2?`<path d="M${cx-w/2} ${y0+16}H${cx+w/2}${nx.map(z=>`M${X(z-x.dm/2)} ${y0+12}v8`).join('')}" stroke="var(--link)" stroke-width="1.2" fill="none"/>`+etale(segs(nx).map(s=>({...s,m:(+X(s.a-x.dm/2)+ +X(s.b-x.dm/2))/2})),(a,b)=>4+3.6*(String(a.t).length+String(b.t).length),0,W).map(s=>`<text x="${s.p.toFixed(1)}" y="${y0+33}" text-anchor="middle" style="font-size:13px" font-size="13">${s.t}</text>`).join(''):'')+
  (x.cache||[]).map(t=>`<path d="M${t.map(q=>X(q[0]-x.cx)+' '+Y(q[1])).join('L')}Z" fill="none" stroke="#2a1404" stroke-width="1.4" stroke-dasharray="6 4"/>`).join('')+""")
open('../index.html','w',encoding='utf8').write(h);print('index',len(h))
