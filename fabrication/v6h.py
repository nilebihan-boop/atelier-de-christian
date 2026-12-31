# Ordre de construction, PDF détaillé, cotes modifiées, lames et rabotage réglables
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:100],h.count(a));h=h.replace(a,b)
i=h.index("const etapes=(p,v)=>");j=h.index('\n',i)
h=h[:i]+open('ordre.js',encoding='utf8').read()+"const etapes=(p,v)=>{const a=p.e(v).map((t,i)=>{const m=t.match(/^@(\\w+) /),s=m?t.slice(m[0].length):t;return{g:m?m[1]:FORCE[p.id].split(' ')[i],t:s,k:i}});return ORD[p.id]?ORD[p.id](a,v,p):a};"+h[j:]
R("d:DET[p.id]?.(v)[i-2]}","d:DET[p.id]?.(v)[et[i-2].k]}")
R("const e=et[i],s=de[i],se=","const e=et[i],s=de[e.k],ge=G[e.g],g0=et.findIndex(q=>q.g===e.g),se=")
R("r=p[k]||p.A[k]","r=p.A?.[k]||p[k]")
R("return!t.some(e=>/mandrin/.test(e.t)||","return!t.some(e=>e.k>=0&&/mandrin/.test(e.t)||")
R('<h3>Fournitures</h3><p>${F[p.id]}</p>','<h3>Fournitures</h3><p>${fourn(p,v)}</p>')
R('lig(F[p.id],LP-34,10.5)','lig(fourn(p,v),LP-34,10.5)')
R('un tube en verre de 100 mm qui','un tube en verre qui')
# lames possédées et rabotage
R("vmin:100,vmax:3800}","vmin:100,vmax:3800,rab:4}")
R("hu:'s',o:'projets'","hu:'s',lm:[6,10,13,16],o:'projets'")
R("large=r=>r?(LAMES.find(l=>r>=l[1])||LAMES[2])[0]:16,","large=r=>{const o=LAMES.filter(l=>S.lm.includes(l[0]));return r?(o.find(l=>r>=l[1])?.[0]??Math.min(...S.lm)):Math.max(...S.lm)},serre=(l,r)=>r&&r<({6:27,10:64,13:82}[l]||150),")
R("let l=16,n='';if(x.brut.d)l=large(x.brut.d/2);","let l=large(),n='',rc=0;if(x.brut.d)l=large(rc=x.brut.d/2);")
R("if(R.length)l=large(Math.max(27,Math.min(...R)));if(c&&c<26){l=6;","if(R.length)l=large(rc=Math.max(27,Math.min(...R)));if(c&&c<26){l=Math.min(...S.lm);")
R("arrondis de rayon ${b} à finir à la ponceuse`}\n","arrondis de rayon ${b} à finir à la ponceuse`}\n  if(serre(l,rc))n+=(n?', ':'')+'courbe serrée pour cette lame : faire des traits de dégagement';\n")
R("o.push('Lame de 16 mm à 4 dents","o.push('Lame de '+large()+' mm à 4 dents")
R("'Planche, 4 mm compris pour le rabotage.'","`Planche, ${S.m.rab} mm compris pour le rabotage.`")
R("e:b0.e+4}","e:b0.e+S.m.rab}")
R("4 mm au moins compris pour le rabotage","rabotage compris")
R("<p>Lames de 2420 mm de long","<fieldset id=\"lm\"><legend>Lames dans l'atelier</legend>"+"".join(f'<label><input type="checkbox" value="{k}">{k} mm</label>' for k in(6,10,13,16,19))+"</fieldset>\n<p>Lames de 2420 mm de long")
R("<p>Ces limites, et la façon","<h3>Raboteuse</h3>\n<label for=\"m-rab\">Bois enlevé au rabotage (mm)<input class=\"num\" id=\"m-rab\" type=\"number\" inputmode=\"numeric\" min=\"1\" max=\"15\"></label>\n<p>Ces limites, et la façon")
R("if(n>0){S.m[k]=n;maj()}","if(n>0){S.m[k]=k==='rab'?Math.min(15,Math.round(n)):n;maj()}")
R("$('changer').onclick","$('lm').onchange=e=>{const a=[...$('lm').querySelectorAll(':checked')].map(q=>+q.value);if(!a.length){e.target.checked=true;return}S.lm=a;calcS();maj()};\n$('changer').onclick")
R("onglet(S.o);maj()};","for(const q of $('lm').querySelectorAll('input'))q.checked=S.lm.includes(+q.value);onglet(S.o);maj()};")
# sauvegarde
R("'pl','hu'];","'pl','hu','lm','ov'];")
R("m:b.m,pl:b.pl}","m:b.m,pl:b.pl,hu:b.hu||a.hu,lm:b.lm||a.lm,ov:2}")
R("if(ONG.includes(o.o))r.o=o.o;return r}","if(ONG.includes(o.o))r.o=o.o;r.m.rab=Math.min(15,r.m.rab);r.lm=Array.isArray(o.lm)?[6,10,13,16,19].filter(k=>o.lm.includes(k)):[];if(!r.lm.length)r.lm=[6,10,13,16];r.ov=2;if(o.ov!==2)for(const id in ORD){const p=P.find(q=>q.id===id),ks=etapes(p,val({...p,id:'_'})).map(e=>e.k);if(r.fait[id])r.fait[id]=r.fait[id].map(n=>ks.indexOf(n)).filter(n=>n>=0);if(r.tu[id]>1)r.tu[id]=Math.max(0,ks.indexOf(r.tu[id]-2))+2}return r}")
# page
R('id="pdf">Fiche PDF A4','id="pdf">PDF pas à pas')
R('id="ouvrir2">Suivre le tuto en plein écran</button></div>','id="ouvrir2">Suivre le tuto en plein écran</button><button class="b" id="pdf2">PDF pas à pas, A4</button></div><p id="info2" role="status"></p><p class="note" id="ecarts"></p>')
R("$('pdf').onclick=async()=>{if(pdfOcc)return;pdfOcc=true;const m=$('info');","const sortPdf=async m=>{if(pdfOcc)return;pdfOcc=true;")
R("La fiche n\\'a pas pu être créée. Vérifier la connexion, puis réessayer.'}pdfOcc=false};","La fiche n\\'a pas pu être créée. Vérifier la connexion, puis réessayer.'}pdfOcc=false};$('pdf').onclick=()=>sortPdf($('info'));$('pdf2').onclick=()=>sortPdf($('info2'));")
R("montreSec(p,v,xs);montreBrut","{const e=ecarts(p,v);$('ecarts').textContent=e.length?'Cotes modifiées : '+ditEcarts(e)+' Les étapes et le PDF en tiennent compte.':'Cotes d\\'origine. Si une cote change, les étapes et le PDF suivent.'}montreSec(p,v,xs);montreBrut")
R("#hach{margin:-8px 0 20px}","#hach{margin:-8px 0 20px}#ecarts{margin:0 0 22px}#lm{display:flex;flex-wrap:wrap;gap:4px 18px}#lm legend{margin-bottom:4px}#lm label{justify-content:flex-start;gap:8px;min-height:44px}#lm input{width:22px;height:22px;accent-color:#f0a050}")
# PDF : cotes modifiées, ordre du chantier, geste complet
a="  // débit\n  const deb="
R(a,"  {const ec=ecarts(p,v);if(ec.length){const l=lig(ditEcarts(ec),LP-46,10.5),H0=Math.max(11,l.length*5+6);place(H0+5);boite(M,y,LP,H0,C.teinte);pol(10.5,1,C.vert);d.text('Cotes modifiées',M+5,y+7);pol(10.5);l.forEach((s,i)=>d.text(s,M+41,y+7+i*5));y+=H0+5}}\n"+a)
i=h.index("  titre('Un bois bien sec',34);");j=h.index('\n',i)+1;sec=h[i:j];h=h[:i]+h[j:]
R("  // achat\n",sec+"  // achat\n")
R("titre('Pas à pas',55);","titre('Pas à pas',75);txt('Dans l\\'ordre de construction, une fois le bois sec et débité. Cocher chaque étape finie.',M,LP,9.5,0,C.doux);y+=1.5;txt('Outils à sortir : '+[...new Set(et.flatMap(e=>G[e.g][1]))].join(', ')+'.',M,LP,10);y+=4;")
R("const tot=8+mes(e.t,LX-10,10.5)","const hg=g0===i?mes('Outils : '+ge[1].join(', ')+'.',LX-6,9.5)+ge[2].reduce((q,l)=>q+mes(l,LX-8,9.5)+.6,0)+mes('Astuce : '+ge[3],LX-6,9.5)+4:6;const tot=8+hg+mes(e.t,LX-10,10.5)")
R("    if(se){y+=1;place(hsec+1);","""    if(g0===i){y+=1;txt('Outils : '+ge[1].join(', ')+'.',X0,LX-6,9.5,0,C.doux);y+=.8;ge[2].forEach((t,k)=>{place(mes(t,LX-8,9.5));pol(9.5,1,C.brun);d.text('abcdef'[k]+'.',X0,y+3.35);txt(t,X0+6,LX-8,9.5);y+=.6});y+=.4;txt('Astuce : '+ge[3],X0,LX-6,9.5,0,C.vert);y+=.8}else{y+=.5;txt(`Même geste qu'à l'étape ${g0+1}.`,X0,LX-6,9.5,0,C.doux);y+=.8}
    if(se){y+=1;place(hsec+1);""")
open('../index.html','w',encoding='utf8').write(h);print('ordre',len(h))
