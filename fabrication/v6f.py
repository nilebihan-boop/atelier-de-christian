# Bois sec : humidité visée, retrait calculé, conseils par projet et par essence, fiches de séchage
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
R('<section class="band"><div class="tete"><h2>Étapes</h2>','''<section class="band" id="sechage"><h2>Un bois bien sec</h2><dl id="sec"></dl>
<div class="two calc"><div><h3>De combien le bois va bouger</h3><label for="b-l">Largeur (mm)<input class="num" id="b-l" type="number" inputmode="numeric" min="5" max="1500" value="200"></label><label for="b-d">Humidité aujourd'hui (%)<input class="num" id="b-d" type="number" inputmode="numeric" min="4" max="100" value="18"></label><label for="b-a">Humidité à la fin (%)<input class="num" id="b-a" type="number" inputmode="numeric" min="4" max="30" value="10"></label><p class="gros2" id="b-t" role="status"></p></div>
<div><h3>Humidité par pesée</h3><label for="b-h">Poids de la chute (g)<input class="num" id="b-h" type="number" inputmode="decimal" min="1" placeholder="118"></label><label for="b-s">Poids après séchage au four (g)<input class="num" id="b-s" type="number" inputmode="decimal" min="1" placeholder="100"></label><p class="gros2" id="b-p" role="status"></p></div></div>
<div class="two" id="gb"></div><p class="note">Retraits moyens du CIRAD, de la FNB et de The Wood Database : deux planches du même arbre peuvent réagir différemment. L'humidimètre a toujours raison sur la durée de séchage.</p></section>
<section class="band"><div class="tete"><h2>Étapes</h2>''')
h=h.replace("#gm ",":is(#gm,#gb) ")
R("#regl{margin:30px 0 0;","#sec{margin:22px 0 40px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:22px 44px}#sec dt{font-weight:700}#sec dd{margin:0}#regl{margin:30px 0 0;")
R("$('gm').innerHTML=GM.map(","const fichesH=A=>A.map(")
R("const calcT=()=>",open('bois.js',encoding='utf8').read()+r"""$('gm').innerHTML=fichesH(GM);$('gb').innerHTML=fichesH(GB);
const calcB=()=>{const l=+$('b-l').value,d=+$('b-d').value,a=+$('b-a').value;if(!(l>0&&d>0&&a>0)){$('b-t').textContent='Remplir les trois cases.';return}const T=bouge(l,S.bois,d,a),Q=bouge(l,S.bois,d,a,1),A=Math.abs(T);$('b-t').textContent=A<.05?`${S.bois} : pas de changement sensible.`:`${S.bois} : ${T>0?'perd':'gagne'} ${nbm(A)} mm sur dosse, ${nbm(Math.abs(Q))} mm sur quartier.`};
const calcP=()=>{const w=+$('b-h').value.replace(',','.'),s=+$('b-s').value.replace(',','.');if(!$('b-h').value||!$('b-s').value){$('b-p').textContent='Une chute de 118 g qui pèse 100 g une fois sèche était à 18 %.';return}$('b-p').textContent=!(s>0)||w<s?'Le poids sec doit être le plus petit des deux.':`Humidité : ${Math.round((w-s)/s*100)} %.`};
for(const k of['l','d','a'])$('b-'+k).oninput=calcB;$('b-h').oninput=$('b-s').oninput=calcP;
const calcT=()=>""")
R("calcT();calcS();\n","calcT();calcS();calcP();\n")
R("montreCotes(p,v,xs);$('varie')","montreSec(p,v,xs);calcB();montreCotes(p,v,xs);$('varie')")
# tuto : matériel et débit
R("['Conseillées pour ce projet',p.bois.join(', ')],","['Conseillées pour ce projet',p.bois.join(', ')],['Humidité visée',conseilSec(p,v,xs)[0][1].split(',')[0]],")
R("<h3>Fournitures</h3><p>${F[p.id]}</p>","<p class=\"as\"><b>Bois sec</b>${nbs(SEC[p.id])}</p><h3>Fournitures</h3><p>${F[p.id]}</p>")
R("Écrire son nom au crayon sur le bois.</p>","Écrire son nom au crayon sur le bois.</p><p class=\"as\"><b>Humidité</b>${nbs(`Mesurer avant de couper. Viser ${conseilSec(p,v,xs)[0][1]}`)}</p>")
# fiche PDF
R("à vérifier avant l'achat.`,M,LP,9.5,0,C.doux);","""à vérifier avant l'achat.`,M,LP,9.5,0,C.doux);
  titre('Un bois bien sec',34);for(const[a,b]of conseilSec(p,v,xs)){const l=lig(b,LP-50,10);place(l.length*4.7+3);pol(10,1,C.vert);d.text(a,M,y+3.6);pol(10);l.forEach((s,i)=>d.text(s,M+50,y+3.6+i*4.7));y+=l.length*4.7+1.2;d.setDrawColor(C.trait);d.setLineWidth(.2);d.line(M,y,M+LP,y);y+=1.4}""")
# carnet
R("of GM.entries())","of[...GM,...GB].entries())")
R("d.text('Régler les machines',M,8.6)","d.text('Machines et bois sec',M,8.6)")
R("Carnet de réglage PDF A4","Carnet machines et bois sec, PDF A4")
open('../index.html','w',encoding='utf8').write(h);print('bois sec',len(h))
