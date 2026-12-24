"""Reproduce calculele paginii. Rulează cu python3 verifica_swm.py."""
from cmath import phase, rect
from itertools import product
from math import degrees, radians, atan2, sqrt, isclose

C, G, v = 20+10j, 50+50j, -20+10j
h, w, L = radians(30), radians(45), .06
rows = [(40,2300,.485,.55),(45,2350,.48,.58),
        (50.3,2400,.46,.62),(56.5,2450,.454,.66)]
def lookup(d):
    for a,b in zip(rows,rows[1:]):
        if d <= b[0]:
            t = max(0,(d-a[0])/(b[0]-a[0]))
            return tuple(x+t*(y-x) for x,y in zip(a[1:],b[1:]))
    return rows[-1][1:]

slope=max((b[-1]-a[-1])/(b[0]-a[0]) for a,b in zip(rows,rows[1:]))
print('local, viteza, omega, pas',v/rect(1,h),abs(v),w,C-v*.02,degrees(h-w*.02))
print('pante',[(b[-1]-a[-1])/(b[0]-a[0]) for a,b in zip(rows,rows[1:])],slope*abs(v))
def solve(t, offset, verbose=False):
    H=h+w*t
    r=rect(offset,H)
    P=C+v*t+r
    U=v+1j*w*r
    D=G-P
    def F(d):
        return abs(D-U*lookup(d)[2])
    d=abs(D)
    print('stare',t,offset,C+v*t,degrees(H),r,P,U,abs(U),d,degrees(phase(D)),degrees(phase(D)-H),U/(D/d),lookup(d))
    for k in range(20):
        if verbose and k<7: print('punct fix',k,d,lookup(d)[2],F(d))
        d=F(d)
    lo,hi=0,abs(D)+abs(U)*rows[-1][-1]+1
    n=0
    while hi-lo>1e-6 and n<60:
        m=(lo+hi)/2
        f=F(m)-m
        n+=1
        if verbose and (n<=6 or n>=25):print('bisectie',n,lo,hi,m,f)
        if f>0:lo=m
        else:hi=m
    assert abs(d-(lo+hi)/2)<1e-6 and abs(F(d)-d)<1e-9
    rpm,hood,T=lookup(d)
    V=G-U*T
    q=degrees(phase(V-P)-H)
    rel=(V-P)/T
    assert abs(P+(rel+U)*T-G)<1e-10
    print('solutie',d,rpm,hood,T,V,q,degrees(phase(V-P)),q-degrees(phase(D)-H),
          'viteze',rel,abs(rel),abs(D)/T,rel/(D/abs(D)),'toleranta',degrees(atan2(3,abs(D))),
          'depasire',d-56.5,'fractia',(d-50.3)/6.2,'deriva',U*T)
    return d,T,q,V

d,T,q,V=solve(0,0,True)
assert (round(d,3),round(T,5),round(q,3))==(54.480,.64697,7.985)
assert (round(V.real,3),round(V.imag,3))==(62.939,43.530)
for t,b in [(L,0),(0,-2.6),(L,-2.6),(.1,-2.6)]:
    result=solve(t,b)
    if t==L:
        assert tuple(round(result[i],3) for i in (0,2))==((57.896,4.917) if b else (55.111,3.940))
g=9.80665/.0254
z=20
uz=z/T+g*T/2
root=sqrt(uz**2-2*g*z)
print('zbor',g,uz,root,(uz-root)/g,(uz+root)/g,uz*T,g*T*T/2,abs(v)*T, G+v*T, v*lookup(50)[2]+G)
assert isclose((uz+root)/g,T)
a,j=40,100
x1=C.real+v.real*L
x2=x1+a*L**2/2
x3=x2+j*L**3/6
print('frana',x1,x2,x3,x3-x1,x3-x2,v.real+a*L,v.real+a*L+j*L**2/2,a*L,j*L**2/2)
dt=.02
print('zgomot',.02/dt,-2*.02/dt**2,dt/(dt+.04),dt/(dt+.1),-20+20*dt/(dt+.04),.04/dt,.1/dt)
X=[r[0]-45 for r in rows[:3]]
Y=[r[1]-2350 for r in rows[:3]]
sx,sy,sxx,sxy=sum(X),sum(Y),sum(x*x for x in X),sum(x*y for x,y in zip(X,Y))
B=(sxy-sx*sy/3)/(sxx-sx*sx/3)
A=(sy-B*sx)/3
print('regresie',sx,sy,sxx,sxy,sxx-sx*sx/3,A,B,[2350+A+B*x for x in X],2350+A+B*(d-45),lookup(50))
print('diverse',179-(-179),(-179-179+180)%360-180,56.5+2,155/240,1/240,45*L,70/1000)
plans=[]
for us in product((-600,0,600),repeat=3):
    q=w0=cost=0
    path=[]
    for k,u in enumerate(us,1):
        q+=w0*.1+u*.1**2/2
        w0+=u*.1
        if abs(w0)>300:break
        cost+=(q-(10+4*k))**2+(u/600)**2
        path.append((round(q,8),w0,round(cost,8)))
    else:plans.append((round(cost,8),us,path))
assert len(plans)==27
for plan in sorted(plans):print(plan)

assert min(plans)[:2]==(161,(600,600,-600))
assert len([p for p in plans if p[0]==161])==1
assert all(isclose(x,y,abs_tol=1e-8) for x,y in zip(lookup(57.896),rows[-1][1:]))
assert slope*abs(v)<1
assert isclose(x3,18.8756)
assert isclose(A*3+B*sx,sy,abs_tol=1e-10)
assert isclose(A*sx+B*sxx,sxy)
print('triunghi',G-C,abs(G-C)**2, phase(G-C)*180/3.141592653589793)
print('pas',v*L,G-C-v*L,5/5.3,rows[2][0]-45,56.5-50.3)
print('filtru, limite',1.5,.04,.10,30,90,60,80,5,.01,1e-6)
print('regresie pe randuri',[(x,y,x*x,x*y) for x,y in zip(X,Y)],sx/3,sx**2/3)
print('MPC',3**3,600*.1,600*.1**2/2,[10+4*k for k in range(1,4)])
print('costuri pe pas',[round((q-(10+4*k))**2+1) for k,(q,_,_) in enumerate(min(plans)[2],1)])
print('unghi brut',-179-179)
print('vector final',G-(C+v*L+rect(-2.6,h+w*L)),G-(C+v*L+rect(-2.6,h+w*L))-(v+1j*w*rect(-2.6,h+w*L))*.66)

# Verifică și transcrierea
from pathlib import Path
import re
page=Path(__file__).with_name('swm.md').read_text(encoding='utf-8')
assert re.findall(r'^\[\[DEMO:(\w+)\]\]$',page,re.M)==['swm','ordine','tabel','mpc']
assert len(re.findall(r'^# ',page,re.M))==1
assert re.findall(r'^## (\d+)\. ',page,re.M)==list(map(str,range(1,12)))
assert page.count(r'\(')==page.count(r'\)') and page.count(r'\[')==page.count(r'\]')
for block in re.findall(r'```text\n(.*?)\n```',page,re.S):
    assert max(map(len,block.splitlines()))<=72
print('Verificări trecute.')
