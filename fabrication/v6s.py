# PDF pour les visiteurs du lien public : Claude y bloque l'enregistrement, on donne le lien vers la fiche déjà prête.
# Hors de Claude (GitHub Pages, fichier ouvert), l'enregistrement passe par le navigateur.
h=open('../index.html',encoding='utf8').read()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
R("const donne=async(nom,data)=>{const o=await attend(dl,9000);if(!o)return'L\\'enregistrement de fichiers n\\'est pas disponible dans cette vue. Ouvrir la page avec le compte qui la possède.';",
"""const DEPOT='https://github.com/nilebihan-boop/atelier-de-christian/raw/main/';
// adresse de la page hors de Claude (GitHub Pages)
const SITE='https://nilebihan-boop.github.io/atelier-de-christian/';
let pret=null;
const lien=(u,t)=>{const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';a.className='dl';a.textContent=t;return a};
// vrai si le visualiseur refuse les fichiers : affiche alors dans m les liens de remplacement
const refuse=async(m,f,t,p)=>{if(!window.claude)return false;m.textContent='Préparation…';if(await attend(dl,9000))return false;const dif=(x,y)=>JSON.stringify(x)!==JSON.stringify(y),mod=p&&(Object.keys(S.v[p.id]||{}).length||S.bois!==p.bois[0]||S.hu!=='s'||dif(S.lm,[6,10,13,16])||Object.keys(MA).some(k=>S.m[k]!==MA[k])||dif([S.pl.L,S.pl.l,S.pl.p],[2000,200,0]));m.textContent='';
  if(mod)m.append(lien(SITE+'#'+p.id+'~'+btoa(JSON.stringify({v:S.v[p.id]||{},b:S.bois,hu:S.hu,lm:S.lm,m:S.m,pl:S.pl})).replace(/=+$/,''),'Créer le PDF avec mes réglages'),' S\\'ouvre sur l\\'autre adresse de la page, avec les cotes et le bois choisis. Y toucher « PDF pas à pas ».');
  else m.append(lien(DEPOT+f,t),p?' Fiche aux cotes d\\'origine, prête à imprimer.':' Prêt à imprimer.');return true};
// arrivée depuis un lien « Ouvrir et créer le PDF » : reprend les cotes de ce projet
const duLien=()=>{const[i,c]=location.hash.slice(1).split('~');if(!c||!P.some(p=>p.id===i))return;try{const o=JSON.parse(atob(c)),r=propre({...extrait(),p:i,v:{...S.v,[i]:o.v},bp:{...S.bp,[i]:o.b},hu:o.hu,lm:o.lm,m:o.m,pl:o.pl});for(const k of PART)S[k]=r[k];S.p=i;S.part=0;S.bois=r.bp[i]||S.bois}catch(e){}history.replaceState(null,'','#'+i);setTimeout(()=>{$('info').textContent='Cotes et bois repris. Toucher « PDF pas à pas » pour enregistrer la fiche.';$('pdf').scrollIntoView({block:'center'})},300)};
const donne=async(nom,data)=>{if(!window.claude){const a=document.createElement('a'),u=URL.createObjectURL(data instanceof Blob?data:new Blob([data],{type:'application/json'}));a.href=u;a.download=nom;document.body.append(a);a.click();a.remove();if(pret)URL.revokeObjectURL(pret.u);pret={u,nom};return'Fichier enregistré dans les téléchargements.'}
  const o=await attend(dl,9000);if(!o)return'Avec le lien public, Claude ne permet pas d\\'enregistrer ce fichier. Les réglages restent gardés sur cet appareil.';""")
R("const m=$('infom');m.textContent='Prép","const m=$('infom');if(await refuse(m,'carnet-reglage-machines.pdf','Télécharger le carnet de réglage')){pdfOcc=false;return}m.textContent='Prép")
R("pdfOcc=true;m.textContent='Préparation de la fiche PDF…'","pdfOcc=true;const q=cur();if(await refuse(m,`fiches/${String(P.indexOf(q)+1).padStart(3,'0')}-${q.id}.pdf`,'Télécharger la fiche PDF pas à pas',q)){pdfOcc=false;return}m.textContent='Préparation de la fiche PDF…'")
R("const m=$('aidei');m.textContent='Prép","const m=$('aidei');if(await refuse(m,'guide-aide.pdf','Télécharger le guide')){pdfOcc=false;return}m.textContent='Prép")
R("m.textContent=await donne(`fiche-${nomF(p.n)}.pdf`,b)","m.textContent=await donne(`fiche-${nomF(p.n)}.pdf`,b);if(!window.claude&&pret){const a=lien(pret.u,'Ouvrir le PDF');a.download=pret.nom;m.append(' Rien ne s\\'est enregistré ? ',a)}")
R("Object.assign(S,propre(S));const h=location.hash.slice(1);","Object.assign(S,propre(S));duLien();const h=location.hash.slice(1);")
R("</style></head>",".dl{display:inline-block;margin:4px 8px 4px 0;padding:11px 18px;border-radius:99px;background:#f0a050;color:#0c2426;font-weight:700;text-decoration:none}\n</style></head>")
open('../index.html','w',encoding='utf8').write(h);print('PDF pour tous',len(h))
