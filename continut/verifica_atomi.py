"""Recalculează exemplele și controlează pagina. --figuri inserează desenele."""
from math import pi, exp, sqrt, cos, sin, acos, radians, degrees, log10
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

# Intrări SI și CODATA, la precizia folosită aici
h,c,e,NA=6.62607015e-34,299792458,1.602176634e-19,6.02214076e23
me,mp,k=9.109383714e-31,1.672621926e-27,8.987551786e9
hb=h/(2*pi)
mu=me*mp/(me+mp)
b=hb**2/(mu*k*e**2)
E=k*e**2/(2*b)
R=E/(h*c)
M=2*1.0080+15.999
D,r0,a=4.75,.741,1.94
def V(r):
    return D*((1-exp(-a*(r-r0)))**2-1)
def F(r):
    u=exp(-a*(r-r0))
    return 2*a*D*u*(u-1)
K=2*D*a*a*e*1e20
nu=sqrt(K/(mp/2))/(2*pi)
angle=104.5
L=.958
t=radians(angle/2)
A,B,C=5.08354,1663.125,-45.622
def boiling(p):
    return B/(A-log10(p))-C
def pressure(T):
    return 10**(A-B/(T+C))
def report(label,*values):
    print(label,*(f'{x:.11g}' for x in values))
report('masă',mp/me, M, M/NA, NA*3,NA*10, .999*1.007825+.001*2.014102)
report('atom',hb,mu,k*e**2/e*1e10,b,b*2,1e-3/(2*b),E/e,2*E/e,R)
report('Balmer',E/e/4,E/e/9,E/e*5/36, R*5/36,36/(5*R),c*R*5/36,E*5/36,4/R,16/(3*R))
report('nor',exp(-2),4*exp(-2),4*exp(-4),4*exp(-2)*.01)
report('O',5*.35+2*.85,8-5*.35-2*.85,4*b/4.55,E/e*4.55**2/4)
for r in [.5,r0,.9,1,1.5,2]:
    report('Morse',r,r-r0,exp(-a*(r-r0)),V(r),F(r),F(r)*e*1e10)
report('vibrație',D*e*NA/1000,K,nu,h*nu/e,h*nu/(2*e),D-h*nu/(2*e))
report('apă',degrees(acos(-1/3)),degrees(acos(-1/3))-angle,angle/2,sin(t),cos(t),2*L*sin(t),L*cos(t),2*.33*L*cos(t),2*.33*L*cos(t)*e*1e-10)
report('NaCl',244/2,496-349,107+496+122-349,107+496+122-349+411)
for p in [1,.8]:
    report('fierbere',p,log10(p),boiling(p),boiling(p)-273.15,pressure(boiling(p)))
report('presiuni',pressure(350),pressure(370),pressure(373))

# Coordonate în unitățile viewBox. Fiecare grafic este regenerabil.
def line(x,y,X,Y,cls='ajutor'):
    return f'<line class="{cls}" x1="{x:.2f}" y1="{y:.2f}" x2="{X:.2f}" y2="{Y:.2f}"/>'

def label(x,y,s):
    return f'<text class="centru" x="{x:.2f}" y="{y:.2f}">{s}</text>'

def dot(x,y,r=5,cls='plin'):
    return f'<circle class="{cls}" cx="{x:.2f}" cy="{y:.2f}" r="{r}"/>'

def curve(f,lo,hi,cls='linie',n=120):
    pts=[f(lo+(hi-lo)*i/n) for i in range(n+1)]
    return '<path class="'+cls+'" d="M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'"/>'

def figure(title,height,parts):
    return '\n'.join(['```svg', f'<svg viewBox="0 0 640 {height}" role="img" aria-label="{title}">',
                      *parts,'</svg>', '```'])

def ro(x,d):
    return f'{x:.{d}f}'.replace('.',',').replace('-','−')

