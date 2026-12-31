# Troène et machines complètes de l'atelier
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
# --- troène
R("'Peuplier':[450,","'Troène':[750,'#ead8b0','#c7a873',5,.4,.1],'Peuplier':[450,")
R("'Olivier':[7.7,4.9,24,","'Troène':[9.6,5.7,18,'non indiqué','non indiqué','non indiqué','Peu de mesures existent : le retrait est repris du frêne, de la même famille. Fendre les branches en deux pour écarter le cœur, peindre les bouts et sécher lentement.'],\n'Olivier':[7.7,4.9,24,")
import re
for i in('toupie','manche','bilboquet','echecs','stylo','yoyo','champignon'):
    a=h.index("{id:'%s'"%i);b=h.index("bois:[",a);c=h.index("]",b);assert b-a<900,i;h=h[:c]+",'Troène'"+h[c:]
R("préférer : ${p.bois.join(', ').toLowerCase()}.`);","préférer : ${p.bois.join(', ').toLowerCase()}.`)+motTroene(p,xs);")
# --- limites
R("vmax:3800,rab:4}","vmax:3800,rab:4,rl:330,rh:152,tab:85,ol:300,oh:80,per:40}")
ch=lambda k,t,a,b:f'<label for="m-{k}">{t}<input class="num" id="m-{k}" type="number" inputmode="numeric" min="{a}" max="{b}"></label>\n'
i=h.index('<h3>Raboteuse</h3>');j=h.index('<p>Ces limites, et la façon',i);rab=h[i+len('<h3>Raboteuse</h3>\n'):j]
h=h[:i]+'<h3>Raboteuse Metabo DH 330</h3>\n'+ch('rl','Largeur maxi (mm)',50,1000)+ch('rh','Épaisseur maxi (mm)',20,500)+rab+'<h3>Scie sur table Evolution R255TBL</h3>\n'+ch('tab','Hauteur de coupe (mm)',20,200)+'<h3>Scie à onglet Evolution R255SMS+</h3>\n'+ch('ol','Largeur de coupe (mm)',50,600)+ch('oh','Hauteur de coupe (mm)',20,200)+'<h3>Perceuse à colonne Bosch PBD 40</h3>\n'+ch('per','Ø maxi dans le bois (mm)',5,120)+'<h3>Aussi dans l\'atelier</h3>\n<p>Combiné de ponçage Peugeot EnergySand-200, ponceuse orbitale, défonceuse, scie circulaire, scie sauteuse, perceuse sans fil Makita, affûtage des gouges, outillage pour stylos.</p>\n'+h[j:]
R("viennent des notices du fabricant.</p>","viennent des notices et des fiches techniques des fabricants.</p>")
# --- réglages par projet
i=h.index("const longues=") if "const longues=" in h else h.index(",longues=xs=>");j=h.index("`:'';",i)
h=h[:i]+",longues=xs=>trop(xs)?`Pièces de plus de ${S.m.gor} mm : les couper à longueur à la scie à onglet ou à la scie circulaire. Le bâti de la scie à ruban arrête la planche."+h[j:]
R("if(trop(xs))o.push(['À longueur',longues(xs)]);return o.map","o.unshift(...parc(p,v,xs));return o.map")
R("const aScier=",open('parc.js',encoding='utf8').read()+"const aScier=")
R("fo=forages(p,v);if","fo=forages(p,v).filter(d=>!colonne(p,v).includes(d));if")
R("$('regl').innerHTML=reglages(p,v,xs).map(([a,b])=>`<div><dt>${a}</dt><dd>${nbs(b)}</dd></div>`).join('')","{const g=new Map();for(const[a,b]of reglages(p,v,xs))g.set(a,[...(g.get(a)||[]),b[0].toUpperCase()+b.slice(1)]);$('regl').innerHTML=[...g].map(([a,b])=>`<div><dt>${a}</dt>${b.map(t=>`<dd>${nbs(t)}</dd>`).join('')}</div>`).join('')}")
R("  if(!p.bois.includes(S.bois)){txt(","  {const m=motTroene(p,xs);if(m){txt(m.trim(),M,LP,10);y+=2}}\n  if(!p.bois.includes(S.bois)){txt(")
# --- gestes : une raboteuse, pas de dégauchisseuse
i=h.index("raboter:['Dégauchir");j=h.index("\n",i)
h=h[:i]+"""raboter:['Dresser et raboter',['raboteuse','support plat et cales','scie sur table','équerre'],['Planche voilée : la poser sur un support plat, creux dessous, et caler les vides pour qu\\'elle ne bascule pas.','La passer ainsi à la raboteuse jusqu\\'à ce que le dessus soit plat. Retourner sans le support et mettre à l\\'épaisseur.','Enlever 1 à 2 mm par passe, jamais plus de 3.','Dresser un chant à la défonceuse le long d\\'une règle, déligner l\\'autre à la scie sur table, puis couper à longueur.'],'Lire le fil sur le chant et raboter dans le sens où il monte, pour éviter les arrachements.','Raboter la planche entière avant de la couper : une pièce courte peut basculer entre les rouleaux. Ne jamais mettre les mains dans la machine, casque sur les oreilles.'],"""+h[j:]
R("['scie à onglet ou scie circulaire','butée','équerre']","['scie à onglet','butée','équerre']")
R("['mortaiseuse ou ciseau et maillet'","['défonceuse ou perceuse à colonne','ciseau et maillet'")
R("['défonceuse ou toupie'","['défonceuse'")
R("['ponceuse à bande et cale','abrasifs 80 à 240'","['ponceuse à bande, ponceuse orbitale et cale','abrasifs 80 à 240'")
for a,b in(("Dégauchir et raboter les planches","Dresser et raboter les planches"),("Dégauchir une face et un chant de chaque lamelle, puis","Dresser une face et un chant de chaque lamelle, puis"),("Dégauchir et raboter les lames","Dresser et raboter les lames")): R(a,b)
R("et percer à la scie cloche Ø ${v.D-14}.","et percer les trous de Ø ${v.D-14}${v.D-14>S.m.per?', à la défonceuse avec un gabarit':', à la mèche Forstner ou à la scie cloche'}.")
# --- fiches
i=h.index("['Percer à la perceuse à colonne'");j=h.index("['Brancher l\\'aspiration'",i)
h=h[:i]+open('fiches2.js',encoding='utf8').read()+h[j:]
R("['Perceuse, ponceuse et aspiration',[","['Raboteuse, scies, perceuse et ponceuse',[")
R(" : prendre la vitesse la plus proche en dessous."," : les régler avec la molette et les lire sur l\\'afficheur.")
R("d'après les notices Record Power.","d'après les notices Record Power. Limites des autres machines : d'après les fiches Metabo, Evolution, Bosch et Peugeot.")
open('../index.html','w',encoding='utf8').write(h);print('parc',len(h))
