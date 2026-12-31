import json
h=open('../index.html',encoding='utf8').read();F=json.load(open('fonts.json'))
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# photo sur fond d'atelier, en bandeau
i=h.index("  const photo=(p,v)=>{");j=h.index("  return{montre,vignettes,photo,",i)
h=h[:i]+"""  const photo=(p,v)=>{const a=ang,e=el,G0={obj,haut,av},n=1000,L=1640;av=null;[el,ang]=vu0(p.id);deco.visible=false;pivot.remove(G0.obj);obj=null;pose(p,v,S.bois);rd.setPixelRatio(1);rd.setSize(n,n,false);pivot.rotation.y=ang;cadre(n,n,haut>.75?1.2:1.22);rd.render(sc,cam);
    const c=document.createElement('canvas');c.width=L;c.height=n;const x=c.getContext('2d'),g=x.createRadialGradient(1130,500,60,1130,500,1050);g.addColorStop(0,'#4a978f');g.addColorStop(.5,'#1f6461');g.addColorStop(1,'#0c3638');x.fillStyle=g;x.fillRect(0,0,L,n);x.drawImage(cv,L-n+45,0);ang=a;el=e;deco.visible=true;pivot.remove(obj);obj.traverse(o=>o.geometry&&o.geometry.dispose());({obj,haut,av}=G0);pivot.add(obj);taille();rendu();return c.toDataURL('image/jpeg',.9)};
"""+h[j:]
i=h.index("const encre={");j=h.index("const dl=window.claude?.use",i)
new=r"""const POL={corps:'@corps@',gras:'@gras@',titre:'@titre@'};
const encre={'--ink':'#12302f','--soft':'#54706d','--link':'#a8480a','--bg':'#ffffff','--tint':'#ffffff'};
const fonteSvg=`<style>@font-face{font-family:"DM Sans";font-weight:400 500;src:url(data:font/ttf;base64,${POL.corps})}@font-face{font-family:"DM Sans";font-weight:700;src:url(data:font/ttf;base64,${POL.gras})}</style>`;
const enImage=(svg,w,h,fond='#ffffff')=>new Promise((ok,non)=>{const im=new Image();im.onload=async()=>{if(im.decode)await im.decode().catch(()=>{});const c=document.createElement('canvas');c.width=w*2.6;c.height=h*2.6;const x=c.getContext('2d');x.fillStyle=fond;x.fillRect(0,0,c.width,c.height);x.drawImage(im,0,0,c.width,c.height);ok(c.toDataURL('image/jpeg',.88))};im.onerror=non;
  im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg.replace(/var\((--\w+)\)/g,(m,k)=>encre[k]||'#000').replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ').replace('>','>'+fonteSvg))});
const fichePdf=async(p,v)=>{const PDF=await chargePdf(),d=new PDF({unit:'mm',format:'a4',compress:true}),M=14,LP=182,bas=279,HB=128,C={nuit:'#0c3638',vert:'#1b5a59',encre:'#12302f',doux:'#54706d',brun:'#a8480a',or:'#f0a050',creme:'#fbf3e6',teinte:'#eff4f1',peche:'#fdeedb',trait:'#cddad6'};let y=M;
  for(const[k,s]of[['corps','normal'],['gras','bold'],['titre','normal']]){d.addFileToVFS(k+'.ttf',POL[k]);d.addFont(k+'.ttf',k==='titre'?'Titre':'Corps',s)}
  const pol=(t,g,c)=>{d.setFont(g===2?'Titre':'Corps',g===1?'bold':'normal');d.setFontSize(t);d.setTextColor(c||C.encre)},ht=t=>t*.3528*1.32;
  const boite=(x,Y,w,h,c,r=2.5)=>{d.setFillColor(c);d.roundedRect(x,Y,w,h,r,r,'F')};
  const place=n=>{if(y+n>bas){d.addPage();y=22;return true}return false};
  const lig=(t,w,ta,g)=>{pol(ta,g);return d.splitTextToSize(t,w)},mes=(t,w,ta,g)=>lig(t,w,ta,g).length*ht(ta);
  const txt=(t,x,w,ta,g,c)=>{for(const l of lig(t,w,ta,g)){place(ht(ta));pol(ta,g,c);d.text(l,x,y+ta*.3528);y+=ht(ta)}};
  const titre=(t,n=24)=>{place(n+17);y+=y>30?7:0;pol(23,2);d.text(t,M,y+7);d.setFillColor(C.or);d.rect(M,y+10.5,16,1.3,'F');y+=17};
  const xs=pieces(p,v),et=etapes(p,v),de=DET[p.id]?DET[p.id](v):{},a=achat(p,v),ph=vue?vue.photo(p,v):null;
  // couverture
  d.setFillColor(C.nuit);d.rect(0,0,210,HB,'F');if(ph)d.addImage(ph,'JPEG',0,0,210,HB);
  pol(9.5,1,C.or);d.text('L\'ATELIER DE CHRISTIAN',M,17,{charSpace:.5});
  const wt=80;let tt=44;while(tt>24&&lig(p.n,wt,tt,2).some((l,i,q)=>q.length>2||d.getTextWidth(l)>wt))tt-=2;y=34;for(const l of lig(p.n,wt,tt,2)){pol(tt,2,'#ffffff');d.text(l,M,y+tt*.27);y+=tt*.36}
  y+=5;for(const l of lig($('dims').textContent,wt-6,12.5,1)){pol(12.5,1,C.or);d.text(l,M,y+4);y+=6.2}y+=3;for(const l of lig(p.d,wt-6,10.5)){pol(10.5,0,'#e3efeb');d.text(l,M,y+4);y+=5.3}
  // repères rapides
  y=HB+8;const ch=[['Niveau',X[p.id][1]],['Essence',S.bois],['Poids fini','environ '+kg(xs.reduce((s,x)=>s+poids(x),0))],['Bois à acheter',fr(a.vol*1000,1)+' dm³']],lc=(LP-12)/4;
  ch.forEach(([k,t],i)=>{const q=M+i*(lc+4);boite(q,y,lc,18,C.teinte);pol(8.5,0,C.doux);d.text(k,q+4,y+6);let s=13;pol(s,1);while(d.getTextWidth(t)>lc-7)pol(--s,1);d.text(t[0].toUpperCase()+t.slice(1),q+4,y+13)});y+=24;
  if(!p.bois.includes(S.bois)){txt('Essences conseillées : '+p.bois.join(', ')+'.',M,LP,9.5,0,C.doux);y+=2}
  {const l=lig(F[p.id],LP-34,10.5),H0=Math.max(11,l.length*5+6);boite(M,y,LP,H0,C.peche);pol(10.5,1,C.brun);d.text('À prévoir',M+5,y+7);pol(10.5);l.forEach((s,i)=>d.text(s,M+30,y+7+i*5));y+=H0+5}
  // débit
  const deb=xs.filter(x=>x.brut),hd=7.4;place(20+Math.min(4,deb.length)*hd);{let r=[...deb];while(r.length){const n=Math.min(r.length,Math.floor((bas-y-19)/hd)),b=r.splice(0,Math.max(1,n)),H0=19+b.length*hd;boite(M,y,LP,H0,C.or,3.5);pol(19,2,'#2a1404');d.text('Débit',M+6,y+10.5);pol(9,0,'#4a2608');d.text('longueur × largeur × épaisseur, surcote comprise, en mm',M+LP-6,y+10,{align:'right'});let Y=y+15;d.setDrawColor('#c9782a');d.setLineWidth(.2);
      for(const x of b){d.line(M+6,Y,M+LP-6,Y);d.setDrawColor('#2a1404');d.setLineWidth(.35);d.circle(M+8,Y+3.8,1.5);pol(10.5,0,'#2a1404');d.text((x.brut.s?'Bloc':x.brut.nb||x.n)+(x.q&&!x.brut.nb?' × '+x.q:''),M+13,Y+5);pol(11.5,1,'#2a1404');d.text(brut(x.brut),M+LP-6,Y+5,{align:'right'});d.setDrawColor('#c9782a');d.setLineWidth(.2);Y+=hd}y+=H0+4;if(r.length)place(60)}}
  if(p.aussi)txt(p.aussi(v),M,LP,10);
  const cha=chaines(p,v),chaine=()=>{titre('Chaînes de cotes',26);for(const[n,t,...s]of cha){place(23);pol(11,1);d.text(n,M,y+4);pol(11,1,C.brun);d.text(`${nf(t)} au total`,M+LP,y+4,{align:'right'});y+=6.5;const mi=s.map(q=>{pol(8.5);return Math.max(11,d.getTextWidth(q[0])+4)}),lib=LP-mi.reduce((x,q)=>x+q,0)-(s.length-1),tot=s.reduce((x,q)=>x+q[1],0)||1;let x=M;
      s.forEach((q,i)=>{const w=mi[i]+Math.max(0,lib)*q[1]/tot;boite(x,y,w,11,i%2?C.peche:C.teinte,1.5);pol(11,1);d.text(nf(q[1]),x+w/2,y+4.9,{align:'center'});pol(8.5,0,C.doux);d.text(q[0],x+w/2,y+9,{align:'center'});x+=w+1});y+=15.5}},chFait=cha.length&&y+24+cha.length*22<bas;if(chFait)chaine();
  const notes=()=>{const H0=Math.min(78,bas-y-2);boite(M,y+2,LP,H0,C.teinte,3.5);pol(16,2);d.text('Notes d\'atelier',M+6,y+12);d.setDrawColor(C.trait);d.setLineWidth(.25);for(let Y=y+22;Y<y+H0-1;Y+=8.5)d.line(M+6,Y,M+LP-6,Y)},nt=y+44<bas;if(nt)notes();
  // plans et cotes, deux par rangée
  d.addPage();y=22;titre('Plans et cotes finies',80);y-=3;txt('En millimètres. Les petits chiffres s\'enchaînent le long de la pièce : leur somme donne la cote totale.',M,LP,9.5,0,C.doux);y+=3;const cel=xs.length===1?LP:88.5,pad=4;
  for(let i=0;i<xs.length;i+=2){const r=[];for(const x of xs.slice(i,i+2)){const W=xs.length===1?640:440,Hh=Math.round(Math.min(xs.length===1?500:330,Math.max(200,x.H*(W-230)/x.dm+94)));const im=await enImage(`<svg width="${W}" height="${Hh}" viewBox="0 0 ${W} ${Hh}" font-family="DM Sans,Helvetica,Arial,sans-serif" font-weight="500" font-size="15" fill="#12302f">${dessin(x,W,Hh)}</svg>`,W,Hh,C.teinte);
      const l=(x.poly?x.cc.map(c=>[c[0],typeof c[1]==='number'?String(mm(c[1])):String(c[1])]):[['Hauteur totale',String(mm(x.H))],...cotes(x).map(c=>[`${c.l}   ${c.n}, à ${mm(c.z)} du bas`,'Ø '+mm(c.r*2)])]).map(c=>({t:lig(c[0],cel-2*pad-24,9.5),v:c[1]}));
      r.push({x,im,hi:(cel-2*pad)*Hh/W,l,hl:l.reduce((s,c)=>s+c.t.length*4.2+1.6,0)})}
    const H0=Math.max(...r.map(c=>14+c.hi+c.hl+5));place(H0+5);
    r.forEach((c,j)=>{const x=M+j*(LP-cel);let Y=y;boite(x,Y,cel,H0,C.teinte,3.5);pol(15,2);d.text(c.x.n,x+pad+1,Y+8.5);if(c.x.q){const w=d.getTextWidth(c.x.n);boite(x+pad+w+4,Y+3.6,11,6.4,C.vert,3.2);pol(9.5,1,'#ffffff');d.text('× '+c.x.q,x+pad+w+9.5,Y+8.1,{align:'center'})}Y+=12;d.addImage(c.im,'JPEG',x+pad,Y,cel-2*pad,c.hi);Y+=c.hi+2;d.setDrawColor(C.trait);d.setLineWidth(.2);
      for(const q of c.l){d.line(x+pad,Y,x+cel-pad,Y);pol(9.5);q.t.forEach((s,k)=>d.text(s,x+pad+1,Y+4.1+k*4.2));pol(10,1,C.brun);d.text(q.v,x+cel-pad-1,Y+4.1,{align:'right'});Y+=q.t.length*4.2+1.6}});
    y+=H0+5}
  // chaînes de cotes : en première page si elles y tiennent
  if(cha.length&&!chFait)chaine();
  // achat
  const k=LP/S.pl.L,hp=Math.max(14,S.pl.l*k*1.15),ky=hp/S.pl.l;titre('Bois à acheter',30);
  for(const g of a.groupes){place(12+(g.B.length?hp:0));txt(titrePl(g),M,LP,11.5,1);y+=1.5;for(const q of g.trop)txt(`${q.n} : ${q.L} mm de long. Il faut une planche d'au moins ${up5(q.L+30)} mm.`,M,LP,10,1,'#a01d16');
    for(const b of g.B){place(hp+3);boite(M,y,LP,hp,'#d9a566',1);d.setDrawColor('#7a4a1c');d.setLineWidth(.2);for(const o of b.p){d.setFillColor('#f9e8cf');d.rect(M+(o.x+15)*k,y+(o.y+5)*ky,o.L*k,o.w*ky,'FD');pol(Math.min(10,o.w*ky*2.2),1);d.text(String(o.i+1),M+(o.x+15+o.L/2)*k,y+(o.y+5+o.w/2)*ky,{align:'center',baseline:'middle'})}y+=hp+2.5}
    g.it.forEach((q,i)=>{const s=lig(itemPl(q),LP-10,9.5);place(s.length*4.4);d.setFillColor(C.or);d.circle(M+2.2,y+2.3,2.2,'F');pol(8,1,'#2a1404');d.text(String(i+1),M+2.2,y+3.3,{align:'center'});pol(9.5);s.forEach((l,j)=>d.text(l,M+7,y+3.5+j*4.4));y+=s.length*4.4+1.2});y+=4}
  for(const c of a.car)txt(`Carrelet ${c.c} × ${c.c}${alter(c.alt)} : ${up5(c.L)} mm en tout (${c.d.join(', ').toLowerCase()})`,M,LP,10.5);
  for(const c of a.part)txt(`${c.n} : ${c.t}. ${c.x}`,M,LP,10.5);
  y+=2;txt(`Volume : ${fr(a.vol*1000,1)} dm³${S.pl.p?', '+prixBois(a):''}. Calcul pour des planches de ${S.pl.L} × ${S.pl.l} mm, à vérifier avant l'achat.`,M,LP,9.5,0,C.doux);
  // étapes
  titre('Pas à pas',55);const X0=M+13,LX=LP-13,ls=100;
  for(let i=0;i<et.length;i++){const e=et[i],s=de[i],se=et.findIndex(q=>q.g===e.g)===i?G[e.g][4]:'',vb=s?.s?+s.s.match(/viewBox="0 0 420 (\d+)"/)[1]:0,hs=vb?ls*vb/420+8:0,hsec=se?mes(se,LX-32,9)+5:0;
    const tot=8+mes(e.t,LX-10,10.5)+hs+(s?.l||[]).reduce((q,l)=>q+mes(l,LX-6,10)+1,0)+hsec+8;place(tot<150?tot:60+hs);
    const y1=y,pg=d.getNumberOfPages();d.setFillColor(C.or);d.circle(M+4.5,y+4,4.5,'F');pol(13,2,'#2a1404');d.text(String(i+1),M+4.5,y+5.6,{align:'center'});d.setDrawColor(C.doux);d.setLineWidth(.35);d.roundedRect(M+LP-6,y+1,5.4,5.4,1.2,1.2);
    pol(15,2);d.text(G[e.g][0],X0,y+5.8);y+=8.5;txt(e.t,X0,LX-10,10.5);y+=1;
    if(vb){place(hs+2);boite(X0,y+1,ls+6,hs-2,C.teinte,3);d.addImage(await enImage(s.s,420,vb,C.teinte),'JPEG',X0+3,y+3,ls,ls*vb/420);y+=hs+1.5}
    for(const l of s?.l||[]){const q=lig(l,LX-6,10);place(q.length*ht(10));d.setFillColor(C.or);d.circle(X0+1.2,y+2.4,.9,'F');txt(l,X0+5,LX-6,10);y+=1}
    if(se){y+=1;place(hsec+1);boite(X0,y,LX,hsec,C.peche,2);pol(9,1,C.brun);d.text('Sécurité',X0+4,y+5.3);pol(9);lig(se,LX-32,9).forEach((l,j)=>d.text(l,X0+24,y+5.3+j*ht(9)));y+=hsec}
    if(d.getNumberOfPages()===pg&&i<et.length-1&&y-y1>14){d.setDrawColor(C.trait);d.setLineWidth(.5);d.line(M+4.5,y1+10,M+4.5,y+3)}y+=6}
  if(!nt&&y+46<bas)notes();
  const n=d.getNumberOfPages();for(let i=1;i<=n;i++){d.setPage(i);if(i>1){d.setFillColor(C.nuit);d.rect(0,0,210,13,'F');d.setFillColor(C.or);d.rect(0,13,210,.9,'F');pol(12,2,'#ffffff');d.text(p.n,M,8.6);pol(8.5,0,'#cfe4df');d.text('L\'atelier de Christian',M+LP,8.4,{align:'right'})}
    pol(8,0,C.doux);d.text('Cotes calculées, à vérifier par un montage à blanc.',M,289.5);pol(8.5,1,C.doux);d.text(`${i} / ${n}`,M+LP,289.5,{align:'right'})}
  return d.output('blob')};
"""
for k in F: new=new.replace('@%s@'%k,F[k])
h=h[:i]+new+h[j:]
open('../index.html','w',encoding='utf8').write(h);print('final',len(h))