def figures():
    out={}
    # w = lățimea încercată / lățimea optimă
    X=lambda w:70+170*w
    Y=lambda w:112-100*(1/w**2-2/w)
    parts=[label(320,22,'Energia în unități de 13,5983 eV'),
           line(70,34,70,234),line(70,112,600,112),label(42,117,'0'),
           line(70,212,X(1),212,'ajutor punctat'),label(42,217,'−1'),
           curve(lambda w:(X(w),Y(w)),.44,3.1),dot(X(1),Y(1))]
    for w,s in [(.5,'b/2'),(1,'b'),(2,'2b'),(3,'3b')]:
        parts.extend([line(X(w),Y(w),X(w),238,'ajutor punctat'),label(X(w),258,s)])
    out['ATOM']=figure('Energia hidrogenului în funcție de lățimea încercată are minimul la b',305,
                       parts+[label(320,289,'Lățimea încercată')])
    Y=lambda n:45+215*4/n**2
    parts=[label(320,22,'Energia hidrogenului în eV'),line(150,45,585,45,'ajutor punctat'),
           label(76,50,'0'),label(530,72,'prag liber')]
    for n in (2,3,4):
        y=Y(n)
        parts.extend([line(150,y,585,y,'linie'),label(76,y+5,ro(-E/e/n**2,3)),label(112+500,y+5,str(n))])
    for n,x in [(3,245),(4,435)]:
        y=Y(2)
        parts.extend([line(x,Y(n),x,y,'linie2'),line(x-7,y-12,x,y,'linie2'),line(x+7,y-12,x,y,'linie2'),
                      label(x,290,ro(1e9/(R*(1/4-1/n**2)),2)+' nm')])
    out['BALMER']=figure('Coborârile de la nivelurile 3 și 4 la 2 dau două linii Balmer',306,parts)
    X=lambda w:66+131*w
    parts=[label(320,22,'Densitate locală raportată la valoarea centrală'),
           line(66,46,66,246),line(66,246,605,246),label(40,51,'1'),label(40,251,'0'),
           curve(lambda w:(X(w),246-200*exp(-2*w)),0,4),
           curve(lambda w:(X(w),246-200*4*w*w*exp(-2*w)),0,4,'linie2 punctat'),
           dot(X(1),246-800*exp(-2),5,'plin2'),
           line(X(1),246-800*exp(-2),X(1),246,'ajutor punctat'),
           label(410,91,'Punctat · probabilitate pe unitate de r/b')]
    for w in range(5):
        parts.append(label(X(w),270,str(w)))
    out['NOR']=figure('Densitatea locală scade, iar distribuția radială are maxim la r egal cu b',308,
                      parts+[label(320,297,'Distanța r/b')])
    X=lambda r:70+220*r
    Y=lambda r:88-34*V(r)
    parts=[label(320,22,'Energia moleculei H₂ în eV'),line(70,34,70,274),line(70,88,606,88),
           label(42,93,'0'),label(36,Y(r0)+5,ro(-D,2)),line(70,Y(r0),X(r0),Y(r0),'ajutor punctat'),
           curve(lambda r:(X(r),Y(r)),.35,2.4,n=205),dot(X(r0),Y(r0))]
    for r in (r0,1,1.5,2):
        parts.extend([line(X(r),Y(r),X(r),275,'ajutor punctat'),label(X(r),296,ro(r,3 if r==r0 else 1))])
    out['MORSE']=figure('Potențialul Morse crește abrupt la comprimare și tinde spre zero la separare',335,
                        parts+[label(320,323,'Distanța dintre nuclee în Å')])
    dx,dy=230*sin(t),230*cos(t)
    y=48+dy
    parts=[line(320,48,320,y,'ajutor punctat'),line(320-dx,y,320+dx,y,'ajutor punctat'),
           curve(lambda u:(320+59*sin(u),48+59*cos(u)),-t,t,n=48),
           dot(320,48,13),label(320,24,'O'),label(383,128,'104,5°'),
           label(279,163,'z'),label(320,247,'H–H = '+ro(2*L*sin(t),3)+' Å')]
    for sign in (-1,1):
        x=320+sign*dx
        parts.extend([line(320,48,x,y,'linie'),dot(x,y,10,'plin2'),label(x,y+33,'H'),
                      label(320+sign*166,95,ro(L,3)+' Å')])
    out['APA']=figure('Bisectoarea unghiului H–O–H împarte molecula în două triunghiuri dreptunghice',267,parts)
    return out

