# Douze projets pour le jardin, la cuisine, la maison et l'atelier : 120 projets
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
R("\n];\n// Thème, niveau",open('plus9.js',encoding='utf8').read().rstrip()+"\n];\n// Thème, niveau")
def ajoute(nom,corps):
    global h
    i=h.index("\nconst "+nom+"={")+1;j=h.index("};\n",i)+3;h=h[:j]+"Object.assign("+nom+",{"+corps+"});\n"+h[j:]
ajoute('F',"""obelisque:'Vis inox de 4 × 40, colle D4, quatre piquets de fer.',potager:'Vis inox de 6 × 60, carton brun, terre et compost.',brouette:'Colle D4, vis inox, deux boulons M6, rondelles, lasure ou huile conforme EN 71-3.',piquenique:'Huit boulons M8 inox de 90 mm, vis inox de 5 × 50, lasure ou huile.',compas:'Deux inserts laiton M6, tige filetée M6, une pointe d\\'acier de 5 mm, un crayon.',forets:'Colle à bois, huile.',sel:'Vis inox à tête ronde de 4 × 30, rondelle inox, huile alimentaire.',spatules:'Huile pour contact alimentaire.',croisillon:'Colle à bois, huile dure.',epices:'Tourillons de 6 mm, colle, pointes fines, deux vis et chevilles.',chevet:'Contreplaqué de 6 mm pour le fond du tiroir, colle, vis, taquets de plateau, huile dure ou vernis.',toise:'Colle, vernis mat, deux vis et chevilles, feutre fin permanent.'""")
ajoute('SEC',"""obelisque:'Dehors, le bois bouge sans gêne : les vis laissent un peu de jeu. Fil bien droit pour les montants.',potager:'Un bois ressuyé suffit. Les lames gonflent avec la terre humide : laisser 2 ou 3 mm entre elles.',brouette:'Bois sec pour la roue et la caisse. Fils croisés pour la roue, sinon elle devient ovale.',piquenique:'Laisser 6 mm entre les lames : l\\'eau s\\'écoule et le bois peut gonfler.',compas:'Règle prise dans un bois très sec, au fil droit : si elle se tord, le tracé est faux.',forets:'Peu sensible. Coller des pièces de même humidité.',sel:'Bois très sec, sinon le corps devient ovale et le couvercle ne joint plus. Ébaucher, attendre, finir.',spatules:'Peu sensible. Un bois bien sec se fend moins à la vaisselle.',croisillon:'Bois très sec : une barrette qui sèche après coup prend du jeu dans son entaille.',epices:'Peu sensible : pièces étroites.',chevet:'Le plateau bouge en largeur : ne jamais le coller sur la ceinture. Tiroir ajusté par temps humide de préférence.',toise:'Planche étroite, peu sensible en longueur : les graduations restent justes.'""")
ajoute('CHA',"""obelisque:(v,c)=>[['Hauteur totale',v.H+22+v.t,['montants',v.H],['chapeau',22],['pinacle',v.t]]],
potager:(v,c)=>[['Côté',v.D,['lame',v.e],['lame courte',c('Lame courte','Longueur')],['lame',v.e]],['Hauteur sans les lattes',v.H,['lame du bas',v.H/2],['lame du haut',v.H/2]]],
brouette:(v,c)=>[['Largeur de la caisse',v.w+64,['brancard',32],['écart',v.w],['brancard',32]],['Longueur de l\\'axe',c('Axe','H'),['dépasse',13],['brancard',32],['écart',v.w],['brancard',32],['dépasse',13]]],
piquenique:(v,c)=>[['Hauteur de la table',v.H,['pied',v.H-v.e],['plateau',v.e]],['Hauteur du banc',v.a,['sous la traverse',v.a-v.e-80],['traverse',80],['lame',v.e]]],
compas:(v,c)=>[['Hauteur du curseur',v.H,['sous la mortaise',v.H-14.3-v.l],['mortaise',v.l+.6],['dessus',13.7]]],
forets:(v,c)=>[['Profondeur',3*v.p,['rang 1',v.p],['rang 2',v.p],['rang 3',v.p]],['Hauteur du rang 3',v.H+v.h+2*v.m,['socle',v.H],['rang',v.h+2*v.m]]],
sel:(v,c)=>[['Hauteur',v.H+v.c,['fond',v.f],['creux',v.H-v.f],['couvercle',v.c]]],
epices:(v,c)=>[['Largeur',v.D,['côté',v.e],['tablette',c('Tablette','Longueur')],['côté',v.e]]],
chevet:(v,c)=>[['Hauteur',v.H,['pied',v.H-v.e],['plateau',v.e]],['Ceinture arrière',v.D-2*v.c,['tenon',20],['entre les pieds',v.D-40-2*v.c],['tenon',20]],['Ceinture avant',v.h,['traverse',18],['ouverture',v.h-36],['traverse',18]]]""")
i=h.index("const FORCE={");x="""Object.assign(X,{obelisque:['Jardin','moyen','Le faire à 1300 mm pour un grand pot, ou remplacer les lattes par des tiges de noisetier.',1],
potager:['Jardin','facile','Le monter à 400 mm pour jardiner sans trop se baisser, ou peindre un prénom sur chaque case.',1],
brouette:['Jardin','moyen','Ajouter des ridelles à lattes, ou graver le prénom sur le côté.',1],
piquenique:['Jardin','moyen','Remplacer une lame du plateau par un bac à craies, ou percer un trou pour un petit parasol.',1],
compas:['Atelier','facile','Faire une seconde règle plus longue : les mêmes curseurs servent.',1],
forets:['Atelier','facile','Ajouter un rang pour les fraises de la défonceuse, ou une poignée pour l\\'emporter.',1],
sel:['Cuisine','moyen','La faire en olivier, ou en plus grand pour le sucre.'],
spatules:['Cuisine','facile','Ajouter une pince à toasts, ou graver un prénom au pyrograveur sur le manche.',1],
croisillon:['Cuisine','facile','Le faire rectangulaire pour les plats à gratin : il suffit de deux longueurs de barrettes.',1],
epices:['Cuisine','facile','Ajouter une barre en bas pour les torchons, ou un petit tiroir.',1],
chevet:['Maison','exigeant','La faire par paire, avec une tablette basse entre les pieds.',1],
toise:['Maison','facile','Découper le haut en tête de girafe, ou coller une photo à chaque anniversaire.',1]});
"""
h=h[:i]+x+h[i:]
R("sacs:[.35,-.7]}","sacs:[.35,-.7],obelisque:[.2,.5],potager:[.55,.5],brouette:[.35,.6],piquenique:[.35,.55],compas:[.3,.4],forets:[.45,.4],sel:[.5,.4],spatules:[.9,.3],croisillon:[.6,.5],epices:[.15,.45],chevet:[.3,.5],toise:[.1,.45]}")
R("composteur:'e'}","composteur:'e',obelisque:'e',potager:'e',brouette:'e',piquenique:'e',compas:'a',forets:'a'}")
R("const CTP={","const CTP={chevet:{'Fond du tiroir':1},")
R("'service','rouleau'];","'service','rouleau','sel','spatules'];")
n=h.count('108 projets');assert n>=2;h=h.replace('108 projets','120 projets')
open('../index.html','w',encoding='utf8').write(h);print('120 projets',len(h),n)
