# Onglets, et taille du bois brut selon son séchage
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
def prend(a,b='</section>'):
    global h
    assert h.count(a)==1,a;i=h.index(a);j=h.index(b,i)+len(b);t=h[i:j];h=h[:i]+h[j:];return t
plan=prend('<section class="band two">\n<div><h2>Le plan');cha=prend('<section class="band" id="chaines">')
prend('<section class="band wood">');ach=prend('<section class="band"><h2>Bois à acheter');sec=prend('<section class="band" id="sechage">')
eta=prend('<section class="band"><div class="tete"><h2>Étapes');mac=prend('<section class="band" id="machines">')
cho=prend('<div id="choix">','<p id="compte" role="status"></p></div>')
R("<h1>L'atelier de Christian</h1>",'<div id="haut"><h1>L\'atelier de Christian</h1><button class="b" id="changer">Voir les 48 projets</button></div>')
mes=prend('<div><h2>Mes machines</h2>','entre pointes.</p></div>')
R('<div class="two">\n\n<div><h2>Avant de démarrer</h2>','<div class="two"><div><h2>Avant de démarrer</h2>')
R('</div><div class="sauv">','<div class="sauv">');R('accept=".json,application/json"></label></div></div></footer>','accept=".json,application/json"></label></div></div></div></footer>')
i=h.index('<main>');j=h.index('</main>')
brut_='''<section class="band wood"><h2>Bois brut à couper</h2>
<fieldset id="hu"><legend>Mon bois est</legend><label><input type="radio" name="hu" value="s">déjà sec</label><label><input type="radio" name="hu" value="a">séché à l'air</label><label><input type="radio" name="hu" value="f">frais de sciage</label></fieldset>
<p id="cons" role="status"></p><div id="debit"></div></section>
<section class="band"><h2>Selon le séchage</h2><table id="tb"></table><p class="note">Longueur × largeur × épaisseur, ou diamètre × épaisseur, en mm. Le retrait est calculé pour l'essence choisie, dans le sens où elle bouge le plus. La marge pour les planches qui se creusent et les bouts qui fendent est un repère d'atelier : garder une pièce de rechange.</p></section>
'''
regl='<section class="band"><h2>Réglages pour ce projet</h2><dl id="regl"></dl></section>\n'
ach=ach.replace('<h2>Bois à acheter</h2>','<h2>Bois à acheter</h2><p class="note" id="hach"></p>')
T=[('projets','Projets','<section class="band foot">'+cho+'</section>'),('plan','Plan',plan+'\n'+cha),('bois','Bois',brut_+ach+'\n'+sec),('etapes','Étapes',eta),('machines','Machines',regl+mac+'\n<section class="band foot">'+mes+'</section>')]
nav='<div id="onglets" role="tablist" aria-label="Le projet">'+''.join(f'<button role="tab" id="t-{k}" aria-controls="o-{k}">{n}</button>' for k,n,_ in T)+'</div>\n'
h=h[:i]+nav+'<main>\n'+'\n'.join(f'<div role="tabpanel" id="o-{k}" aria-labelledby="t-{k}">{c}</div>' for k,_,c in T)+'\n'+h[j:]
R("#regl{margin:30px 0 0;","""#haut{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px 20px}#o-projets #choix{margin:0}#hach{margin:-8px 0 20px}#onglets{position:sticky;top:0;bottom:0;z-index:5;display:flex;gap:4px;background:var(--bg);border-bottom:1px solid var(--line);padding:0 max(12px,calc((100vw - 1240px)/2 - 18px))}
#onglets button{min-height:58px;border:0;border-bottom:4px solid transparent;border-top:4px solid transparent;background:none;color:var(--soft);font:500 18px "DM Sans",sans-serif;padding:0 18px;cursor:pointer}#onglets [aria-selected=true]{color:var(--ink);font-weight:700;border-bottom-color:#f0a050}
#hu{display:flex;flex-wrap:wrap;gap:8px;align-items:center}#hu legend{font-weight:500;margin-bottom:8px}#hu label{position:relative;display:flex;align-items:center;min-height:46px;padding:0 18px;border:1px solid #2a1404;border-radius:23px;font-weight:500;cursor:pointer}#hu input{position:absolute;inset:0;opacity:0;margin:0;width:100%;height:100%;cursor:pointer}#hu label:has(:checked){background:#2a1404;color:#fff}#hu label:has(:focus-visible){outline:3px solid #2a1404;outline-offset:3px}
#cons{margin:20px 0 34px;font-size:19px;max-width:66ch}#tb th[scope=row]{color:var(--ink);font-weight:500;font-size:17px}#tb td:nth-child(n){text-align:right;font-weight:400;font-size:17px;white-space:nowrap}#tb th:nth-child(2){text-align:right}#tb td.on{font-weight:700;color:var(--link)}#tb th.on{color:var(--ink);font-weight:700}#o-bois table+.note{margin-top:18px}
@media(max-width:700px){#onglets{position:fixed;top:auto;left:0;right:0;padding:0 2px env(safe-area-inset-bottom);gap:0;border:0;border-top:1px solid var(--line)}body{padding-bottom:62px}#onglets button{flex:1;padding:0 2px;font-size:15px}#tb thead{display:none}#tb,#tb tbody,#tb tr,#tb th,#tb td{display:block}#tb tr{padding:14px 0;border-bottom:1px solid var(--line)}#tb th,#tb td{border:0;padding:3px 0}#tb td:nth-child(n){display:flex;justify-content:space-between;padding:3px 0}#tb td::before{content:attr(data-t);color:var(--soft);font-weight:400}}
#regl{margin:0;""")
R("indiquées en bas de page","de l'onglet Machines")
R("const calcT=()=>",open('brut.js',encoding='utf8').read()+"const calcT=()=>")
R("fini:[],bp:{},pl:{L:2000,l:200,p:0}}","fini:[],bp:{},hu:'s',o:'projets',pl:{L:2000,l:200,p:0}}")
R("'bp','pl'];","'bp','pl','hu'];")
R("r.t=nb(o.t,0,1e14)||0;return r}","r.t=nb(o.t,0,1e14)||0;r.hu=['s','a','f'].includes(o.hu)?o.hu:'s';if(ONG.includes(o.o))r.o=o.o;return r}")
# la page, le tuto, la fiche et l'achat suivent l'état du bois
R("const x=xs[S.part],pb=[];\n  xs.forEach(q=>","const x=xs[S.part],pb=[],xh=mouille(p,xs);\n  xh.forEach(q=>")
R("$('debit').innerHTML=xs.filter(","$('debit').innerHTML=xh.filter(")
R("montreSec(p,v,xs);calcB();","montreSec(p,v,xs);montreBrut(p,v,xs);calcB();")
R("const b=x.brut;if(!b||p.id==='echecs'","const b=x.brut&&brutH(p,x);if(!b||p.id==='echecs'")
R("plats.push(...sp);","plats.push(...sp.map(q=>({...q,...humide({L:q.L,l:q.l,e:q.e,pl:1},S.bois,S.hu,cible(p))})));")
R("' × '+x.q:''),brut(x.brut)])),geste","' × '+x.q:''),brut(brutH(p,x))])),geste")
R("Écrire son nom au crayon sur le bois.</p>","Écrire son nom au crayon sur le bois.</p>${S.hu==='s'?'':`<p class=\"as\"><b>Bois brut</b>${nbs(consigne(p,v,xs))}</p>`}")
R("`Brut : ${brut(x.brut)}`","`Brut, ${etatBois()} : ${brut(brutH(p,x))}`",2)
R("d.text(brut(x.brut),M+LP-6","d.text(brut(brutH(p,x)),M+LP-6")
R("d.text('longueur × largeur × épaisseur, surcote comprise, en mm'","d.text(etatBois()+', longueur × largeur × épaisseur, surcote comprise, en mm'")
R("titre('Un bois bien sec',34);","""titre('Taille du bois brut',40);txt(consigne(p,v,xs),M,LP,10.5);y+=3;{const tl=tailles(p,v,xs),cx=[M+LP-93,M+LP-47,M+LP-1],tete=()=>{pol(9,1,C.doux);['Bois sec','Séché à l\\'air','Frais de sciage'].forEach((t,i)=>d.text(t,cx[i],y+3.5,{align:'right'}));y+=5.5};tete();for(const r of tl){const l=lig(r.n,LP-140,10);const pg=d.getNumberOfPages();place(l.length*4.6+3);if(d.getNumberOfPages()!==pg)tete();d.setDrawColor(C.trait);d.setLineWidth(.2);d.line(M,y,M+LP,y);pol(10,1);l.forEach((s,i)=>d.text(s,M,y+4.6+i*4.6));r.t.forEach((t,i)=>{pol(10,'saf'[i]===S.hu?1:0,'saf'[i]===S.hu?C.brun:undefined);d.text(t,cx[i],y+4.6,{align:'right'})});y+=l.length*4.6+2.4}}
  titre('Un bois bien sec',34);""")
