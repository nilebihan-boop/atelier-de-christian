# Contreplaqué : acheté à l'épaisseur, jamais raboté, compté à part, coupé à la scie sur table ou à la scie circulaire
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
R("\nconst tous=(p,v0)=>","""
// pièces en contreplaqué : 1 toujours, 2 au choix (massif ou contreplaqué)
const CTP={trappe:{Fond:1},fermer:{Fond:1},tangram:{Fond:1},hollandais:{Fond:1},curling:{Piste:1},toupiquille:{Fond:1},bagatelle:{Fond:1},labyrinthe:{Fond:1},sacs:{Panneau:1},maison:{Dos:1,'Côté':2,Plancher:2,Cloison:2,'Pan de toit':2},chevaux:{Plateau:2},poussoir:{Poussoir:2},puissance:{Grille:2}};
const enCtp=(p,x)=>{const k=CTP[p.id]?.[x.n];return k&&x.brut?{...x,ctp:k,brut:{...x.brut,...(k===1?{ctp:1}:{})}}:x},nomB=x=>x.brut.nb||(x.brut.s?'Bloc':x.n)+(x.ctp===1?' (contreplaqué)':'');
const tous=(p,v0)=>""")
R("if(x.poly)return{...x,H:x.H??1,dm:x.l||1,o:[[0,1],[x.H,1]]};","if(x.poly)return enCtp(p,{...x,H:x.H??1,dm:x.l||1,o:[[0,1],[x.H,1]]});")
# réglages
R("const planches=xs=>xs.filter(x=>x.brut&&x.brut.pl&&!x.brut.s);","const planches=xs=>xs.filter(x=>x.brut&&x.brut.pl&&!x.brut.s&&x.ctp!==1);\nconst regCtp=x=>`acheté à ${mm(x.ep)} mm, ne jamais le raboter ni le dégauchir. Mesurer l'épaisseur réelle avant de tailler le reste. `+(x.brut.l>S.m.ol?'Le couper à la scie circulaire le long d\\'une règle serrée, belle face dessous':`Le couper à la scie sur table, belle face dessus, lame sortie de ${Math.ceil(x.ep+5)} mm`)+', lame à dents fines, trait marqué au cutter contre les éclats';")
R("if(x.ep<8)q.push('bois mince : le poser sur un support plat');return","if(x.ep<8)q.push('bois mince : le poser sur un support plat');if(x.ctp===2)q.push(`si c'est du contreplaqué, l'acheter à ${mm(x.ep)} mm et ne pas le raboter`);return")
R("L('Raboteuse',P1,rabote);","L('Raboteuse',P1,rabote);L('Contreplaqué',xs.filter(x=>x.ctp===1),regCtp);")
R("L('À longueur',xs.filter(x=>x.brut&&(","L('À longueur',xs.filter(x=>x.brut&&x.ctp!==1&&(")
R("const aScier=xs=>xs.filter(x=>x.brut)","const aScier=xs=>xs.filter(x=>x.brut&&x.ctp!==1)")
R("for(const x of xs){const b=x.brut;if(!b)continue;if(b.pl&&!b.s){if(b.l>S.m.rl)","for(const x of xs){const b=x.brut;if(!b||x.ctp===1)continue;if(b.pl&&!b.s){if(b.l>S.m.rl)")
R("Math.max(0,...xs.map(x=>x.brut?.pl?","Math.max(0,...xs.map(x=>x.ctp===1?0:x.brut?.pl?")
# débit, séchage, poids
R("const b=b0?.pl&&!b0.s?{","if(b0?.ctp)return b0;const b=b0?.pl&&!b0.s?{")
R("*x.ep*(x.q||1)/1e6*B[S.bois][0]","*x.ep*(x.q||1)/1e6*(x.ctp===1?680:B[S.bois][0])")
R("q=xs.filter(x=>x.brut);if(p.id==='decouper')","q=xs.filter(x=>x.brut&&x.ctp!==1);if(p.id==='decouper')")
R("<h3>${q.brut.s?'Bloc':q.n}${q.q?' × '+q.q:''}</h3>","<h3>${nomB(q)}${q.q?' × '+q.q:''}</h3>")
R("<p>${q.brut.t||(q.ep>40?","<p>${q.ctp===1?'Acheté à l\\'épaisseur : rien à raboter. Fil du dessus dans la longueur.':(q.brut.t||(q.ep>40?")
R("' Fil dans la hauteur de la pièce.':' Fil dans la longueur de la pièce.')}</p><p class=\"rg\"><b>Scie à ruban</b> ${maj_(lame(q.sec))}.</p></div></div>`;","' Fil dans la hauteur de la pièce.':' Fil dans la longueur de la pièce.'))+(q.ctp===2?` En contreplaqué, l'acheter à ${mm(q.ep)} mm : rien à raboter.`:'')}</p><p class=\"rg\">${q.ctp===1?`<b>Coupe</b> ${q.brut.l>S.m.ol?'Scie circulaire le long d\\'une règle, belle face dessous':'Scie sur table, belle face dessus'}`:`<b>Scie à ruban</b> ${maj_(lame(q.sec))}`}.</p></div></div>`;")
R("n:(x.brut.nb||(x.brut.s?'Bloc':x.n))+(","n:nomB(x)+(")
R("(x.brut.s?'Bloc':x.brut.nb||x.n)+(","nomB(x)+(",2)
R("`${x.n}${x.q?' × '+x.q:''}`,...(x.brut?[`Brut, ${etatBois()} :","`${x.n}${x.q?' × '+x.q:''}`,...(x.brut?[`${x.ctp===1?'Contreplaqué':'Brut, '+etatBois()} :")
# achat
R("if(k<=0)continue;\n","if(k<=0)continue;if(b.ctp){part.push({n:x.n+(k>1?' × '+k:''),t:`contreplaqué de ${mm(x.ep)} mm, ${b.L} × ${b.l}`,x:'Acheté à l\\'épaisseur, non compté dans le volume.'});continue}\n")
R("<h3>Plateaux et blocs</h3>","<h3>Plateaux, panneaux et blocs</h3>")
R("labyrinthe:'Contreplaqué de 9 mm, une bille","labyrinthe:'Contreplaqué pour le fond, une bille")
R("['Retirer clous, agrafes et sable, puis mesurer au point le plus épais.'","['Seulement du bois massif : la colle du contreplaqué abîme les fers, et ses plis sont trop minces pour être rabotés.','Retirer clous, agrafes et sable, puis mesurer au point le plus épais.'")
R("y+=y>30?7:0;pol(23,2)","y+=y>22.5?7:0;pol(23,2)")
open('../index.html','w',encoding='utf8').write(h);print('contreplaqué',len(h))
