# Réglages propres aux machines de l'atelier : tour Coronet Envoy et scie à ruban Sabre-300
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
# --- machines : limites relevées sur les plaques
R("m:{swing:350,len:1000,saw:200}","m:{...MA}")
R("let S={p:'bol'","const MA={swing:410,len:610,saw:254,gor:292,vmin:100,vmax:3800},MK=Object.keys(MA);\nlet S={p:'bol'")
R("for(const k of['swing','len','saw'])","for(const k of MK)",3)
R("??S.m[k];r.pl=","??S.m[k];if(r.m.swing===350&&r.m.len===1000&&r.m.saw===200)r.m={...MA};if(r.m.vmin>r.m.vmax)r.m.vmin=r.m.vmax;r.pl=")
i=h.index('<div class="mach">');j=h.index("</p></div>",i)+len("</p></div>")
ch=lambda k,t,a,b:f'<label for="m-{k}">{t}<input class="num" id="m-{k}" type="number" inputmode="numeric" min="{a}" max="{b}"></label>\n'
h=h[:i]+'<div class="mach">\n<h3>Tour Record Power Coronet Envoy</h3>\n'+ch('swing','Ø maxi au-dessus du banc (mm)',50,1500)+ch('len','Distance entre pointes (mm)',100,3000)+ch('vmin','Vitesse la plus basse (tr/min)',50,2000)+ch('vmax','Vitesse la plus haute (tr/min)',500,6000)+'<p>Cône Morse 2. Mandrin et plateaux en M33 × 3,5.</p>\n<h3>Scie à ruban Record Power Sabre-300</h3>\n'+ch('saw','Hauteur de coupe (mm)',30,800)+ch('gor','Passage entre lame et bâti (mm)',100,1500)+"""<p>Lames de 2420 mm de long, de 6 à 19 mm de large. Table de 480 × 400 mm.</p>
<table class="lames"><thead><tr><th>Lame</th><th>Virage le plus serré</th></tr></thead><tbody><tr><td>6 mm</td><td>rayon 20</td></tr><tr><td>10 mm</td><td>rayon 40</td></tr><tr><td>13 mm</td><td>rayon 65</td></tr><tr><td>16 mm</td><td>rayon 100</td></tr><tr><td>19 mm</td><td>rayon 140</td></tr></tbody></table>
<p>Rayons indicatifs, en mm : ils changent selon la lame et l'épaisseur du bois. Faire un essai dans une chute.</p></div>
<p>Le carnet prévient dès qu'un projet ne passe pas. Avec une rallonge de banc, augmenter la distance entre pointes.</p></div>"""+h[j:]
R(".mach{display:grid;gap:12px}",".mach{display:grid;gap:12px}.mach h3{margin:14px 0 0}.mach h3:first-child{margin-top:0}.mach p{margin:0}.lames{width:100%}.lames th,.lames td{text-align:left;padding:5px 0;color:inherit}")
# --- vitesses bornées par le tour, lame conseillée d'après les courbes du plan
R("return[Math.min(2000,r(150000/g)),Math.min(2800,r(230000/x.dm))]};","""const b=(n,M)=>Math.max(S.m.vmin,Math.min(S.m.vmax,M,n));return[b(r(150000/g),2000),b(r(230000/x.dm),2800)]};
"""+open('rayon.js',encoding='utf8').read())
R("(q.fil==='y'?' Fil dans la hauteur de la pièce.':' Fil dans la longueur de la pièce.')}</p></div>","(q.fil==='y'?' Fil dans la hauteur de la pièce.':' Fil dans la longueur de la pièce.')}</p><p>Scie à ruban : ${lame(q)}.</p></div>")
R("<p>Tour : ébauche vers","${q.brut.c?'':`<p>Scie à ruban : ${lame(q)}.</p>`}<p>Tour : ébauche vers")
R("Regrouper les pièces de même largeur pour les raboter ensemble.')+'</p>';","Regrouper les pièces de même largeur pour les raboter ensemble.')+longues(xs)+'</p>';")
# --- gestes
R("'Choisir la lame : large pour une coupe droite, étroite pour une courbe.'","'Monter la bonne lame : 13 à 19 mm pour une coupe droite, 6 à 10 mm pour une courbe.'")
R("['scie à ruban, lame étroite','gabarit','cylindre ou râpe']","['scie à ruban, lame de 6 à 10 mm','gabarit','ponceuse à disque','cylindre ou râpe']")
R("'Reprendre au cylindre ponceur ou à la râpe jusqu\\'au trait.'","'Finir les bosses et les chants droits à la ponceuse à disque, les creux au cylindre ou à la râpe.'")
R("Arrêter, puis dégager.'],","Arrêter, puis dégager. À la ponceuse à disque, poser le bois du côté où le disque descend.'],")
R("['scie à ruban, lame large','guide haut']","['scie à ruban, lame de 13 à 19 mm','guide haut']")
R("['mandrin porte-mèche','mèche Forstner ou longue'","['mandrin porte-mèche sur cône Morse 2','mèche Forstner ou longue'")
R("['ponceuse et cale','abrasifs 80 à 240'","['ponceuse à bande et cale','abrasifs 80 à 240'")
R("['Retirer le porte-outil.','Démarrer","['Retirer le porte-outil et approcher la bouche d\\'aspiration.','Démarrer")
R("onglet:['Couper un angle juste'","""longueur:['Couper à longueur',['scie à onglet ou scie circulaire','butée','équerre'],['Contrôler que la lame est bien d\\'équerre.','Couper un premier bout net.','Fixer une butée à la cote finie.','Couper toutes les pièces contre cette butée, sans la bouger.'],'Souffler la poussière contre la butée avant chaque coupe : elle fausse la longueur.','Tenir la pièce contre le guide et attendre l\\'arrêt de la lame avant de reprendre la chute.'],
onglet:['Couper un angle juste'""")
R("caisse:'raboter contour ruban visser","caisse:'raboter contour longueur visser")
# --- boîte chantournée : coins assez ronds pour la lame de 6 mm
i=h.index("const sup=");j=h.index("\n",i)
h=h[:i]+"""const coude=(w,h,y,r,a)=>{r=Math.min(r,w/2,h/2);const u=w/2*Math.cos(a),v=h/2*Math.sin(a),de=t=>{const x=Math.abs(u*t)-w/2+r,z=Math.abs(v*t)-h/2+r;return Math.hypot(Math.max(x,0),Math.max(z,0))+Math.min(Math.max(x,z),0)-r};let p=0,q=2;for(let i=0;i<40;i++){const m=(p+q)/2;de(m)>0?q=m:p=m}return[u*p,y+h/2+v*p]};
const sup=(w,h,y,r)=>Array.from({length:120},(_,i)=>coude(w,h,y,r,i*Math.PI/60));"""+h[j:]
i=h.index(" const cp=(w,h,y,a)=>");j=h.index("a0=.12;",i);h=h[:i]+" const cp=coude,"+h[j:]
R("x=sup(tw-1,th-1,_.p+.5),ext=sup(D,H,0),","rc=Math.max(20.5,.4*th),x=sup(tw-1,th-1,_.p+.5,rc-.5),ext=sup(D,H,0,rc+_.p),")
R("cp(tw-1,th-1,_.p+.5,a0","cp(tw-1,th-1,_.p+.5,rc-.5,a0");R("cp(tw-1-2*_.q,th-1-2*_.q,_.p+.5+_.q,a0","cp(tw-1-2*_.q,th-1-2*_.q,_.p+.5+_.q,Math.max(6,rc-.5-_.q),a0")
R("trous:[sup(tw,th,_.p)]","trous:[sup(tw,th,_.p,rc)]")
R("`${tw} × ${th}`],['Paroi',_.p]]","`${tw} × ${th}`],['Rayon des coins de l\\'ouverture',mm(rc)],['Paroi',_.p]]")
R("v.p=Math.min(v.p,Math.floor(v.H*.27))","v.p=Math.min(v.p,Math.floor(v.H*.27),Math.floor((v.H-42)/2))")
R("Monter une lame étroite, de 5 à 6 mm, bien tendue","Monter la lame de 6 mm, bien tendue")
R("Lame de scie à ruban de 5 à 6 mm","Lame de scie à ruban de 6 mm")
R("L'évider par le dessus, en laissant ${v.q} mm partout.`","L'évider par le dessus, en laissant ${v.q} mm partout.`,'Les coins du creux sont trop serrés pour tourner d\\'un coup : les dégager en plusieurs entailles droites, puis finir au cylindre.'")
R("à la scie à ruban, lame étroite.","à la scie à ruban, lame de 6 mm.")
# --- fiche PDF
R("d.text(s,M+30,y+7+i*5));y+=H0+5}","""d.text(s,M+30,y+7+i*5));y+=H0+5}
  {const g={};for(const x of xs)if(x.brut&&!x.brut.c)(g[lame(x)]??=[]).push(x.n.toLowerCase());const D1=xs.filter(x=>x.brut),A=Object.entries(g),maj1=s=>s[0].toUpperCase()+s.slice(1),T=[...A.map(([k,n])=>['Scie à ruban',(A.length>1?maj1(n.join(', '))+' : ':'')+(A.length>1?k:maj1(k))+'.']),...Object.entries(D1.filter(x=>!x.brut.pl).reduce((o,x)=>{(o[`ébauche vers ${vit(x)[0]}, finition vers ${vit(x)[1]} tr/min.`]??=[]).push(x.n.toLowerCase());return o},{})).map(([k,n])=>['Tour',(D1.length>1?n.join(', ')+' : ':'')+k])];if(longues(xs))T.push(['À longueur',longues(xs).trim()]);
  const Q=T.map(([a,b])=>[a,lig(maj1(b),LP-34,9)]),H1=Q.reduce((s,q)=>s+q[1].length*4.4+1.2,0)+11.5;place(H1);boite(M,y,LP,H1,C.teinte);pol(10.5,1,C.vert);d.text('Réglages des machines',M+5,y+7);let Y=y+13;for(const[a,l]of Q){pol(9,1,C.encre);d.text(a,M+5,Y);pol(9);l.forEach((s,i)=>d.text(s,M+30,Y+i*4.4));Y+=l.length*4.4+1.2}y+=H1+5}""")
R("while(tt>24&&lig(p.n,wt,tt,2)","while(tt>24&&(pol(tt,2),p.n.split(' ').some(m=>d.getTextWidth(m)>wt-1)||lig(p.n,wt,tt,2)");R("d.getTextWidth(l)>wt))tt-=2;","d.getTextWidth(l)>wt)))tt-=2;")
open('../index.html','w',encoding='utf8').write(h);print('machines',len(h))
