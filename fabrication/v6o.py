# Douze jeux de société avec leur règle : 96 projets
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
# tracé des cases sur les plans : l ligne, c cercle, r rectangle, t texte
R("\nconst forme=","""
const TEINTE={rouge:'#c0392b',ciel:'#5f9fc0',miel:'#e39a1c',tige:'#5f8a4a'};
const grille=(n,c,m)=>Array.from({length:n+1},(_,i)=>i*c).flatMap(q=>[{l:[[q-n*c/2,m],[q-n*c/2,m+n*c]]},{l:[[-n*c/2,m+q],[n*c/2,m+q]]}]);
const forme=""")
R("const courbe=x=>x.poly&&(","const courbe=x=>x.poly&&!x.trace&&(")
R("const quad=(x,X,Y)=>{if(!courbe(x))","""const trace=(x,X,Y)=>{const k=(X(1000)-X(0))/1000,e='stroke="#2a1404" stroke-width="1"';return x.trace.map(q=>q.l?`<path d="M${q.l.map(p=>X(p[0]-x.cx)+' '+Y(p[1])).join('L')}" ${e} fill="none"/>`:q.c?`<circle cx="${X(q.c[0]-x.cx)}" cy="${Y(q.c[1])}" r="${(q.c[2]*k).toFixed(1)}" fill="${q.f||'none'}" ${e}/>`:q.r?`<rect x="${X(q.r[0]-x.cx)}" y="${Y(q.r[1]+q.r[3])}" width="${(q.r[2]*k).toFixed(1)}" height="${(q.r[3]*k).toFixed(1)}" fill="${q.f}"/>`:`<text x="${X(q.t[0]-x.cx)}" y="${(+Y(q.t[1])+q.h*k*.36).toFixed(1)}" text-anchor="middle" style="font-size:${(q.h*k).toFixed(1)}px;fill:#2a1404" font-size="${(q.h*k).toFixed(1)}" fill="#2a1404">${q.t[2]}</text>`).join('')};
const quad=(x,X,Y)=>{if(x.trace)return trace(x,X,Y);if(!courbe(x))""")
R("{cp:[['Quatre rainures, largeur × profondeur'","{trace:[-1,1].flatMap(s=>[{l:[[s*c/2,10],[s*c/2,D-10]]},{l:[[-D/2+10,D/2+s*c/2],[D/2-10,D/2+s*c/2]]}]),cp:[['Quatre rainures, largeur × profondeur'")
R("[[0,_.t/2,-b/2,90,0,0]],{cp:[['Côté d\\'une case',D],['Bordure',_.k]]}","[[0,_.t/2,-b/2,90,0,0]],{trace:[...cs.map(q=>({r:[q[0]-D/2,b/2-q[2]-D+.5,D,D],f:'#7a4a2a'})),...grille(8,D,_.k)],cp:[['Côté d\\'une case',D],['Bordure',_.k]]}")
# geste « Jouer » : la règle, pas des conseils de pose au mur
R("\nposer:['Mettre en place'","\njouer:['Jouer',['les joueurs','une table dégagée'],['Compter les pièces avant de commencer.','Expliquer la règle en jouant un ou deux tours à blanc.','Laisser commencer le plus jeune.','Recompter les pièces en rangeant la boîte.'],'Écrire la règle sur un carton et la glisser dans la boîte.','Petites pièces : jamais à portée d\\'un enfant de moins de 3 ans.'],\nposer:['Mettre en place'")
R("@poser Au départ, serrer les quilles","@jouer Au départ, serrer les quilles")
R("\n];\n// Thème, niveau",open('plus7.js',encoding='utf8').read().rstrip()+"\n];\n// Thème, niveau")
def ajoute(nom,corps):
    global h
    i=h.index("\nconst "+nom+"={")+1;j=h.index("};\n",i)+3;h=h[:j]+"Object.assign("+nom+",{"+corps+"});\n"+h[j:]
