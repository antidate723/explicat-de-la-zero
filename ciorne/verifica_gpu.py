"""Reproduce exemplul paginii gpu.md. Rulează cu python3 verifica_gpu.py."""
from math import cos, sin, radians, sqrt, isclose, prod, ceil, floor
from pathlib import Path
import re
from xml.etree import ElementTree as ET

def show(label, *values):
    print(label, *values)

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    x,y,z=a
    u,v,w=b
    return y*w-z*v,z*u-x*w,x*v-y*u

def mix(weights, points):
    return tuple(dot(weights,col) for col in zip(*points))

def edge(a,b,p):
    x,y=sub(b,a)
    u,v=sub(p,a)
    return x*v-y*u

def close(a,b):
    assert isclose(a,b,abs_tol=1e-9), (a,b)

W,H,f,hz=640,360,180,60
show("A",ord("A"),format(ord("A"),"08b"),2**6+2**0)
show("cadru",1000/hz,W*H,W*H*hz)
c,s=cos(radians(30)),sin(radians(30))
V=[(-1,-1,3),(1,-1,3),(0,1,3)]
T=[(c*x+s*(z-3),y,3-s*x+c*(z-3)) for x,y,z in V]
show("rotație",c,s,T,mix([1/3]*3,T),1+3*s,3*c+s)
n,F=1,9
k=F/(F-n)
def depth(z):
    return k*(1-n/z)
def screen(v):
    x,y,z=v
    return W/2+f*x/z,H/2-f*y/z
S=list(map(screen,T))
A,B,C=S
P=(350.5,200.5)
show("proiecție",f/(W/2),k,S,list(map(lambda p:depth(p[2]),T)))
D=edge(A,B,C)
E=[edge(a,b,P) for a,b in [(B,C),(C,A),(A,B)]]
lam=[e/D for e in E]
show("muchii",sub(B,A),sub(P,A),sub(B,A)[0]*sub(P,A)[1],sub(B,A)[1]*sub(P,A)[0],D,E,lam)
q=[l/p[2] for l,p in zip(lam,T)]
Q=sum(q)
w=[a/Q for a in q]
M=mix(w,T)
show("ponderi",q,Q,w,M,depth(M[2]),depth(4))
close(sum(lam),1)
close(1/Q,M[2])
close(dot(lam,[depth(v[2]) for v in T]),depth(M[2]))
for a,b in zip(screen(M),P): close(a,b)
uv=[(0,0),(1,0),(.5,1)]
u,v=mix(w,uv)
show("uv",mix(lam,uv),u,v)
colors=[(.2,.2,.4),(.8,.4,.2),(.4,.6,.8),(1,.8,.6)]
rows=[mix((1-u,u),colors[i:i+2]) for i in (0,2)]
albedo=mix((1-v,v),rows)
show("filtru",rows,albedo)
N=(-s,0,-c)
L=(0,0,-1)
R=sub([2*dot(N,L)*x for x in N],L)
eye=tuple(-x/sqrt(dot(M,M)) for x in M)
spec=max(0,dot(R,eye))**8
show("lumină",cross(sub(T[1],T[0]),sub(T[2],T[0])),R,eye,dot(R,eye),spec)
def encode(x):
    return 12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055
for visible in (1,0):
    gain=.1+visible*.8*c
    rgb=[a*gain+visible*.2*spec for a in albedo]
    out=[255*encode(x) for x in rgb]
    show("culoare",visible,gain,rgb,out,list(map(round,out)))
d=((P[0]-W/2)/f,(H/2-P[1])/f,1)
a=dot(d,d)
b=-4
g=4-.5**2
disc=b*b-4*a*g
show("sferă",d,a,b,g,disc,[(-b+i*sqrt(disc))/(2*a) for i in (-1,1)])
e1,e2=sub(T[1],T[0]),sub(T[2],T[0])
p=cross(d,e2)
h=tuple(-x for x in T[0])
r=cross(h,e1)
det=dot(e1,p)
nums=dot(h,p),dot(d,r),dot(e2,r)
show("rază",e1,e2,p,h,r,det,nums,[x/det for x in nums])
for x,y in zip(nums,(w[1],w[2],M[2])): close(x/det,y)
