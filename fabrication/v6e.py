# Réglages détaillés des machines : carnet, calculettes, rappels dans les étapes, le tuto et la fiche PDF
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
# --- cartes du débit
R("let S={p:'bol'","const maj_=s=>s[0].toUpperCase()+s.slice(1);\nlet S={p:'bol'")
for k in ("puis un pied de Ø ${v.dia('Pied')} adapté aux mors du mandrin.",): R(k,"puis un pied de Ø ${v.dia('Pied')}, avec la prise pour le mandrin indiquée dans les réglages.")
R("<p>Scie à ruban : ${lame(q)}.</p></div></div>`;const t=vit(q);","<p class=\"rg\"><b>Scie à ruban</b> ${maj_(lame(q))}.</p></div></div>`;")
R("${q.brut.c?'':`<p>Scie à ruban : ${lame(q)}.</p>`}<p>Tour : ébauche vers ${t[0]} tr/min, finition vers ${t[1]} tr/min.</p>","<p class=\"rg\"><b>Scie à ruban</b> ${maj_(lame(q))}.</p><p class=\"rg\"><b>Tour</b> ${maj_(reglTour(q))}</p>")
R("montreCotes(p,v,xs);$('varie')","$('regl').innerHTML=enVrac(p,v,xs).filter(q=>q[0]!=='À longueur').map(([a,b])=>`<div><dt>${a}</dt><dd>${nbs(b)}</dd></div>`).join('');$('regl').hidden=!$('regl').innerHTML;montreCotes(p,v,xs);$('varie')")
R('<div id="debit"></div></section>','<div id="debit"></div><dl id="regl"></dl></section>')
R("<h2>Débit à la scie à ruban</h2>","<h2>Débit et réglages</h2>")
# --- rappels dans le tuto
R("<p class=\"gros\">${e.t}</p>${e.d?","<p class=\"gros\">${e.t}</p>${(r=>r.length?`<div class=\"rap\"><h3>Réglages</h3><ul>${r.map(l=>`<li>${nbs(l)}</li>`).join('')}</ul></div>`:'')(rappel(p,v,xs,e))}${e.d?")
# --- rappels dans la fiche PDF
R("const tot=8+mes(e.t,LX-10,10.5)+hs","const ra=rappel(p,v,xs,e),hr=ra.length?ra.reduce((q,l)=>q+mes(l,LX-32,9),0)+5:0;const tot=8+mes(e.t,LX-10,10.5)+hs+hr")
R("txt(e.t,X0,LX-10,10.5);y+=1;","txt(e.t,X0,LX-10,10.5);y+=1;\n    if(hr){place(hr+2);boite(X0,y,LX,hr,C.teinte,2);pol(9,1,C.vert);d.text('Réglages',X0+4,y+5.3);let Y=y+5.3;for(const l of ra)for(const s of lig(l,LX-32,9)){pol(9);d.text(s,X0+24,Y);Y+=ht(9)}y+=hr+2}")
# --- carnet de réglage
R('<footer class="band foot">','''<section class="band" id="machines"><div class="tete"><h2>Régler les machines</h2><button class="b k" id="pdfm">Carnet de réglage PDF A4</button></div><p id="infom" role="status"></p>
<div class="two calc"><div><h3>Vitesse du tour</h3><label for="k-d">Diamètre de la pièce (mm)<input class="num" id="k-d" type="number" inputmode="numeric" min="5" max="1000" value="100"></label><p class="gros2" id="k-t" role="status"></p></div>
<div><h3>Lame de scie à ruban</h3><label for="k-e">Épaisseur du bois (mm)<input class="num" id="k-e" type="number" inputmode="numeric" min="3" max="254" value="40"></label><label for="k-r">Rayon le plus serré (mm)<input class="num" id="k-r" type="number" inputmode="numeric" min="0" max="2000" placeholder="droit"></label><p class="gros2" id="k-s" role="status"></p></div></div>
<div class="two" id="gm"></div><p class="note">Réglages de la scie et du tour : d'après les notices Record Power. Les vitesses conseillées par pièce sont des repères d'atelier : toujours commencer bas, et ralentir si la pièce vibre.</p></section>
<footer class="band foot">''')
R("</style></head>",""".rg b{display:block}#debit .rg{margin-top:10px}#regl{margin:30px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:18px 40px}#regl[hidden]{display:none}#regl dt{font-weight:700}#regl dd{margin:0}
.rap{background:var(--tint);border-radius:16px;padding:14px 18px;margin:18px 0}#tc .rap h3,.rap h3{margin:0 0 4px}#tc .rap li:last-child{border:0}.rap ul{margin:0;padding:0;list-style:none}
.calc{margin:26px 0 34px}.calc label{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-top:12px}.calc .gros2{margin:16px 0 0}
#gm h3{margin:0 0 10px;font-size:22px}#gm details{border-top:1px solid var(--line)}#gm summary{cursor:pointer;font-weight:700;min-height:48px;padding:12px 0}#gm ol{columns:1;list-style:decimal;padding-left:24px}#gm li{padding:4px 0}#gm details>div{padding-bottom:22px}#gm .lames{margin:0 0 14px}#gm .lames th,#gm .lames td{padding-right:14px;font-size:16px;font-weight:400}#gm .lames th{color:var(--soft)}#gm ol+p{margin-top:10px}.calc .num{background:var(--tint);color:var(--ink);border:1px solid var(--soft)}.calc .num::placeholder{color:var(--soft)}#gm .sch{margin:0 0 14px}
</style></head>""")
R("// --- Tuto pas à pas\n","const nbs=t=>t.replace(/Ø /g,'Ø\\u00a0').replace(/ (mm|tr\\/min|:)/g,'\\u00a0$1');\n"+open('guide.js',encoding='utf8').read()+r"""$('gm').innerHTML=GM.map(([t,f])=>`<div><h3>${t}</h3>${f.map(([n,s,g,l,a])=>`<details><summary>${n}</summary><div>${g}<ol>${l.map(x=>`<li>${nbs(x)}</li>`).join('')}</ol>${a?`<p>${nbs(a)}</p>`:''}<p class="note">Source : ${s}.</p></div></details>`).join('')}</div>`).join('');
const calcT=()=>{const D=+$('k-d').value;if(!(D>=5&&D<=1000)){$('k-t').textContent='Indiquer un diamètre entre 5 et 1000 mm.';return}const r=tour({brut:{d:D},dm:D});$('k-t').textContent=`Cran ${r.c} (${r.a} à ${r.z} tr/min). Démarrer à ${r.s}, ébaucher vers ${r.e}, finir vers ${r.f}, poncer vers ${r.p} tr/min.`+(D>S.m.swing?` Plus de Ø ${S.m.swing} : tourner la poupée hors du banc, avec le porte-outil extérieur, en option.`:'')};
const calcS=()=>{const e=+$('k-e').value,r=+$('k-r').value;if(!(e>0)){$('k-s').textContent='Indiquer une épaisseur.';return}if(e>S.m.saw){$('k-s').textContent=`Trop haut : la scie coupe ${S.m.saw} mm au maximum.`;return}$('k-s').textContent=`Lame de ${large(r)} mm à ${dents(e)} dents par pouce, guides hauts à ${Math.ceil((e+4)/5)*5} mm de la table.`+(e<=6?' Bois très mince : le poser sur une chute plate pour garder trois dents dans la matière.':'')+(r&&r<27?' Rayon trop serré pour la lame de 6 mm : percer ou faire des entailles, puis finir au cylindre.':'')};
$('k-d').oninput=calcT;$('k-e').oninput=$('k-r').oninput=calcS;
// --- Tuto pas à pas
""")
R("let pdfOcc=false;",r"""const carnetPdf=async()=>{const PDF=await chargePdf(),d=new PDF({unit:'mm',format:'a4',compress:true}),M=14,LP=182,bas=279;let y=22;
  for(const[k,s]of[['corps','normal'],['gras','bold'],['titre','normal']]){d.addFileToVFS(k+'.ttf',POL[k]);d.addFont(k+'.ttf',k==='titre'?'Titre':'Corps',s)}
  const pol=(t,g,c='#12302f')=>{d.setFont(g===2?'Titre':'Corps',g===1?'bold':'normal');d.setFontSize(t);d.setTextColor(c)},lig=(t,w,ta,g)=>{pol(ta,g);return d.splitTextToSize(t,w)};
  for(const[k,[t,f]]of GM.entries()){if(k)d.addPage();y=22;pol(30,2);d.text(t,M,y+9);d.setFillColor('#f0a050');d.rect(M,y+14,16,1.3,'F');y+=22;
    for(const[n,s,g,l,a]of f){const vb=+(g.match(/viewBox="0 0 420 (\d+)"/)||[0,0])[1],hs=vb?92*vb/420+5:0,tb=g.includes('<table')?[...new DOMParser().parseFromString(g,'text/html').querySelectorAll('tr')].map(r=>[...r.children].map(c=>c.textContent)):[],L=l.map(x=>lig(x,LP-18,10)),A=a?lig(a,LP-10,9.5):[],H=13+hs+(tb.length?tb.length*6.2+4:0)+L.reduce((q,x)=>q+x.length*4.7+1.3,0)+(A.length?A.length*4.5+6:0)+5;
      if(y+H>bas){d.addPage();y=22}pol(15,2);d.text(n,M,y+6);pol(8.5,0,'#54706d');d.text(s,M+LP,y+6,{align:'right'});d.setDrawColor('#cddad6');d.setLineWidth(.3);d.line(M,y+9,M+LP,y+9);y+=13;
      if(vb){d.setFillColor('#eff4f1');d.roundedRect(M,y-1,98,hs-2,3,3,'F');d.addImage(await enImage(g.match(/<svg[\s\S]*?<\/svg>/)[0],420,vb,'#eff4f1'),'JPEG',M+3,y+.5,92,92*vb/420);y+=hs+1}
      if(tb.length){const w=LP/tb[0].length,x0=i=>tb[0].length===3?M+[0,46,100][i]:M+i*w;tb.forEach((r,i)=>{if(!i){d.setFillColor('#eff4f1');d.rect(M,y-1,LP,6.2,'F')}r.forEach((c,j)=>{pol(9.5,i?0:1);d.text(c,x0(j)+2,y+3.2)});y+=6.2});y+=4}
      L.forEach((x,i)=>{pol(10,1,'#a8480a');d.text(String(i+1),M+3,y+3.6,{align:'center'});pol(10);x.forEach((t,j)=>d.text(t,M+9,y+3.6+j*4.7));y+=x.length*4.7+1.3});
      if(A.length){y+=1;d.setFillColor('#fdeedb');d.roundedRect(M,y,LP,A.length*4.5+4,2,2,'F');pol(9.5);A.forEach((t,j)=>d.text(t,M+5,y+5+j*4.5));y+=A.length*4.5+5}y+=5}}
  const n=d.getNumberOfPages();for(let i=1;i<=n;i++){d.setPage(i);d.setFillColor('#0c3638');d.rect(0,0,210,13,'F');d.setFillColor('#f0a050');d.rect(0,13,210,.9,'F');pol(12,2,'#ffffff');d.text('Régler les machines',M,8.6);pol(8.5,0,'#cfe4df');d.text('L\'atelier de Christian',M+LP,8.4,{align:'right'});pol(8,0,'#54706d');d.text('Débrancher la machine avant tout réglage.',M,289.5);pol(8.5,1,'#54706d');d.text(`${i} / ${n}`,M+LP,289.5,{align:'right'})}
  return d.output('blob')};
$('pdfm').onclick=async()=>{if(pdfOcc)return;pdfOcc=true;const m=$('infom');m.textContent='Préparation du carnet PDF…';try{const b=await carnetPdf();m.textContent='Carnet prêt : confirmer l\'enregistrement.';m.textContent=await donne('carnet-reglage-machines.pdf',b)}catch(e){console.error(e);m.textContent='Le carnet n\'a pas pu être créé. Vérifier la connexion, puis réessayer.'}pdfOcc=false};
let pdfOcc=false;""")
i=h.index("$('pick').onclick=");h=h[:i]+"calcT();calcS();\n"+h[i:]
open('../index.html','w',encoding='utf8').write(h);print('réglages',len(h))
