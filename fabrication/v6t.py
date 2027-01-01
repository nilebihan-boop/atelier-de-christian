# Douze projets de plus, dont beaucoup de tournage : 132 projets
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
R("\n];\n// Thème, niveau",open('plus10.js',encoding='utf8').read().rstrip()+"\n];\n// Thème, niveau")
def ajoute(nom,corps):
    global h
    i=h.index("\nconst "+nom+"={")+1;j=h.index("};\n",i)+3;h=h[:j]+"Object.assign("+nom+",{"+corps+"});\n"+h[j:]
ajoute('F',"""tirelire:'Colle, cire ou vernis.',bagues:'Colle, huile dure ou cire.',chaise:'Colle, six vis de 4 × 40, huile dure ou vernis.',pain:'Colle, vis inox de 4 × 40, huile pour contact alimentaire.',couteaux:'Colle, quatre vis, quatre patins antidérapants, huile dure.',oiseaux:'Colle D4, huile de lin naturelle, trois piquets.',ailes:'Tige filetée de 8 mm, écrous, rondelles, colle D4, frein-filet, peinture d\\'extérieur.',cordeau:'Dix mètres de cordeau de maçon, huile de lin.',traineau:'Contreplaqué de 12 mm, colle, vis à tête fraisée, cire pour les languettes.',boulier:'Cinq tourillons de Ø 8 si on ne les tourne pas, colle, quatre vis, finition EN 71-3.',xylo:'Deux tourillons de Ø 8, bande de feutre, seize clous fins, quatre vis, accordeur sur téléphone.',gigognes:'Peinture et vernis conformes EN 71-3, papier fin.'""")
ajoute('SEC',"""tirelire:'Bois sec, sinon le corps devient ovale et le couvercle se décolle. Fils alignés au collage.',bagues:'Peu sensible : petites pièces.',chaise:'Pieds et traverses de même humidité. L\\'assise bouge en largeur : trous de vis ovales, jamais de colle.',pain:'Les panneaux larges bougent : fond sans colle, tasseaux vissés dans des trous ovales.',couteaux:'Plaques bien sèches et de même humidité, fils tous dans la hauteur, sinon le bloc s\\'ouvre.',oiseaux:'Dehors et mouillé, le bois travaille beaucoup : lames étroites, colle D4. Une petite fente peut apparaître.',ailes:'Pales fines au fil droit, prises dans une planche sèche, sinon elles vrillent.',cordeau:'Une branche de troène doit sécher un à deux ans, bouts cirés, avant d\\'être tournée.',traineau:'Languettes et butées dans un bois très sec et stable : la précision en dépend. Le ranger à plat.',boulier:'Bois sec pour que les boules gardent leur trou rond.',xylo:'Le plus sec possible, autour de 8 % : un bois humide sonne sourd et se désaccorde en séchant.',gigognes:'Indispensable : bois très sec, ébauché puis laissé au repos une semaine avant d\\'ajuster les joints.'""")
ajoute('CHA',"""tirelire:(v,c)=>[['Hauteur totale',v.H+20,['corps',v.H],['couvercle visible',20]]],
chaise:(v,c)=>[['Hauteur de l\\'assise',v.H,['pied avant',v.H-v.e],['assise',v.e]],['Largeur',v.D,['pied',v.c],['entre les pieds',v.D-2*v.c],['pied',v.c]],['Ceinture avant',v.D-2*v.c+26,['tenon',13],['entre les pieds',v.D-2*v.c],['tenon',13]]],
pain:(v,c)=>[['Longueur',v.D,['côté',v.e],['fond',c('Fond','Longueur')],['côté',v.e]],['Profondeur',v.E,['côté',v.e],['petit côté',v.E-2*v.e],['côté',v.e]]],
couteaux:(v,c)=>[['Épaisseur du bloc',(v.n+1)*v.e,['plaques rainurées',v.n*v.e],['fermeture',v.e]]],
oiseaux:(v,c)=>[['Hauteur totale',v.H,['pied',40],['colonne visible',v.H-40-v.e],['vasque',v.e]],['Longueur de la colonne',c('Colonne','H'),['tenon bas',25],['visible',v.H-40-v.e],['tenon haut',15]]],
traineau:(v,c)=>[['Hauteur totale',v.k+12+v.H,['languette',v.k],['plateau',12],['butée',v.H]]],
boulier:(v,c)=>[['Largeur',v.D,['montant',18],['traverse',c('Traverse','Longueur')],['montant',18]],['Hauteur du cadre',v.H,['traverse',18],['entre les traverses',v.H-36],['traverse',18]]]""")
i=h.index("const FORCE={");x="""Object.assign(X,{tirelire:['Maison','moyen','Graver le prénom au pyrograveur, ou la faire en forme de champignon.'],
bagues:['Maison','facile','Faire le cône en troène et la coupelle en noyer, ou en poser trois sur un plateau.'],
chaise:['Maison','exigeant','En faire deux, avec la table de pique-nique enfant coupée à la même hauteur.',1],
pain:['Cuisine','moyen','Graver « Pain » sur la façade, ou ajouter une cloison pour les brioches.',1],
couteaux:['Cuisine','moyen','Alterner deux bois d\\'une plaque à l\\'autre, ou ajouter un trou pour le fusil.',1],
oiseaux:['Jardin','exigeant','Raccourcir la colonne pour les hérissons et les merles, qui boivent près du sol.'],
ailes:['Jardin','moyen','Peindre chaque pale d\\'une couleur, ou découper la queue en forme de coq.',1],
cordeau:['Jardin','facile','Graduer un piquet tous les centimètres pour mesurer la profondeur des semis.'],
traineau:['Atelier','moyen','Ajouter une butée coulissante pour couper des pièces toutes de la même longueur.',1],
boulier:['Jouets','moyen','Teinter une rangée sur deux, ou faire dix rangées pour aller jusqu\\'à cent.',1],
xylo:['Jouets','exigeant','Pyrograver le nom des notes, ou peindre un point de couleur sur chaque lame.',1],
gigognes:['Jouets','exigeant','Les peindre aux visages de la famille, ou ajouter une quatrième poupée plus grande.']});
"""
h=h[:i]+x+h[i:]
R("toise:[.1,.45]}","toise:[.1,.45],tirelire:[.55,.4],bagues:[.35,.4],chaise:[.3,.6],pain:[.35,.5],couteaux:[.35,.7],oiseaux:[.4,.4],ailes:[.15,.75],cordeau:[.15,.3],traineau:[.55,.6],boulier:[.15,.4],xylo:[.7,.35],gigognes:[.35,.2]}")
R("forets:'a'}","forets:'a',oiseaux:'e',ailes:'e',cordeau:'e',traineau:'a'}")
R("const CTP={","const CTP={traineau:{Plateau:1},")
R("'sel','spatules'];","'sel','spatules','pain'];")
n=h.count('120 projets');assert n>=2;h=h.replace('120 projets','132 projets')
open('../index.html','w',encoding='utf8').write(h);print('132 projets',len(h),n)
