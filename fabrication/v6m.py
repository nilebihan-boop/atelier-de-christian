# Douze projets de plus : 72 en tout
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
R("\n];\n// Thème, niveau",open('plus5.js',encoding='utf8').read().rstrip()+"\n];\n// Thème, niveau")
def ajoute(nom,corps):
    global h
    i=h.index("\nconst "+nom+"={")+1;j=h.index("};\n",i)+3;h=h[:j]+"Object.assign("+nom+",{"+corps+"});\n"+h[j:]
R("poussoir:'a'};\nconst LIEU","poussoir:'a',treteau:'a',trusquin:'a',plantoir:'a',composteur:'e'};\nconst LIEU")
ajoute('F',"""serviette:'Huile pour contact alimentaire ou cire dure.',coupe:'Tampon de mousse, cire ou huile dure.',miroir:'Miroir rond, colle neutre pour miroirs, attache murale, chutes pour le disque martyr.',perroquet:'Colle à bois, mèches Ø 25 et 15, quatre patins, huile dure ou vernis.',finlandaises:'Peinture ou pyrograveur, huile d\\'extérieur, un sac en toile.',morpion:'Fraise droite de 4 mm, finition EN 71-3.',anneaux:'Deux mètres de corde de 10 mm, tuyau souple, colle, lasure.',plantoir:'Huile de lin.',composteur:'Vis inox 5 × 50, six boulons à papillon, grillage fin.',buches:'Vis 4 × 35, colle à bois, tourillon de 6 mm, huile.',treteau:'Vis 5 × 50 et 5 × 80, colle à bois.',trusquin:'Pointe d\\'acier de 2 mm, huile de lin, cire.'""")
ajoute('SEC',"""serviette:'Bois bien sec : un anneau humide devient ovale en quelques jours.',coupe:'La coupe est mince et se déforme si le bois est humide. La finir en une seule séance.',miroir:'Laisser 1 mm de jeu autour du miroir : le cadre rétrécit en hiver et pourrait le casser.',perroquet:'Tenons très secs et tronçons du même lot, sinon les joints s\\'ouvrent.',finlandaises:'Bois sec, puis huile sur les bouts : les quilles passent leurs étés dans l\\'herbe.',morpion:'Planche large : cœur vers le haut et finition sur les deux faces.',anneaux:'Garder du jeu aux tenons : ils gonflent si le jeu reste dehors.',plantoir:'Peu sensible, mais un bois fendu casserait à la pointe.',composteur:'Un bois ressuyé suffit : il sera toujours humide. Avant-trous partout pour éviter les fentes.',buches:'Près du poêle, l\\'air est très sec : prendre un bois à 8 %.',treteau:'Peu sensible. Un bois vrillé fait un tréteau qui danse : choisir des planches droites.',trusquin:'Tige très sèche, sinon elle se coince ou prend du jeu.'""")
ajoute('CHA',"""coupe:(v,c)=>[['Hauteur',v.H,['pied, tige et fond',v.H-v.c],['creux',v.c]]],
miroir:(v,c)=>[['Épaisseur du cadre',c('Cadre','H'),['logement',v.f],['bois devant',v.H-v.f]],['Largeur de l\\'anneau au dos',(v.D-v.m-2)/2,['plein',(v.D-v.m-2)/2]]],
perroquet:(v,c)=>[['Hauteur',v.H,['pied',v.h],['3 tronçons sans tenon',3*(c('Tronçon','H')-40)],['tronçon du haut sans tenon',c('Tronçon du haut','H')-40]],['Trou de tronçon',42,['tenon',40],['jeu au fond',2]]],
morpion:(v,c)=>[['Côté du plateau',c('Plateau','Longueur'),['bord',10],['3 cases',v.D-20],['bord',10]]],
anneaux:(v,c)=>[['Poteau',c('Poteau','H'),['tenon',20],['partie visible',v.h]],['Plateau',c('Plateau','Longueur'),['bord',60],['entraxe',v.D/2-60],['entraxe',v.D/2-60],['bord',60]]],
composteur:(v,c)=>{const n=Math.floor(v.H/(v.b+15));return[['Hauteur',v.H,[n+' lames',n*c('Lame longue','Largeur')],[n+' jours',v.H-n*v.b]],['Côté',v.D,['lame longue',v.e],['lame courte',c('Lame courte','Longueur')],['lame longue',v.e]]]},
buches:(v,c)=>[['Hauteur',v.H,['latte de fond',15],['bout',v.H-15]],['Largeur hors tout',v.E+30,['latte',15],['bout',v.E],['latte',15]],['Poignée',c('Poignée','H'),['dépasse',4],['bout',v.e],['entre les bouts',v.D-2*v.e],['bout',v.e],['dépasse',4]]],
treteau:(v,c)=>[['Hauteur',v.H,['sous la poutre',v.H-100],['poutre',c('Poutre','Largeur')]],['Longueur',v.D,['débord',90-v.e/2],['pied',v.e],['traverse',v.e],['entretoise',c('Entretoise','Longueur')],['traverse',v.e],['pied',v.e],['débord',90-v.e/2]]],
trusquin:(v,c)=>[['Côté de la tête',c('Tête','Longueur'),['bois',v.H/2-v.t/2],['tige',v.t],['coin',10],['bois',v.H/2-v.t/2-10]]]""")
i=h.index("const FORCE={");x="""Object.assign(X,{serviette:['Cuisine','facile','Un bois différent par personne, une date gravée, ou une forme de tonneau.'],
coupe:['Cuisine','exigeant','Laisser un anneau libre autour de la tige, coller deux bois, ou en faire un trophée.'],
miroir:['Maison','moyen','Garder l\\'écorce sur le bord, décentrer l\\'ouverture dans un panneau, ou graver des rayons autour.'],
perroquet:['Maison','exigeant','Ajouter un cercle bas pour les parapluies, alterner deux essences, ou le faire à 1200 mm pour une chambre d\\'enfant.'],
finlandaises:['Jeux','facile','Fabriquer la caisse de rangement, ou des quilles plus petites pour l\\'intérieur.'],
morpion:['Jeux','facile','Tourner des tours et des sapins à la place des pions, ou percer neuf logements ronds.'],
anneaux:['Jeux','facile','Peindre chaque poteau d\\'une couleur, ou poser le plateau contre un mur avec des patères inclinées.'],
plantoir:['Jardin','facile','Percer le pommeau pour une cordelette, ou garnir la pointe d\\'un embout en laiton.'],
composteur:['Jardin','moyen','En accoler deux pour alterner, ou ajouter un couvercle à charnières.',1],
buches:['Maison','moyen','Le raccourcir pour en faire un panier de jardin, ou cintrer les bouts en demi-lune.',1],
treteau:['Atelier','moyen','Ajouter une tablette sur les traverses, ou le faire à 600 mm de haut pour scier à la main.',1],
trusquin:['Atelier','moyen','Mettre deux pointes pour tracer les mortaises, ou incruster une plaque de laiton sur la tête.',1]});
"""
h=h[:i]+x+h[i:]
R("poussoir:[.25,.4]}","poussoir:[.25,.4],serviette:[.35,.45],coupe:[.24,.4],miroir:[.12,.35],perroquet:[.14,.3],finlandaises:[.4,-1.1],morpion:[.5,.35],anneaux:[.4,.4],plantoir:[.45,.4],composteur:[.35,.5],buches:[.35,.6],treteau:[.22,.6],trusquin:[.35,.5]}")
R("DIV={","DIV={perroquet:[6,'Les six patères, sur le tronçon du haut'],")
# haut coupé à 45° : les points au-dessus du plan de coupe sont ramenés dessus
R("const piece=(x,n,mt,seg)=>{","const piece=(x,n,mt,seg)=>{if(x.biseau&&!av){const g=piece({...x,biseau:0},n,mt,seg),R=x.dm/2;g.traverse(o=>{if(!o.isMesh)return;o.geometry=o.geometry.clone();const a=o.geometry.attributes.position;for(let i=0;i<a.count;i++)a.setY(i,Math.min(a.getY(i),x.H-R-a.getX(i)));o.geometry.computeVertexNormals()});return g}")
R(".cch{display:flex;gap:3px}",".cch{display:flex;flex-wrap:wrap;gap:3px}")
n=h.count('60 projets');assert n>=2;h=h.replace('60 projets','72 projets')
open('../index.html','w',encoding='utf8').write(h);print('72 projets',len(h),n)
