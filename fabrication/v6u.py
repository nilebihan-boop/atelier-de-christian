# Douze projets de plus : 144 projets
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
R("\n];\n// Thème, niveau",open('plus11.js',encoding='utf8').read().rstrip()+"\n];\n// Thème, niveau")
def ajoute(nom,corps):
    global h
    i=h.index("\nconst "+nom+"={")+1;j=h.index("};\n",i)+3;h=h[:j]+"Object.assign("+nom+",{"+corps+"});\n"+h[j:]
ajoute('F',"""crochet:'Colle, six tourillons de 8 mm, huile.',poncer:'Liège ou feutre de 3 mm, bande auto-agrippante, colle.',serres:'Colle, vis de 5 × 50, quatre vis murales de 6 mm et chevilles.',sable:'Vis inox de 6 × 60, feutre de jardin, sable lavé pour aires de jeux, bâche ou filet.',herisson:'Colle D4, vis inox de 4 × 50, chute d\\'étanchéité, huile de lin.',carillon:'Deux mètres de tube d\\'aluminium de Ø 16 × 1, fil de pêche solide, un anneau.',beurrier:'Colle résistante à l\\'eau, huile pour contact alimentaire.',oeufs:'Quatre tourillons de 6 mm, colle, huile pour contact alimentaire.',lanterne:'Seize tourillons de 6 mm, huit vis, 40 cm de corde, une bougie LED.',echelle:'Colle, huile dure ou vernis pour pièce humide, deux patins, une équerre.',grue:'Boulon de 10 mm, écrou frein et rondelles, tourillon de Ø 8, 60 cm de ficelle, un crochet, finition EN 71-3.',eveil:'Papier fin, huile conforme EN 71-3 si on ne le laisse pas brut.'""")
ajoute('SEC',"""crochet:'Peu sensible. Coller la planche et les butées dans des bois de même humidité.',poncer:'Semelle dans un bois très sec : si elle se voile, elle ponce de travers.',serres:'Peu sensible : pièces vissées dans le même sens du fil.',sable:'Un bois ressuyé suffit. Les onglets des assises s\\'ouvriront un peu en été, c\\'est normal.',herisson:'Dehors, les panneaux bougent : les visser sans les coller entre eux. Le toit reste libre.',carillon:'Peu sensible : petites pièces.',beurrier:'Bois très sec, ébauché puis laissé au repos une semaine : sinon la cloche devient ovale et ne rentre plus dans la feuillure.',oeufs:'Peu sensible. Pieds collés court, la planche peut bouger.',lanterne:'Bois sec, sinon les petites traverses se desserrent.',echelle:'Pièce humide : barreaux très secs au collage, ils gonfleront dans leur trou et tiendront mieux.',grue:'Bois sec et stable, sinon les axes se bloquent. Garder un millimètre de jeu.',eveil:'Indispensable : un bois humide se fend en séchant, et une fente blesse. Éviter le cœur de la branche.'""")
ajoute('CHA',"""crochet:(v,c)=>[['Hauteur totale',2*v.H+v.e,['butée du dessous',v.H],['planche',v.e],['butée du dessus',v.H]]],
sable:(v,c)=>[['Côté',v.D,['lame',v.e],['lame courte',c('Lame courte','Longueur')],['lame',v.e]]],
herisson:(v,c)=>[['Profondeur',v.E,['façade',v.e],['côté',v.E-2*v.e],['arrière',v.e]]],
beurrier:(v,c)=>[['Hauteur sans le bouton',v.H+v.e-4,['plateau',v.e],['cloche visible',v.H-4]]],
lanterne:(v,c)=>[['Hauteur sans la corde',v.H+2*v.e+27,['socle',v.e],['montant',v.H],['plateau',v.e],['entretoise',12],['chapeau',15]]],
echelle:(v,c)=>[['Largeur',v.D,['montant',v.e],['entre les montants',v.D-2*v.e],['montant',v.e]],['Longueur d\\'un barreau',c('Barreau','H'),['tenon',18],['entre les montants',v.D-2*v.e],['tenon',18]]],
grue:(v,c)=>[['Largeur aux mâts',v.w+2*v.m,['mât',v.m],['écart',v.w],['mât',v.m]]]""")
i=h.index("const FORCE={");x="""Object.assign(X,{crochet:['Atelier','facile','En faire une paire, pour soutenir les longues pièces.',1],
poncer:['Atelier','facile','Ajouter une semelle arrondie pour les creux, ou une petite pour les angles.',1],
serres:['Atelier','facile','Agrandir les encoches d\\'un côté pour les gros modèles à pompe.',1],
sable:['Jardin','facile','Ajouter un petit mât pour un voile d\\'ombrage, ou peindre chaque assise.',1],
herisson:['Jardin','facile','Ajouter un tunnel de 30 cm devant l\\'entrée, ou un toit couvert de mousse.',1],
carillon:['Jardin','moyen','Faire les tubes en bambou pour un son plus doux, ou découper la voile en forme d\\'oiseau.'],
beurrier:['Cuisine','exigeant','Le faire en deux bois contrastés, ou plus haut pour un fromage.'],
oeufs:['Cuisine','facile','Le faire à deux étages, ou pour six œufs seulement.',1],
lanterne:['Maison','moyen','En faire trois de hauteurs différentes pour décorer les marches.',1],
echelle:['Maison','moyen','Décorer les barreaux de gorges, ou la faire plus courte pour les torchons.',1],
grue:['Jouets','exigeant','Remplacer le crochet par un aimant bien collé dans son logement, ou ajouter des roues sous le socle.',1],
eveil:['Jouets','facile','Graver le prénom dessous, ou creuser deux gorges fines pour varier le toucher.']});
"""
h=h[:i]+x+h[i:]
R("gigognes:[.35,.2]}","gigognes:[.35,.2],crochet:[.45,.55],poncer:[.35,.5],serres:[.3,.4],sable:[.5,.5],herisson:[.35,.55],carillon:[.05,.3],beurrier:[.3,.4],oeufs:[.45,.5],lanterne:[.2,.55],echelle:[.1,.5],grue:[.2,.35],eveil:[.35,.4]}")
R("traineau:'a'}","traineau:'a',crochet:'a',poncer:'a',serres:'a',sable:'e',herisson:'e',carillon:'e'}")
R("'spatules','pain'];","'spatules','pain','beurrier','oeufs','eveil'];")
n=h.count('132 projets');assert n>=2;h=h.replace('132 projets','144 projets')
open('../index.html','w',encoding='utf8').write(h);print('144 projets',len(h),n)
