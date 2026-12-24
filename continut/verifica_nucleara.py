"""Recalculează exemplele și verifică figurile din nucleara.md. Python 3."""
from math import log, exp, sqrt, pi, isclose
from pathlib import Path
import re
import xml.etree.ElementTree as ET

# NIST, CODATA 2022. Mase în u, energie în MeV.
h, neutron, u, c, e, NA = 1.00782503223, 1.00866491606, 1.66053906892e-27, 299792458, 1.602176634e-19, 6.02214076e23
unit = u*c*c/(1e6*e)
masses = [(56,26,55.93493633),(235,92,235.0439301)]
def terms(a,z):
    return (15.75*a,-17.8*a**(2/3),-.711*z*(z-1)/a**(1/3),
            -23.7*(a-2*z)**2/a,11.18/sqrt(a)*((a-z)%2==0 and 1 or -1) if a%2==0 else 0)

def binding(a,z):
    return sum(terms(a,z))/a

def best(a):
    return max(binding(a,z) for z in range(a+1))

T=8.02
day=24*60**2
rate=log(2)/(day*T)
act=400e6
pop=act/rate
fuel=6*.04
atoms=fuel/masses[1][2]*NA
q=200e6*e
heat=atoms*.5*q
electric=heat*.33
def numbers():
    print('u, c², MeV',u*c*c,c*c,unit)
    for a,z,m in masses:
        n=a-z
        free=z*h+n*neutron
        b=(free-m)*unit
        print(a,n,1.2*a**(1/3),z*h,n*neutron,free,free-m,b,b/a,b*1e6*e)
        print(terms(a,z),sum(terms(a,z)),binding(a,z),sum(terms(a,z))-b,
              a/(2+.711*a**(2/3)/(2*23.7)))
    print('ray', (235/56)**(1/3),235/56,4*pi*1.2**3/3)
    print('decay',day,T*day,log(2),rate,pop,log(2)/T,1-exp(-log(2)/T))
    for i in range(5):
        print(i,i*T,act/2**i,pop/2**i,400/2**i)
    print('limits',[(j,(1-log(2)/j)**j) for j in (1,2,10,100,1000)])
    print('carbon',-5730*log(.25)/log(2))
    print('chain',400*log(2)/2,400*(1-log(2))/2)
    print('dose',pop/2*.1e6*e,pop/2*.1e6*e/.5)
    print('count',act*1e-5,act*1e-5/2,1/sqrt(act*1e-5))
    print('reactor',fuel,atoms,atoms*.5,q,heat,heat/3.6e6,electric,electric/3.6e6,heat/c**2, electric/3.6e6/24)
    for k in (.98,1,1.02):
        print(k,[1000*k**i for i in (0,1,2,10,25,50)])
    print('lawson',12*10000/(1e-22*3.5e6),12*10000/(1e-22*3.5e6)/1e20)
    print('fusion',17.6-3.5,3.5/17.6)
    assert isclose(unit,931.49410372,rel_tol=1e-9)
    assert isclose(exp(-rate*T*day),.5)
    assert 8.7 < binding(56,26) < 8.9

def curve(points,cls='linie'):
    return '<polyline class="'+cls+'" points="'+','.join(f'{x:.2f},{y:.2f}' for x,y in points)+'"/>'

def plots():
    return [
        curve((60+2.2*a,310-30*best(a)) for a in range(12,251)),
        curve((60+1.3*i,270-220*2**(-i/100)) for i in range(401)),
        curve((60+1.3*i,270-220*log(2)*i/100*2**(-i/100)) for i in range(401)),
        *[curve(((60+10*i,310-.1*1000*k**i) for i in range(51)),cl)
          for k,cl in ((.98,'linie'),(1,'ajutor'),(1.02,'linie2'))]
    ]

