# Douze projets pour les machines de l'atelier : 60 en tout
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
R("\n];\n// Thème, niveau",open('plus4.js',encoding='utf8').read().rstrip()+"\n];\n// Thème, niveau")
def ajoute(nom,corps):  # complète un tableau par projet juste après sa déclaration
    global h
    i=h.index("\nconst "+nom+"={")+1;j=h.index("};\n",i)+3;h=h[:j]+"Object.assign("+nom+",{"+corps+"});\n"+h[j:]
R("const LIEU={i:","const SOL2={servante:'a',poussoir:'a'};\nconst LIEU={i:");R("caisse:'a'};","caisse:'a',...SOL2};")
ajoute('F',"""bouchon:'Bouchon inox ou liège avec tige, colle époxy, cire.',noel:'Petit piton à visser, ficelle, colle, vernis en bombe.',blocs:'Cire en option, un sac en toile.',solitaire:'32 billes de verre, mèche Forstner, feutre adhésif.',boutons:'Six vis à métaux avec inserts, ou vis à bois Ø 4, vernis.',essuie:'Colle à bois, trois patins antidérapants, vernis.',basse:'Seize tourillons Ø 10, colle à bois, taquets de plateau, vernis ou huile dure.',coffre:'Charnière piano, deux compas freinés, vis 4 × 45, colle, finition EN 71-3.',tournant:'Roulement plat de 110 mm, vis courtes, patins de liège, huile alimentaire.',verres:'Liège de 3 mm, ruban double face, colle à bois, vernis.',servante:'Deux axes en acier Ø 10, rondelles, quatre boulons Ø 8, vis 5 × 60.',poussoir:'Peinture vive, un crochet.'""")
ajoute('SEC',"""bouchon:'Bois très sec : une tête qui rétrécit se décolle ou fend autour de la tige.',noel:'Bois sec pour les trois pièces, sinon la calotte prend du jeu près du chauffage.',blocs:'Tous les blocs viennent du même lot sec : un bloc qui gonfle se coince.',solitaire:'Un disque large se voile. L\\'ébaucher, le laisser deux semaines à plat, puis le finir.',boutons:'Peu sensible. Un bois sec suffit.',essuie:'Socle : cœur vers le haut, pour qu\\'il porte sur son bord. Tenon bien sec avant collage.',basse:'Le plateau bouge en largeur de plusieurs millimètres : jamais collé ni vissé sans jeu sur la ceinture.',coffre:'Tous les panneaux ont le fil à l\\'horizontale et bougent ensemble. Le fond reste libre.',tournant:'Alterner le sens des cernes dans le panneau. Un plateau voilé frotte sur la table.',verres:'Disques minces : les garder empilés sous un poids entre deux séances.',servante:'Un rouleau humide devient ovale et fait sauter la planche. Prendre un carrelet bien sec.',poussoir:'Le contreplaqué ne bouge pas : c\\'est le meilleur choix ici.'""")
ajoute('CHA',"""noel:(v,c)=>[['Longueur hors tout',v.H+c('Boule','H')+10,['pointe sans tenon',c('Pointe','H')-10],['boule',c('Boule','H')],['calotte visible',c('Calotte','H')-6]],['Boule',c('Boule','H'),['fond',12],['creux',c('Boule','H')-12]]],
blocs:(v,c)=>[['Longueur d\\'un bloc',c('Bloc','Longueur'),['3 largeurs',3*c('Bloc','Largeur')]],['Hauteur de la tour',18*v.H,['18 étages',18*c('Bloc','Épaisseur')]]],
solitaire:(v,c)=>[['Grille, d\\'un bord à l\\'autre',7*v.b+60,['demi-bille',v.b/2],['6 entraxes de '+(v.b+10),6*(v.b+10)],['demi-bille',v.b/2]]],
essuie:(v,c)=>[['Hauteur',v.H,['socle',c('Socle','H')],['colonne sans tenon',c('Colonne','H')-18]],['Perçage du socle',19,['tenon',18],['jeu au fond',1]]],
basse:(v,c)=>[['Hauteur',v.H,['pied',c('Pied','Longueur')],['plateau',c('Plateau','Épaisseur')]],['Longueur',c('Plateau','Longueur'),['débord',v.d],['pied',v.p],['ceinture',c('Ceinture longue','Longueur')],['pied',v.p],['débord',v.d]],['Largeur',c('Plateau','Largeur'),['débord',v.d],['pied',v.p],['ceinture',c('Ceinture courte','Longueur')],['pied',v.p],['débord',v.d]]],
coffre:(v,c)=>[['Hauteur',v.H,['patin',c('Patin','Largeur')],['face',c('Face','Largeur')],['couvercle',c('Couvercle','Épaisseur')]],['Profondeur',v.E,['face',c('Face','Épaisseur')],['bout',Math.max(c('Bout','Longueur'),c('Bout','Largeur'))===v.E-2*v.e?c('Bout','Longueur'):c('Bout','Largeur')],['face',c('Face','Épaisseur')]],['Fond',v.D-2*v.e,['jeu',2],['fond',c('Fond','Longueur')],['jeu',2]]],
tournant:(v,c)=>[['Hauteur',v.s+v.r+v.H,['socle',c('Socle','H')],['roulement',v.r],['plateau',c('Plateau','H')]]],
verres:(v,c)=>[['Hauteur de la tige',c('Tige','H'),['dans le support',8],['6 disques',6*c('Disque','H')],['dépasse',12]],['Disque',c('Disque','H'),['fond',v.H-v.c],['logement',v.c]]],
servante:(v,c)=>[['Hauteur du rouleau',v.H,['axe depuis le bas',v.H-v.r/2],['demi-rouleau',v.r/2]],['Entre les montants',c('Traverse','Longueur'),['jeu',2],['rouleau',c('Rouleau','H')],['jeu',2]],['Largeur hors tout',v.D+4+4*v.e,['semelle et montant',2*v.e],['traverse',c('Traverse','Longueur')],['montant et semelle',2*v.e]]]""")
i=h.index("const FORCE={");x="""Object.assign(X,{bouchon:['Cuisine','facile','Coller une lamelle contrastée dans le carrelet, ou tourner une tête en forme de grappe, de quille ou de champignon.'],
noel:['Maison','moyen','Faire la pointe et la calotte dans un bois foncé, percer la boule de petites fenêtres, ou tourner une série de trois tailles.'],
blocs:['Jeux','facile','Passer les blocs à 50 mm pour une tour géante au jardin, ou graver un gage sur chacun.',1],
solitaire:['Jeux','moyen','Creuser une gorge autour de la croix pour ranger les billes prises, ou tourner les pions soi-même.'],
boutons:['Maison','facile','Les faire en forme d\\'olive ou de champignon, ou incruster une pastille de bois contrasté sur le dessus.'],
essuie:['Cuisine','facile','Coller un disque foncé dans le socle, ou le raccourcir pour un support de rouleaux de ficelle à l\\'atelier.'],
basse:['Maison','exigeant','Ajouter une tablette entre les pieds, chanfreiner le dessous du plateau pour l\\'alléger, ou tourner des pieds ronds.',1],
coffre:['Maison','moyen','Ajouter un coussin, découper des poignées dans les bouts, ou graver le prénom sur la face.',1],
tournant:['Cuisine','moyen','Laisser un petit rebord pour retenir les verres, ou coller des lames de deux essences.'],
verres:['Cuisine','facile','Alterner deux essences, remplacer le liège par du feutre, ou garder l\\'écorce sur le bord.'],
servante:['Atelier','moyen','Rendre les montants coulissants avec deux boulons, pour servir à plusieurs machines.',1],
poussoir:['Atelier','facile','Le faire dans une chute de contreplaqué, avec un talon vissé qui se remplace.',1]});
"""
h=h[:i]+x+h[i:]
R("puits:[.3,.4]}","puits:[.3,.4],bouchon:[.25,.4],noel:[.15,.4],blocs:[.3,.6],solitaire:[.7,.35],boutons:[.2,.45],essuie:[.25,.4],basse:[.32,.55],coffre:[.3,.55],tournant:[.4,.4],verres:[.45,.4],servante:[.25,.6],poussoir:[.25,.4]}")
R("DIV={horloge:","DIV={verres:[3,'Les trois tiges du support'],horloge:")
R("if(b.d)return b.d<=250&&b.ep<=100?","if(b.d&&b.ep<=20)return'disque martyr vissé sur le plateau de 82 mm, la pièce collée dessus au ruban double face, contre-pointe en appui';if(b.d)return b.d<=250&&b.ep<=100?")
n=h.count('48 projets');assert n>=2;h=h.replace('48 projets','60 projets')
open('../index.html','w',encoding='utf8').write(h);print('60 projets',len(h),n)
