import glob,re,io,base64,json
from pypdf import PdfReader,PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
F=json.load(open('fonts.json'))
for k in F: pdfmetrics.registerFont(TTFont(k,io.BytesIO(base64.b64decode(F[k]))))
src=open('../index.html').read()
noms=dict(re.findall(r"\{id:'(\w+)',(?:A:\{.*?\},(?:lim:.*?\},)?)?n:'((?:[^'\\]|\\.)*)'",src))
th=dict(re.findall(r"(\w+):\['(Jouets|Jeux|Maison|Cuisine|Atelier|Jardin)','",src))
f=[(x.split('-',1)[1][:-4],PdfReader(x)) for x in sorted(glob.glob('pdf/*.pdf'))];assert len(f)==84
f=[(i,noms[i].replace("\\'","'"),r) for i,r in f]
ordre=['Maison','Atelier','Jardin','Cuisine','Jeux','Jouets'];f.sort(key=lambda q:ordre.index(th[q[0]]))
im={i:next(g.image for g in r.pages[0].images if g.image.size==(1640,1000)) for i,n,r in f if i in('gueridon','echecs','bol','cheval','fauteuil','train')}
mm=72/25.4;b=io.BytesIO();c=canvas.Canvas(b,pagesize=A4);W,H=A4;c.setTitle("L'atelier de Christian, 84 projets")
c.setFillColor('#0c3638');c.rect(0,0,W,H,stroke=0,fill=1)
g=im['fauteuil'].convert('RGB');c.drawImage(ImageReader(g),0,H-128*mm,210*mm,128*mm)
for k,i in enumerate(['gueridon','echecs','bol','train']):
    g=im[i].convert('RGB');w,h=g.size;s=g.crop((w-h+int(h*.05),0,w,h));c.drawImage(ImageReader(s),(14+k*46.5)*mm,30*mm,42.5*mm,44.7*mm)
c.setFillColor('#f0a050');c.setFont('gras',11);c.drawString(14*mm,H-17*mm,'TOURNAGE ET MENUISERIE')
c.setFillColor('#ffffff');c.setFont('titre',50)
for k,t in enumerate(["L'atelier","de Christian"]): c.drawString(14*mm,H-(151+k*19)*mm,t)
c.setFillColor('#f0a050');c.rect(14*mm,H-179*mm,24*mm,1.4*mm,stroke=0,fill=1)
c.setFillColor('#e3efeb');c.setFont('corps',15);c.drawString(14*mm,H-190*mm,'84 projets : plans cotés, débit, réglages des machines et pas à pas')
c.showPage()
c.setFillColor('#12302f');c.setFont('titre',34);c.drawString(14*mm,H-28*mm,'Sommaire');c.setFillColor('#f0a050');c.rect(14*mm,H-33*mm,16*mm,1.3*mm,stroke=0,fill=1)
p=3;pages=[];col=0;y=H-46*mm;last=None;nb={t:sum(th[i]==t for i,_,_ in f) for t in ordre}
print(nb);coupe=min(ordre[1:],key=lambda t:abs(sum(nb[u]*4.1+14 for u in ordre[:ordre.index(t)])-sum(nb[u]*4.1+14 for u in ordre[ordre.index(t):])))
for i,n,r in f:
    if th[i]!=last:
        if th[i]==coupe: col=1;y=H-46*mm
        elif last: y-=5*mm
        last=th[i];x=(14+col*94)*mm;c.setFillColor('#a8480a');c.setFont('titre',18);c.drawString(x,y,last);y-=9*mm
    c.setFillColor('#12302f');c.setFont('corps',10);c.drawString(x,y,n);c.setFont('gras',10);c.drawRightString(x+88*mm,y,str(p));c.setStrokeColor('#cddad6');c.setLineWidth(.6);c.line(x,y-1.2*mm,x+88*mm,y-1.2*mm);c.linkAbsolute('',f'p{i}',(x,y-2*mm,x+88*mm,y+5*mm)) if 0 else None
    y-=4.1*mm;pages.append(p);p+=len(r.pages)
    assert y>20*mm
car=PdfReader('../carnet-reglage-machines.pdf');y-=5*mm;c.setFillColor('#a8480a');c.setFont('titre',18);c.drawString(x,y,'Machines');y-=9*mm;c.setFillColor('#12302f');c.setFont('corps',12);c.drawString(x,y,'Machines et bois sec');c.setFont('gras',12);c.drawRightString(x+88*mm,y,str(p));c.line(x,y-1.2*mm,x+88*mm,y-1.2*mm);p+=len(car.pages)
assert y>25*mm
c.setFillColor('#54706d');c.setFont('corps',9.5)
for k,t in enumerate(["Cotes calculées, jamais essayées en atelier : relire le plan et faire un montage à blanc avant de coller.","Bois compté pour des planches de 2000 × 200 mm, dans l'essence conseillée pour chaque projet."]): c.drawString(14*mm,(17-k*5)*mm,t)
c.save();w=PdfWriter();w.append(PdfReader(io.BytesIO(b.getvalue())))
for (i,n,r),q in zip(f,pages): w.append(r,outline_item=n)
w.append(car,outline_item='Machines et bois sec')
s=io.BytesIO();c=canvas.Canvas(s,pagesize=A4)
for i in range(1,p):
    if i>2: c.setFont('gras',9.5);c.setFillColor('#a8480a');c.drawCentredString(W/2,7.6*mm,str(i))
    c.showPage()
c.save();o=PdfReader(io.BytesIO(s.getvalue()))
for i,pg in enumerate(w.pages): pg.merge_page(o.pages[i])
w.compress_identical_objects(remove_identicals=True,remove_orphans=True)
w.write('../cahier-atelier-84-projets.pdf');print(p-1,'pages')
