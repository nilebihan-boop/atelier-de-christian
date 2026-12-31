# Douze jouets et le thème « Jouets » : 84 projets
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
R("\nconst P=[\n","""
const forme=(p,D,H)=>{const q=lis(p),x=q.map(a=>a[0]),y=q.map(a=>a[1]),a=Math.min(...x),b=Math.max(...x),c=Math.min(...y),d=Math.max(...y);return q.map(k=>[((k[0]-a)/(b-a)-.5)*D,(k[1]-c)/(d-c)*H])};
const roue=(n,q,D,e,t,pos,o={})=>tr(n,q,o.moyeu?[[0,D/2-2,1],[2,D/2,1,'Roulement'],[e-2,D/2,1],[e,D/2-2,1]]:[[0,D/2-1.5,1],[1.5,D/2,1,'Roulement'],[e-1.5,D/2,1],[e,D/2-1.5,1]],pos,{inn:[[0,t/2],[e,t/2]],trav:1,lab:[[e/2,t/2,`trou Ø ${t}`]],...o});
const axe=(q,d,L,pos)=>tr('Essieu',q,[[0,d/2,1,'Essieu'],[L,d/2,1]],pos);
const P=[
""")
R("\n];\n// Thème, niveau",open('plus6.js',encoding='utf8').read().rstrip()+"\n];\n// Thème, niveau")
for k in('toupie','camion','train','cheval','yoyo','bilboquet'): R(k+":['Jeux'",k+":['Jouets'")
def ajoute(nom,corps):
    global h
    i=h.index("\nconst "+nom+"={")+1;j=h.index("};\n",i)+3;h=h[:j]+"Object.assign("+nom+",{"+corps+"});\n"+h[j:]