def verify():
    doc = Path(__file__).with_name('nucleara.md').read_text(encoding='utf-8')
    figures = re.findall(r'^\x60{3}svg\n(.*?)^\x60{3}', doc, re.M | re.S)
    prose = re.sub(r'\x60{3}.*?\x60{3}', '', doc, flags=re.S)
    assert 8000 <= len(prose.split()) <= 11000
    assert len(re.findall('^# ', doc, re.M)) == 1
    assert re.findall(r'^## (\d+)\. ',doc,re.M) == list(map(str,range(1,15)))
    assert sorted(re.findall(r'^\[\[DEMO:(\w+)\]\]$',doc,re.M)) == [
        'dezintegrare','legatura','reactor']
    assert doc.count('[[DEMO:') == 3 and 'PLOT' not in doc
    for block in re.findall(r'\x60{3}text\n(.*?)\x60{3}',doc,re.S):
        assert all(len(line)<=72 for line in block.splitlines())
    assert 3 <= len(figures) <= 7
    assert re.findall(r'<polyline [^>]+/>',doc) == plots()
    for fig in figures:
        root = ET.fromstring(fig)
        assert root.tag=='svg' and root.get('role')=='img' and root.get('aria-label')
        x,y,w,height=map(int,root.get('viewBox').split())
        assert (x,y,w)==(0,0,640)
        labels=[]
        for el in root.iter():
            assert el.tag in {'svg','circle','path','text','polyline'}
            assert not set(el.attrib).intersection('style fill stroke id href'.split())
            classes=set(el.get('class','').split())
            assert classes <= set('linie linie2 ajutor punctat plin plin2 plin3 fond mic centru'.split())
            if el.tag=='polyline':
                coords=list(map(float,el.get('points').split(',')))
                assert len(coords)%2==0
                assert all(0<=v<=(height if i%2 else w) for i,v in enumerate(coords))
            if el.tag=='text':
                x,y=float(el.get('x')),float(el.get('y'))
                size,step=(13,7.5) if 'mic' in classes else (16,9)
                width=len(el.text)*step
                left=x-width/2 if 'centru' in classes else x
                right=left+width
                assert 0<=left<right<=w and size<=y<=height-3,el.text
                for l,r,t,b in labels:
                    assert right<=l or left>=r or y+3<=t or y-size>=b,el.text
                labels.append((left,right,y-size,y+3))

    # Uniformizăm spațiile miilor, virgula TeX și semnul minus din tabele.
    plain=prose.replace('{,}',',').replace(r'\,','').replace('−','-')
    plain=re.sub(r'(?<=\d) (?=\d{3}\b)','',plain)
    def check(value,places):
        token=f'{value:.{places}f}'.replace('.',',')
        assert re.search(r'(?<!\d)'+re.escape(token)+r'(?!\d)',plain),token

    check(unit,4)
    check(u*c*c*1e10,8)
    for a,z,m in masses:
        n=a-z
        radius=1.2*a**(1/3)
        check(radius,2)
        assert f'r="{10*radius:.2f}"' in figures[1]
        free=z*h+n*neutron
        for v in (z*h,n*neutron,free,free-m):
            check(v,8)
        b=(free-m)*unit
        check(b,2)
        check(b/a,3)
        assert f'cy="{310-30*b/a:.2f}"' in figures[2]
        for v in (*terms(a,z),sum(terms(a,z)),sum(terms(a,z))-b):
            if v: check(v,2)
        check(a/(2+.711*a**(2/3)/(2*23.7)),2)
    check(235/56,2)
    check((235/56)**(1/3),2)
    for v in (238-92,235-4,92-2,131-53,131-54,235+1):
        check(v,0)
    assert 235+1==144+90+2 and 92==56+36
    check(T*day,0)
    check(log(2),6)
    check(rate*day,6)
    check(rate*1e6,6)
    check(1-exp(-rate*day),5)
    check(pop/1e14,4)
    check(pop/2e14,4)
    for j in (1,2,10,100,1000):
        check((1-log(2)/j)**j,6)
    for i in range(5):
        if i: check(T*i,2)
        remaining=exp(-rate*i*T*day)
        check(act*remaining/1e6,0)
        check(400*remaining,0)
    check(-5730*log(.25)/log(2),0)
    check(400*log(2)/2,2)
    check(400*(1-log(2))/2,2)
    deposited=.1e6*e
    check(pop/2*deposited,3)
    check(pop/2*deposited/.5,2)
    check(act*deposited*1e6,2)
    for factor in (1,.5):
        check(act*factor*1e-5,0)
    assert isclose(exp(-2*log(2)),1/2**2)
    for k in (.98,1,1.02):
        row='| '+f'{k:.2f}'.replace('.',',')+' | '
        row+=' | '.join(f'{1000*k**i:,.0f}'.replace(',',' ') for i in (0,25,50))+' |'
        assert row in doc,row
    assert isclose(NA*u*1000,1,rel_tol=2e-9)
    check(fuel,2)
    check(atoms/1e20,4)
    check(atoms*.5/1e20,4)
    check(q*1e11,5)
    check(heat/1e9,3)
    check(heat/c**2*1e7,3)
    check(heat/c**2*1e6,3)
    check(electric/1e9,3)
    kwh=1000*60**2
    check(electric/kwh,0)
    check(electric/kwh/24,1)
    assert 2*(2+1)-2==4 and 2+3==4+1
    check(3.5+14.1,1)
    check(100*3.5/(3.5+14.1),0)
    threshold=12*10000/(1e-22*3.5e6)
    check(threshold/1e20,2)
    assert isclose(1e20**2/4*1e-22*3.5e6,3*1e20*10000/(threshold/1e20))
    print(f'OK: {len(prose.split())} cuvinte în afara blocurilor de cod, '
          f'{len(figures)} figuri, 3 demonstrații, calcule și curbe verificate.')

if __name__=='__main__':
    numbers()
    verify()