page=Path(__file__).with_name('atomi.md')
doc=page.read_text(encoding='utf-8')
drawings=figures()
svg_pattern=r'```svg\n(.*?)\n```'
if sys.argv[1:]==['--figuri']:
    for key,block in drawings.items():
        marker='@'+key+'@'
        if marker in doc:
            assert doc.count(marker)==1
            doc=doc.replace(marker,block)
    assert len(re.findall(svg_pattern,doc,re.S))==len(drawings)
    blocks=iter(drawings.values())
    doc=re.sub(svg_pattern,lambda match:next(blocks),doc,flags=re.S)
    page.write_text(doc,encoding='utf-8')

# Verifică fiecare desen împotriva formulelor, inclusiv după editări manuale.
svgs=re.findall(svg_pattern,doc,re.S)
assert len(svgs)==len(drawings)
for xml,expected in zip(svgs,drawings.values()):
    assert xml==expected.split('\n',1)[1].rsplit('\n',1)[0]
    root=ET.fromstring(xml)
    assert root.tag=='svg' and root.get('role')=='img' and root.get('aria-label')
    _,_,width,height=map(int,root.get('viewBox').split())
    assert width==640
    boxes=[]
    for node in root:
        assert set(node.get('class').split())<=set('linie linie2 ajutor punctat plin plin2 plin3 fond mic centru'.split())
        assert not set(node.attrib)&{'style','id','fill','stroke','href'}
        if node.tag=='text':
            x,y=float(node.get('x')),float(node.get('y'))
            w=len(node.text)*9/2
            assert w<=x<=width-w and 16<=y<=height-4,node.text
            for X,Y,W in boxes:
                assert abs(x-X)>=w+W or abs(y-Y)>=20,node.text
            boxes.append((x,y,w))
        if node.tag=='path':
            for x,y in re.findall(r'(-?[\d.]+) (-?[\d.]+)',node.get('d')):
                assert 0<=float(x)<=width and 0<=float(y)<=height,(x,y)

body=re.sub(svg_pattern,'',doc,flags=re.S)
assert len(re.findall(r'^# ',body,re.M))==1
sections=list(map(int,re.findall(r'^## (\d+)\. ',body,re.M)))
assert 10<=len(sections)<=14 and sections==list(range(1,len(sections)+1))
assert sorted(re.findall(r'^\[\[DEMO:(\w+)\]\]$',body,re.M))==['electroni','legatura2','orbital']
assert body.count('[[DEMO:')==3 and not re.search(r'@[A-Z]+@',body)
for block in re.findall(r'```text\n(.*?)```',body,re.S):
    for row in block.splitlines():
        assert len(row)<=72,row
assert body.count(r'\(')==body.count(r'\)') and body.count(r'\[')==body.count(r'\]')
words=len(body.split())
assert 8000<=words<=11000,words

# Valorile de intrare sunt constante, măsurători sau ipoteze, nu rezultate.
plain=body.replace('{,}',',').replace(r'\,','').replace('−','-')
def check(value,places,section):
    chapter=plain.split(f'## {section}. ',1)[1].split('\n## ',1)[0]
    number=ro(value,places).replace('−','-')
    assert re.search(r'(?<!\d)'+re.escape(number)+r'(?!\d)',chapter),(section,number)