ajoute('F',"""avion:'Colle D3, finition EN 71-3.',voiture:'Colle D3, peinture et finition EN 71-3.',tracteur:'Colle D3, finition EN 71-3.',canard:'Ficelle de coton, 22 cm au plus, colle D3, finition EN 71-3.',bateau:'Colle D4, finition EN 71-3 qui résiste à l\\'eau, rondelle inox en option.',pyramide:'Colle D3, colorant alimentaire, finition EN 71-3.',construction:'Un sac en toile, huile EN 71-3 en option.',animaux:'Pyrograveur, finition EN 71-3.',marteler:'Tourillons ou vis avec bouchons, colle D3, huile.',poupee:'Tourillons Ø 8, vis 3 × 20, colle à bois, tissu et mousse, finition EN 71-3.',dominos:'Mèche Forstner, peinture et finition EN 71-3, un sac en toile.',maison:'Colle à bois, pointes fines, contreplaqué de 6 mm, peinture EN 71-3.'""")
ajoute('SEC',"""avion:'Peu sensible. Un bois sec garde l\\'aile et le fuselage bien collés.',voiture:'Bloc épais : mesurer l\\'humidité au centre, sur un bout fraîchement coupé.',tracteur:'Bloc épais : coller deux planches sèches plutôt qu\\'un gros bloc encore humide.',canard:'Le bloc peut fendre par les bouts s\\'il est humide. Le prendre bien sec.',bateau:'Il sera mouillé puis séché : bois sec au départ et finition sur toutes les faces.',pyramide:'Un anneau humide devient ovale et se coince sur la tige. Les 5 mm de jeu aident aussi.',construction:'Tout le bois du même lot : les pièces doivent garder la même taille.',animaux:'Peu sensible. Une planche voilée ferait danser les pattes.',marteler:'Chevilles et table du même lot, bien sec : sinon elles se bloquent ou tombent.',poupee:'Peu sensible. Tête et pied : cernes alternés entre les lames.',dominos:'Lames bien sèches : un domino voilé ne s\\'empile plus.',maison:'Les grands panneaux minces se voilent : le contreplaqué est ici le plus sûr.'""")
ajoute('CHA',"""avion:(v,c)=>[['Essieu',c('Essieu','H'),['roue',14],['jeu',1],['support',v.e],['jeu',1],['roue',14]]],
voiture:(v,c)=>[['Essieu',c('Essieu','H'),['roue',c('Roue','H')],['jeu',1],['caisse',v.w],['jeu',1],['roue',c('Roue','H')]]],
tracteur:(v,c)=>[['Essieu arrière',c('Essieu arrière','H'),['roue',c('Grande roue','H')],['jeu',1],['corps',v.w],['jeu',1],['roue',c('Grande roue','H')]],['Essieu avant',c('Essieu avant','H'),['roue',c('Petite roue','H')],['jeu',1],['corps',v.w],['jeu',1],['roue',c('Petite roue','H')]]],
canard:(v,c)=>[['Essieu',c('Essieu','H'),['roue',c('Roue','H')],['jeu',1],['corps',v.e],['jeu',1],['roue',c('Roue','H')]]],
bateau:(v,c)=>[['Hauteur du toit',v.H+v.c+8,['coque',c('Coque','Épaisseur')],['cabine',v.c],['toit',c('Toit','Épaisseur')]]],
pyramide:(v,c)=>[['Hauteur',v.b+5*v.H+34,['socle',c('Socle','H')],['5 anneaux',5*c('Anneau 1','H')],['chapeau',c('Chapeau','H')]],['Tige',c('Tige','H'),['dans le socle',14],['5 anneaux',5*v.H],['dans le chapeau',20]]],
construction:(v,c)=>[['Longueur d\\'une arche',4*v.D,['4 cubes',4*c('Cube','Largeur')]],['Longueur d\\'une brique',2*v.D,['2 cubes',2*c('Cube','Largeur')]]],
marteler:(v,c)=>[['Longueur',v.D,['bout',20],['table',c('Table','Longueur')],['bout',20]],['Longueur d\\'une cheville',c('Cheville','H'),['table',v.e],['dépasse',44]]],
poupee:(v,c)=>[['Longueur',v.D,['tête',c('Tête','Épaisseur')],['côté',c('Côté','Longueur')],['pied',c('Pied','Épaisseur')]]],
maison:(v,c)=>[['Largeur',v.D,['côté',v.e],['plancher',v.D-2*v.e],['côté',v.e]]]""")
i=h.index("const FORCE={");x="""Object.assign(X,{avion:['Jouets','moyen','Le faire en biplan avec quatre petits montants, ou lui ajouter un pilote tourné.',1],
voiture:['Jouets','moyen','Changer le profil pour un camion de pompiers ou une coccinelle, ou en faire deux pour la course.',1],
tracteur:['Jouets','moyen','Fabriquer la remorque, la charrue ou la botteleuse : l\\'attelage est déjà prévu.',1],
canard:['Jouets','moyen','Garder les roues et changer la bête : chien, escargot, éléphant ou crocodile.',1],
bateau:['Jouets','moyen','Tailler une barge à remorquer, ou remplacer la cabine par un mât pour un voilier.',1],
pyramide:['Jouets','facile','Tourner les anneaux dans cinq bois différents, ou terminer par une tête de clown.'],
construction:['Jouets','facile','Doubler les cubes, ajouter des planchettes de 5 modules, ou fabriquer le chariot de rangement.',1],
animaux:['Jouets','facile','Continuer avec les animaux de la ferme, ou les découper en puzzle de quatre morceaux.',1],
marteler:['Jouets','moyen','Teinter chaque cheville d\\'une couleur, ou faire des chevilles carrées et des trous carrés.',1],
poupee:['Jouets','moyen','Poser des patins courbes pour en faire un berceau, ou superposer deux lits.',1],
dominos:['Jeux','facile','Remplacer les points par des animaux pyrogravés pour les plus petits.',1],
maison:['Jouets','exigeant','Ajouter un escalier et des meubles dans les chutes, ou en faire un garage ou une ferme.',1]});
"""
h=h[:i]+x+h[i:]
R("trusquin:[.35,.5]}","trusquin:[.35,.5],avion:[.45,-.6],voiture:[.38,-.6],tracteur:[.32,-.6],canard:[.25,-.45],bateau:[.42,-.6],pyramide:[.3,.4],construction:[.25,.45],animaux:[.22,.35],marteler:[.42,.55],poupee:[.42,.6],dominos:[.6,.35],maison:[.2,.5]}")
n=h.count('72 projets');assert n>=2;h=h.replace('72 projets','84 projets')
open('../index.html','w',encoding='utf8').write(h);print('84 projets',len(h),n)
