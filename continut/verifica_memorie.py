"""Recalculează exemplele din memorie.md cu aritmetică exactă."""
from fractions import Fraction as F
from pathlib import Path
import re
import xml.etree.ElementTree as ET

def verifica(obtinut, asteptat):
    if obtinut != asteptat:
        raise AssertionError((obtinut, asteptat))

verifica(F(33,10)/10000, F(33,100000))
verifica(F(33,100000)*1000, F(33,100))
verifica([2**i for i in reversed(range(8))], [128,64,32,16,8,4,2,1])
verifica([2**i for i in (4,7,8,10)], [16,128,256,1024])
prefix = 'Aă🙂'.encode()
verifica(list(map(ord,'Aă🙂')), [65,259,128578])
verifica(prefix.hex(), '41c483f09f9982')
verifica([f'{v:08b}' for v in prefix], '01000001 11000100 10000011 11110000 10011111 10011001 10000010'.split())
verifica([divmod(n,64) for n in (259,128578,2009,31)], [(4,3),(2009,2),(31,25),(0,31)])
verifica([7,5+6,4+6+6,3+6*3],[7,11,16,21])
fisier = prefix + b'x'*(10000-len(prefix))
n = len(fisier)
verifica((len(prefix),n-len(prefix),n), (7,9993,10000))
verifica([int.from_bytes(bytes([x]),'big',signed=True) for x in (196,253,254,255,0,1,2,128,127)], [-60,-3,-2,-1,0,1,2,-128,127])
verifica((65+196,(65+196)%256,255+1), (261,5,256))
verifica(divmod(n,256),(39,16))
verifica((39*256,n.to_bytes(2,'little').hex(),n.to_bytes(2,'big').hex()), (9984,'1027','2710'))
gresit = int.from_bytes(n.to_bytes(2,'little'),'big')
verifica((gresit,n-gresit),(4135,5865))
K=2**10
capacitati=[256,32*K,K**2,16*K**2,16*K**3,512*10**9]
latente=[F(1,2),1,4,15,80,100*1000]
verifica(latente[-1]//latente[-2],1250)
def grupe(n,g):
    return (n+g-1)//g
linii=grupe(n,64)
verifica((divmod(n-1,64),linii,n%64),((156,15),157,16))
verifica((F(n+linii*80,n),1+80),(F(2256,1000),81))

# Capacități în fF, tensiuni în V, sarcini în fC.
c,b=10,90
v=F(11,10)
ref=v/2
def impartire(u):
    return (c*u+b*ref)/(c+b)
verifica((ref,c*v,b*ref,c*v+b*ref),(F('0.55'),11,F('49.5'),F('60.5')))
verifica([impartire(u) for u in (v,0,ref)], [F('0.605'),F('0.495'),ref])
verifica([(impartire(u)-ref)*1000 for u in (v,0,F('0.66'))], [55,-55,11])
verifica((c*impartire(v), b*impartire(v), c*(v-impartire(v))), (F('6.05'),F('54.45'),F('4.95')))
verifica((impartire(impartire(v))-ref)*1000,F('5.5'))
verifica((2*2+2,64*8,64*8*6),(6,512,3072))
verifica([1-(1-x) for x in (0,1)],[0,1])
verifica(F(9,10),F('0.9'))
timpi=[14*2,14,14*3]
verifica((timpi,sum(timpi)),([28,14,42],84))
rata=5600*10**6
debit=rata*2*32//8
verifica((rata//2,debit,debit//2),(2800000000,44800000000,22400000000))
verifica((linii*64,linii*64-n,linii*64//8),(10048,48,1256))
verifica(round(F(linii*64*10**9,debit),3),F('224.286'))
def sindrom(cod):
    s=0
    for i,bit in enumerate(cod,1):
        if bit=='1':
            s ^= i
    return s
def hamming(date):
    a,b,c,d=map(int,date)
    return ''.join(map(str,(a^b^d,a^c^d,a,b^c^d,b,c,d)))
def schimba(cod,i):
    return cod[:i-1]+str(1-int(cod[i-1]))+cod[i:]
verifica([2**r >= 4+r+1 for r in range(4)], [False]*3+[True])
for x in range(16):
    cod=hamming(f'{x:04b}')
    verifica(sindrom(cod),0)
    for i in range(1,8):
        alterat=schimba(cod,i)
        verifica(sindrom(alterat),i)
        verifica(schimba(alterat,i),cod)
cod=hamming('0100')
verifica((cod, hamming('0001'),schimba(cod,6),sindrom(schimba(schimba(cod,6),3))),('1001100','1101001','1001110',5))
verifica([sum(int(schimba(cod,6)[i-1]) for i in range(1,8) if i & m) for m in (4,2,1)],[3,1,2])
for bits,etape in enumerate([2,4,8,16],1):
    verifica(2**bits,etape)
    verifica(F(4,etape),[2,1,F('0.5'),F('0.25')][bits-1])
verifica((F('1.5')-1,2-F('1.5')), (F('0.5'),F('0.5')))
pagina=16*K
bloc=256*pagina
unitate=4*K
cate=grupe(n,unitate)
verifica((pagina,bloc,bloc//K**2,pagina*8//2),(16384,4194304,4,65536))
verifica((cate,divmod(n,unitate),cate*unitate,cate*unitate-n,pagina-cate*unitate),(3,(2,1808),12288,2288,4096))
verifica((divmod(n-1,unitate),divmod(400,4),400+cate-1), ((2,1807),(100,0),402))
verifica((4*4,4-1,4-3,1+3),(16,3,1,4))
verifica((F(pagina,n),F(pagina,cate*unitate)),(F('1.6384'),F(4,3)))
verifica((6000//60,1000//(6000//60),1000//(6000//60)//2), (100,10,5))
verifica((2*unitate,pagina//unitate,400+pagina//unitate-1),(8192,4,403))
verifica([format(i,'03b') for i in range(1,8)],'001 010 011 100 101 110 111'.split())
verifica([2**i-1 for i in range(1,5)],[1,3,7,15])
verifica([f'{65:08b}'[i:i+2] for i in range(0,8,2)],['01','00','00','01'])
verifica((4+1,2**2,4+2+1,2**3,4+3+1),(5,4,7,8,8))
verifica((c+b,c,impartire(F('0.66'))-ref),(100,10,F('0.011')))
verifica((F(1,10**15)*10*v*10**15,F(1,10**9)*1000),(11,F(1,10**6)))
verifica((32//8,64//8,debit//10**8), (4,8,448))
verifica((10**9,10**6,10**3),(1000000000,1000000,1000))
for i in range(3):
    start=i*unitate
    stop=min(n,start+unitate)
    verifica((start,stop-1,stop-start,400+i),
             [(0,4095,4096,400),(4096,8191,4096,401),(8192,9999,1808,402)][i])
for p in range(n):
    q,r=divmod(p,unitate)
    verifica(fisier[q*unitate:(q+1)*unitate][r],fisier[p])

pierdere=c*(v-F('0.66'))
verifica(pierdere,F('4.4'))
verifica([pierdere*10**3/10**15/(F(i,10)/10**12) for i in [1,2]],[44,22])
verifica(16*7,112)
verifica(2**10*2**10,1048576)
verifica([divmod(a,16) for a in (65,196,39,16)],[(4,1),(12,4),(2,7),(1,0)])
verifica([2**i for i in (0,4,8,12,16)],[1,16,256,4096,65536])
verifica(65536+15*4096+6*256+4*16+2,128578)
verifica([F(4,i) for i in [2,4,8,16]],[2,1,F(1,2),F(1,4)])
verifica((4*2,4*4,4*4-4*3),(8,16,4))
# Verificări editoriale și geometrie pentru figurile rectilinii.
text=Path(__file__).with_name('memorie.md').read_text(encoding='utf-8')
verifica(text.count('\n# ')+int(text.startswith('# ')),1)
verifica(re.findall(r'^## (\d+)\. ',text,re.M),list(map(str,range(1,15))))
verifica(re.findall(r'^\[\[DEMO:(\w+)\]\]$',text,re.M),['litera','dram','ssd'])
verifica(text.count('[[DEMO:'),3)
for a,b in [(r'\(',r'\)'),(r'\[',r'\]')]:
    verifica(text.count(a),text.count(b))
for schema in re.findall(r'^```text\n(.*?)\n```',text,re.M|re.S):
    for line in schema.splitlines():
        if len(line)>72:
            raise ValueError(line)
figuri=re.findall(r'^```svg\n(.*?)\n```',text,re.M|re.S)
verifica(len(figuri),7)
clase=set('linie linie2 ajutor punctat plin plin2 plin3 fond mic centru'.split())
for svg in figuri:
    root=ET.fromstring(svg)
    verifica(root.tag,'svg')
    verifica(root.get('role'),'img')
    verifica(bool(root.get('aria-label')),True)
    x0,y0,w,h=map(int,root.get('viewBox').split())
    verifica((x0,y0,w),(0,0,640))
    cutii=[]
    def inspecteaza(el,mostenite):
        stil=set(el.get('class','').split())|mostenite
        verifica(stil-clase,set())
        verifica(set(el.attrib)&set('style fill stroke script id href'.split()),set())
        verifica(el.tag in ('svg','g','rect','circle','path','text'),True)
        if el.tag=='text':
            x,y=int(el.get('x')),int(el.get('y'))
            lung=len(el.text)*(7.5 if 'mic' in stil else 9)
            x-=lung/2 if 'centru' in stil else 0
            sus=y-(13 if 'mic' in stil else 16)
            if x<0 or x+lung>w or sus<0 or y+3>h:
                raise ValueError(el.text)
            for a,b,c,d,alt in cutii:
                if x<c and x+lung>a and sus<d and y+3>b:
                    raise ValueError((alt,el.text))
            cutii.append((x,sus,x+lung,y+3,el.text))
        for copil in el:
            inspecteaza(copil,stil)
    inspecteaza(root,set())
cuvinte=len(re.sub(r'```.*?```','',text,flags=re.S).split())
verifica(8000<=cuvinte<=11000,True)
print(f'OK: {cuvinte} cuvinte în afara blocurilor de cod, 14 secțiuni, 7 figuri, 3 demonstrații, calcule și 112 erori simple verificate.')
