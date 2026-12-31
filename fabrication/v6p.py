# Douze autres jeux : 108 projets
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
# traits d'un plan (vu de dessus, y=0 devant) posés sur la pièce en 3D ; couleur et largeur des traits
R("\nconst forme=","\nTEINTE.lilas='#8d79b0';TEINTE.petale='#ffffff';\nconst fils=(L,D,y,d,r)=>L.map(l=>({deco:d,fil:l.map(q=>[q[0],y,D/2-q[1]]),ray:r}));\nconst forme=")
R("""join('L')}" ${e} fill="none"/>`:q.c""","""join('L')}" ${q.e||q.w?`stroke="${q.e||'#2a1404'}" stroke-width="${q.w||1}"`:e} fill="none"/>`:q.c""")
R("\n];\n// Thème, niveau",open('plus8.js',encoding='utf8').read().rstrip()+"\n];\n// Thème, niveau")
def ajoute(nom,corps):
    global h
    i=h.index("\nconst "+nom+"={")+1;j=h.index("};\n",i)+3;h=h[:j]+"Object.assign("+nom+",{"+corps+"});\n"+h[j:]
BB=" À ranger hors de portée des bébés : petites pièces."
f={'serpents':"Pyrograveur, peinture et finition EN 71-3."+BB,'chinoises':"Mèche Forstner, peinture et finition EN 71-3."+BB,'renard':"Fraise en V ou pyrograveur, finition EN 71-3."+BB,'hollandais':"Contreplaqué de 9 mm, vis, vernis dur, cire sèche.",'curling':"Contreplaqué de bouleau de 12 mm, vis, vernis, cire sèche, peinture EN 71-3.",'toupiquille':"Contreplaqué de 9 mm, vis, finition EN 71-3."+BB,'bagatelle':"Contreplaqué de 12 mm, 35 clous de laiton à tête ronde de 25 mm, dix billes de 16 mm, vis, vernis."+BB,'labyrinthe':"Contreplaqué de 9 mm, une bille de 16 mm, colle, finition EN 71-3."+BB,'peche':"Dix pitons fermés de 18 mm, deux crochets ronds, ficelle, peinture et finition EN 71-3. Un adulte à côté pendant le jeu.",'piste':"Feutre vert autocollant, huile dure."+BB,'carrees':"Huile dure, peinture EN 71-3.",'sacs':"Contreplaqué de 12 mm, vis, deux boulons M8 et écrous freins, toile solide, 1,6 kg de maïs ou de riz, vernis."}
ajoute('F',",".join(f"{k}:'{v}'" for k,v in f.items()))
ajoute('SEC',"""serpents:'Panneau large et mince : bien sec, et la même finition sur les deux faces.',chinoises:'Un disque massif devient un peu ovale : sans gêne ici, si le panneau est sec avant le perçage.',renard:'Peu sensible si la planche est sèche et finie des deux côtés.',hollandais:'Tout repose sur la piste : un contreplaqué droit, rangé à plat ou debout, jamais appuyé en biais.',curling:'Choisir un contreplaqué bien plat et le vernir sur les deux faces pour qu\\'il le reste.',toupiquille:'Le fond en contreplaqué reste plat. Quilles bien sèches, sinon leur pied se déforme.',bagatelle:'Le contreplaqué ne fend pas sous les clous, contrairement au bois massif.',labyrinthe:'Un fond voilé fait dévier la bille : contreplaqué et caisse bien d\\'équerre.',peche:'Peu sensible. Fil des poissons dans la longueur pour que la queue ne casse pas.',piste:'Ébaucher, laisser reposer quelques semaines, puis finir : le fond doit rester plat.',carrees:'Gros carrelets : bien secs à cœur, sinon les cubes fendent en bout.',sacs:'Range au sec : même verni, le contreplaqué gonfle si l\\'eau entre par les chants.'""".replace("Range au sec","À ranger au sec"))
ajoute('CHA',"""serpents:(v,c)=>[['Côté du plateau',v.D,['marge',15],['10 cases',v.D-30],['marge',15]]],
renard:(v,c)=>[['Côté du plateau',v.D,['marge',35],['6 écarts',v.D-70],['marge',35]]],
hollandais:(v,c)=>[['Largeur',v.l,['bord',15],['traverse',c('Traverse à portes','Longueur')],['bord',15]],['Traverse',v.l-30,['4 portes',4*(v.p+12)],['5 montants',v.l-30-4*(v.p+12)]],['Du bout à l\\'axe de la traverse',252.5,['bout',15],['séparation',c('Séparation','Longueur')],['demi-traverse',7.5]]],
curling:(v,c)=>[['Largeur',v.l,['bord',15],['bout',c('Bout','Longueur')],['bord',15]],['Hauteur',v.H+12,['piste',12],['bord',v.H]]],
toupiquille:(v,c)=>[['Largeur',v.l,['bord',15],['bout',c('Bout','Longueur')],['bord',15]],['Hauteur',v.H+9,['fond',9],['bord',v.H]]],
bagatelle:(v,c)=>[['Largeur',v.l,['bord',15],['couloir',22],['tasseau',10],['aire de jeu',v.l-62],['bord',15]],['Hauteur',v.H+12,['fond',12],['bord',v.H]]],
labyrinthe:(v,c)=>[['Côté de la caisse',v.D,['bord',12],['fond',c('Fond','Longueur')],['bord',12]],['Hauteur',v.h,['vide dessous',18],['fond',v.H],['cloison',12],['reste',v.h-30-v.H]]],
peche:(v,c)=>[['Largeur du bassin',v.l,['côté',12],['petit côté',c('Petit côté','Longueur')],['côté',12]]],
piste:(v,c)=>[['Hauteur de la piste',v.H,['fond',10],['creux',v.H-10]],['Hauteur du gobelet',v.g,['fond',9],['creux',v.g-9]]],
sacs:(v,c)=>[['Largeur',v.l,['côté',20],['traverse',c('Traverse','Longueur')],['côté',20]],['Épaisseur du plateau',v.b+12,['cadre',v.b],['panneau',12]]]""")
i=h.index("const FORCE={");x="""Object.assign(X,{serpents:['Jeux','facile','Remplacer les serpents par des toboggans, ou écrire une petite épreuve sur dix cases.',1],
chinoises:['Jeux','moyen','Remplacer les pions par des billes de verre et creuser les cases à la fraise à boule.',1],
renard:['Jeux','facile','Découper de vraies silhouettes de poules, ou jouer avec dix-sept poules quand les enfants sont plus grands.',1],
hollandais:['Jeux','moyen','L\\'allonger à 1500 mm pour les adultes, ou le faire en deux moitiés à charnières.',1],
curling:['Jeux','moyen','Peindre une cible à chaque bout pour jouer sans déplacer la piste.',1],
toupiquille:['Jeux','moyen','Ajouter une cloison percée d\\'une porte : la toupie doit passer dans la seconde pièce.',1],
bagatelle:['Jeux','moyen','Ajouter une clochette au milieu, ou peindre un décor de fête foraine.',1],
labyrinthe:['Jeux','moyen','Faire plusieurs fonds de difficulté différente, posés sur des tasseaux.',1],
peche:['Jeux','facile','Ajouter une botte et une vieille boîte à zéro point, ou peindre le bassin en bleu.',1],
piste:['Jeux','moyen','Tourner un couvercle qui range les dés, ou garnir le bord de cuir.'],
carrees:['Jeux','facile','Tourner une petite caisse à poignée pour les ranger, ou graver les prénoms.',1],
sacs:['Jeux','facile','En faire deux, face à face, pour jouer en équipes sans aller chercher les sacs.',1]});
"""
h=h[:i]+x+h[i:]
R("tangram:[.95,.2]}","tangram:[.95,.2],serpents:[.75,.3],chinoises:[.65,.35],renard:[.6,.35],hollandais:[.6,.6],curling:[.6,.6],toupiquille:[.55,.4],bagatelle:[.75,-.5],labyrinthe:[.75,.3],peche:[.55,.35],piste:[.6,.35],carrees:[.45,.4],sacs:[.35,-.7]}")
n=h.count('96 projets');assert n>=2;h=h.replace('96 projets','108 projets')
open('../index.html','w',encoding='utf8').write(h);print('108 projets',len(h),n)