for section,values in {
    2:[((999*1.007825+2.014102)/1000,6),(M,3),(M/NA*1e23,5)],
    3:[(k*e*1e10,3),(mp/me,2),(mu*1e31,5),(hb*1e34,5),(b*1e11,5),
       (b*1e10,6),(-E/e,4),(-2*E/e,3),(E/e,3),(2*b*1e10,3),(1e-9/(2*b),2)],
    4:[(R,0),(-E/e/9,5),(-E/e/4,5),(E/e*5/36,5),(36e7/(5*R),5),
       (36e9/(5*R),2),(c*R*5/36/1e14,5),(E*5/36*1e19,5),(16e9/(3*R),2),(4e9/R,2)],
    5:[(exp(-2),4),(4*exp(-2)*.01,5),(4*exp(-2),3)],
    6:[(5*.35,2),(2*.85,2),(5*.35+2*.85,2),(8-5*.35-2*.85,2),
       (4*b*1e10/4.55,3),(E/e*4.55**2/4,2),(3.44-2.20,2)],
    7:[(1-r0,3),(exp(-a*(1-r0)),5),(V(1),3),(V(1)+D,3),(D*e*NA/1000,2),
       (K,0),(nu/1e14,4),(h*nu/(2*e),4),(D-h*nu/(2*e),2)],
    8:[(degrees(acos(-1/3)),2),(degrees(acos(-1/3))-angle,2),(angle/2,2),
       (sin(t),5),(2*L*sin(t),3),(L*cos(t),3)],
    9:[(2*.33,2),(cos(t),5),(2*.33*L*cos(t),4),(2*.33*L*cos(t)*e*1e20,2),(2**6,0)],
    10:[(pressure(350),4),(pressure(370),4),(log10(.8),5),
        *((v,d) for p in (1,.8) for v,d in [(boiling(p),2),(boiling(p)-273.15,2)])],
    11:[(496-349,0),(107+496+244/2-349,0),(-411-107-496-244/2+349,0),(E/e*5/36,5)],
    12:[(3*NA/1e24,3),(10*NA/1e24,3),(b*1e10,6),(36e9/(5*R),2),(r0,3),(-D,2),
        (L,3),(angle,1),(L*cos(t),3),(2*.33*L*cos(t)*e*1e20,2),(boiling(1)-273.15,2)]
}.items():
    for value,places in values:
        check(value,places,section)

for r in (.5,r0,1,1.5,2):
    force=('+' if F(r)>0 else '')+ro(F(r),3) if F(r) else '0'
    row='| '+' | '.join([ro(r,3),ro(exp(-a*(r-r0)),4),ro(V(r),3),force])+' |'
    assert row in body,row
    dr=1e-6
    assert abs(F(r)+(V(r+dr)-V(r-dr))/(2*dr))<1e-7
for p in (1,.8):
    assert 344<=boiling(p)<=373 and abs(pressure(boiling(p))-p)<1e-12
assert abs(hb**2/(2*mu*(b/2)**2)-k*e**2/(b/2))<1e-30
assert abs((b/2)**2/(2*(b/2)**3)-1/b)<1e-4
assert [(n-l-1) for n in (2,3) for l in range(n)]==[1,0,2,1,0]
assert [2*(2*l+1) for l in range(4)]==[2,6,10,14]
assert [2*sum(2*l+1 for l in range(n)) for n in range(1,5)]==[2,8,18,32]
assert sum([2,2+6,2+6,2+10+6])==36
assert 24-18==5+1==4+2 and 29-18==10+1==9+2
assert 16-8==2+2+4==8 and 6+2==8 and 8+2==10
assert 6-4-4/2==1-2/2==0 and 4*0.5**2==1
assert [(nl-na)/2 for nl,na in [(2,0),(1,0),(1,1)]]==[1,.5,0]
corners=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
for i,v in enumerate(corners):
    assert sum(x*x for x in v)==3
    for w in corners[:i]:
        assert sum((x-y)**2 for x,y in zip(v,w))==8
        assert (1+sum(x*y for x,y in zip(v,w)))/4==0
assert abs(2*L**2*(1-cos(2*t))-(2*L*sin(t))**2)<1e-12
assert abs(cos(radians(180/2)))<1e-12
assert 4+2==6 and 2*(2+1)==6
assert [round(-2*cos(m*pi/3),12) for m in (1,2)]==[-1,1]
assert 2-(-2)==4
print(f'OK · {len(sections)} secțiuni · {words} cuvinte separate prin spații fără SVG · {len(svgs)} figuri · 3 demonstrații')