R("calcT();calcS();calcP();\n","calcT();calcS();calcP();onglet(S.o);\n")
R("for(const k of MK)$('m-'+k).value=S.m[k];maj()};","for(const k of MK)$('m-'+k).value=S.m[k];onglet(S.o);maj()};")
R("#pick{display:flex;overflow-x:auto}","#pick{grid-template-columns:repeat(3,minmax(0,1fr))}")
i=h.index("T=[...grp(aScier(xs)");j=h.index("...enVrac(p,v,xs)];",i)+len("...enVrac(p,v,xs)];");t=h[i:j];h=h[:i]+"T=reglages(p,v,xs);"+h[j:]
R("const calcT=()=>","const reglages=(p,v,xs)=>{const pl=xs.length>1,"+t+"return T};\nconst calcT=()=>")
R("$('regl').innerHTML=enVrac(p,v,xs).filter(q=>q[0]!=='À longueur')","$('regl').innerHTML=reglages(p,v,xs)")
R("'Planche, épaisseur finie après rabotage.'","'Planche, 4 mm compris pour le rabotage.'")
R("${maj_(lame(q))}","${maj_(lame(q.sec))}",2);R("${maj_(reglTour(q))}","${maj_(reglTour(q.sec))}")
R("les raboter ensemble.')+longues(xs)","les raboter ensemble.')+' '+longues(xs)")
R("EPC.find(t=>t>=q.e+4)||q.e+5","EPC.find(t=>t>=q.e)||q.e")
R("avec 4 mm au moins pour le rabotage","4 mm au moins compris pour le rabotage")
open('../index.html','w',encoding='utf8').write(h);print('onglets',len(h))