BB=" À ranger hors de portée des bébés : petites pièces."
f={'chevaux':"Mèche Forstner, peinture et finition EN 71-3, un dé.",'oie':"Pyrograveur, peinture et finition EN 71-3.",'paires':"Pyrograveur ou photos, vernis EN 71-3, un sac en toile.",'dames':"Teinte à bois, vernis mat, finition EN 71-3.",'mikado':"Peinture et finition EN 71-3.",'awale':"48 grosses billes ou graines, colle à bois, huile dure.",'merelle':"Fraise en V, finition EN 71-3.",'trappe':"Élastique rond de 3 mm, 1 m, contreplaqué de 8 mm, vis, vernis.",'fermer':"Tige d\\'acier Ø 6, deux dés, contreplaqué de 8 mm, feutre, finition EN 71-3.",'hanoi':"Colle à bois, finition EN 71-3.",'equilibre':"Peinture et finition EN 71-3.",'tangram':"Colle à bois, contreplaqué de 8 mm pour le fond, finition EN 71-3."}
petits={'chevaux','oie','dames','awale','merelle','fermer','trappe'}
ajoute('F',",".join(f"{k}:'{v}{BB if k in petits else ''}'" for k,v in f.items()))
ajoute('SEC',"""chevaux:'Panneau large et mince : le contreplaqué reste plat, un bois massif doit être bien sec et fini sur les deux faces.',oie:'Panneau large : cœur vers le haut et finition sur les deux faces.',paires:'Tuiles du même lot, bien sèches : une tuile voilée se reconnaît.',dames:'Panneau large : laisser reposer une semaine après le collage, puis raboter les dernières passes.',mikado:'Fil bien droit et bois sec, sinon les baguettes se tordent.',awale:'Dessus et fond : coller des bois à la même humidité, sinon l\\'ensemble se cintre.',merelle:'Peu sensible si la planche est sèche et finie des deux côtés.',trappe:'Le contreplaqué du fond reste plat : c\\'est ce qui compte ici.',fermer:'Laisser du jeu entre les volets : ils gonflent l\\'été.',hanoi:'Disques bien secs : un trou ovale se coincerait sur la tige.',equilibre:'Bloc épais : coller deux planches sèches plutôt qu\\'un seul gros morceau.',tangram:'Pièces bien sèches : c\\'est leur précision qui fait le jeu.'""")
ajoute('CHA',"""chevaux:(v,c)=>[['Côté du plateau',v.D,['marge',15],['15 cases',v.D-30],['marge',15]]],
oie:(v,c)=>[['Côté du plateau',v.D,['marge',15],['8 cases',v.D-30],['marge',15]]],
dames:(v,c)=>[['Côté du plateau',c('Plateau','Longueur'),['bordure',v.k],['8 cases',8*v.D],['bordure',v.k]]],
awale:(v,c)=>[['Longueur',v.D,['grenier et bord',85],['6 entraxes',v.D-170],['grenier et bord',85]],['Épaisseur totale',v.H+v.f,['fond',c('Fond','Épaisseur')],['dessus',c('Dessus','Épaisseur')]]],
merelle:(v,c)=>[['Côté du plateau',v.D,['marge',25],['6 écarts',v.D-50],['marge',25]]],
trappe:(v,c)=>[['Largeur',v.l,['côté',15],['traverse',c('Traverse','Longueur')],['côté',15]],['Hauteur',v.H+8,['fond',8],['bord',v.H]],['Porte',v.p+9,['palet',v.p],['jeu',9]]],
fermer:(v,c)=>[['Profondeur',v.p,['long côté',12],['petit côté',c('Petit côté','Longueur')],['long côté',12]],['Entre les petits côtés',v.D-24,['9 volets',9*c('Volet','Largeur')],['jeu en tout',v.D-24-9*c('Volet','Largeur')]]],
hanoi:(v,c)=>[['Tige',c('Tige','H'),['dans le socle',15],['6 disques',6*v.H],['dépasse',15]],['Socle',c('Socle','Longueur'),['bord',v.D/2+7],['2 entraxes',2*(v.D+8)],['bord',v.D/2+7]]],
equilibre:(v,c)=>[['Longueur d\\'un rondin',c('Rondin','H'),['dépasse',12],['lune',v.e],['dépasse',12]]],
tangram:(v,c)=>[['Longueur de la boîte',c('Fond','Longueur'),['bord',10],['jeu',4],['carré',v.D],['jeu',4],['bord',10]]]""")
i=h.index("const FORCE={");x="""Object.assign(X,{chevaux:['Jeux','moyen','Faire un vrai petit cheval découpé à la place du pion, ou un plateau pliant à charnières.',1],
oie:['Jeux','facile','Remplacer les cases par les lieux et les souvenirs de la famille, avec le prénom des enfants.',1],
paires:['Jeux','facile','Faire des paires chiffre et points, ou lettre et image, pour apprendre à lire en jouant.',1],
dames:['Jeux','moyen','Passer à cent cases et quarante pions quand ils seront grands, ou graver un échiquier au dos.',1],
mikado:['Jeux','facile','Le faire en version jardin, avec des baguettes d\\'un mètre en section 20.',1],
awale:['Jeux','moyen','Creuser les trous à la gouge dans un seul bloc, ou articuler deux moitiés pour ranger les graines dedans.',1],
merelle:['Jeux','facile','Graver un morpion ou un jeu de dames au dos, ou creuser un rangement sous le plateau.',1],
trappe:['Jeux','moyen','L\\'allonger à 660 mm pour jouer à quatre, en équipes, ou peindre un camp de chaque couleur.',1],
fermer:['Jeux','moyen','Monter jusqu\\'à douze volets pour les grands, ou ajouter un couvercle coulissant.',1],
hanoi:['Jeux','facile','Tourner les disques dans six essences différentes, avec leur nom gravé dessous.'],
equilibre:['Jeux','facile','Ajouter des animaux découpés à la place des rondins, ou un dé qui dit quelle couleur poser.',1],
tangram:['Jeux','facile','Le doubler pour jouer à deux et à celui qui trouve le premier.',1]});
"""
h=h[:i]+x+h[i:]
R("maison:[.2,.5]}","maison:[.2,.5],chevaux:[.75,.35],oie:[.75,.35],paires:[.75,.3],dames:[.62,.35],mikado:[.5,.4],awale:[.65,.35],merelle:[.65,.35],trappe:[.7,.45],fermer:[.55,.3],hanoi:[.3,.35],equilibre:[.25,.35],tangram:[.95,.2]}")
n=h.count('84 projets');assert n>=2;h=h.replace('84 projets','96 projets')
open('../index.html','w',encoding='utf8').write(h);print('96 projets',len(h),n)
