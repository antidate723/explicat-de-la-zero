"""Recalculează exemplele și controlează figurile din placa.md."""
from math import exp, log, isclose, sqrt
from pathlib import Path
import re
import xml.etree.ElementTree as ET

def check(name, value, expected):
    assert isclose(value, expected, rel_tol=0.00051, abs_tol=1e-12), (name, value, expected)
    print(f"{name}: {value:.10g}")

u, i, dt, r = 1.2, 40, .5, .001
p = u*i
check("Q [C]", i*dt, 20)
check("E [J]", u*i*dt, 24)
check("P [W]", p, 48)
check("I [A]", p/u, 40)
check("cădere [mV]", i*r*1000, 40)
check("la cip", u-i*r, 1.16)
check("la regulator", u+i*r, 1.24)
check("procent", 100*i*r/u, 3.333)
for factor, loss in [(1,1.6),(.5,.8),(2,3.2)]:
    check("pierdere în cupru", i*i*r*factor, loss)
v, pull, c = 3.3, 10_000, 50e-12
tau = pull*c
check("buton [mA]", v/pull*1000, .33)
check("sarcină [pC]", c*v*1e12, 165)
check("timp [ns]", tau*1e9, 500)
for frac, expected in [(.3,178.34),(.7,601.99)]:
    check("prag [ns]", -tau*log(1-frac)*1e9, expected)
check("creștere [ns]", tau*log(7/3)*1e9, 423.65)
check("la tau",v*(1-exp(-1)),2.086)
check("la dublu",2*tau*log(7/3)*1e9,847.3)
check("R redus [ns]",4700*c*log(7/3)*1e9,199.11)
check("curent mărit [mA]",v/4700*1000,.702)
rc = " ".join(f"{70+5*j},{220-165*(1-exp(-j/25)):.1f}" for j in range(101))
vin, f, L, n = 12, 500_000, .47e-6, 4
T, D, avg = 1/f,u/vin,i/n
on, off = D*T,(1-D)*T
ripple = (vin-u)*on/L
for name,x,y in [
 ("D",D,.1),("T [µs]",T*1e6,2),("ON [µs]",on*1e6,.2),
 ("OFF [µs]",off*1e6,1.8),("media",avg,10),
 ("panta sus",(vin-u)/L/1e6,22.979),("panta jos",u/L/1e6,2.553),
 ("ondulație",ripple,4.596),("verificare",u*off/L,ripple),
 ("min",avg-ripple/2,7.702),("max",avg+ripple/2,12.298),
 ("energie [µJ]",L*avg**2/2*1e6,23.5),
 ("alt D",vin*.12,1.44),("ideal intrare",p/vin,4),
 ("cu compensare",(u+i*r)/vin*100,10.333)]:
    check(name,x,y)
gap = T/n
total = (vin-n*u)*on/L
check("decalaj [µs]",gap*1e6,.5)
check("sumă [A]",total,3.064)
check("coborâre",n*u*(gap-on)/L,total)
check("frecvență [MHz]",n*f/1e6,2)
C = 200e-6
check("Q ondulație [µC]",total*gap/8*1e6,.19149)
check("ondulație [mV]",total*gap/(8*C)*1000,.95745)
check("ESR [mV]",total*.002*1000,6.128)
check("pierderi [W]",p/.9-p,5.333)
check("intrare reală [A]",p/.9/vin,4.444)
check("putere la intrare",p/.9,53.333)
check("treaptă [mV]",10*.5e-6/C*1e3,25)
check("ESR salt [mV]",10*.002*1000,20)
check("L salt [mV]",.2e-9*10/20e-9*1e3,100)
check("capacitate locală [µF]",1*2e-9/.02*1e6,.1)
def triangle(period, amplitude, center, scale, repeats):
    times = [k*period+x for k in range(repeats) for x in (0,on)]+[period*repeats]
    return " ".join(f"{70+250*t*1e6:.0f},{center+(-1)**j*scale*amplitude/2:.1f}" for j,t in enumerate(times))
phase = triangle(T,ripple,99,20,1)
summed = triangle(gap,total,248,20,4)


for name,x,y in [
 ("prag jos",.3*v,.99),("prag sus",.7*v,2.31),
 ("cădere liniară",vin-u,10.8),("pierdere liniară",(vin-u)*i,432),
 ("jumătate",vin-(vin-u)/2,6.6),("faze simultane",n*ripple,18.38),
 ("deficit [µC]",(i-30)*gap*1e6,5),("raport dinamic",(.5*u)**2/u**2,.25),
 ("dublu f", (vin-u)*D/(2*f*L),ripple/2),("medie intrare pe fază",avg*D,1)]:
    check(name,x,y)
from itertools import accumulate
times=list(accumulate([10,4,3,2,1,1,1]))
assert times==[10,14,17,19,20,21,22]
clock=20e6
spi=clock/2
assert int("00000011",2)==3 and len("10100101")==8
check("ceas [ns]",1e9/clock,50)
check("perioade",clock*.001,20000)
check("SPI [ns]",1e9/spi,100)
read=(8+24+8)/spi
check("citire [µs]",read*1e6,4)
check("pornire [ms]",times[-1]+read*1e3,22.004)
lp,cp=333.3333333333333e-9,133.33333333333334e-12
speed=1/sqrt(lp*cp)
z=sqrt(lp/cp)
length=.1
flight=length/speed
for name,x,y in [
 ("cm/ns",speed*1e-7,15),("Z",z,50),("zbor [ns]",flight*1e9,2/3),
 ("L [nH]",length*lp*1e9,33.333),("C [pF]",length*cp*1e12,13.333),
 ("decalaj [ps]",.015/speed*1e12,100),("interval [ps]",1e12/2e9,500)]:
    check(name,x,y)
rs=20
a=z/(rs+z)
g=(rs-z)/(rs+z)
check("incidentă",a,.714286)
check("curent [mA]",a/z*1000,14.286)
check("reflexie sursă",g,-3/7)
check("corecție",g*a,-.30612)
def steps(reflection):
    points=[(70,0)]
    level=0
    for j in range(4):
        t=(2*j+1)*flight*1e9
        x=70+100*t
        points.append((x,level))
        level+=a*(1+reflection)*(reflection*g)**j
        points.append((x,level))
        check("front [ns]",t,[.66667,2,3.33333,4.66667][j])
        check("nivel [V]",level,[1.42857,.81633,1.07872,.96626][j] if reflection else a)
    points.append((570,level))
    return " ".join(f"{x:.1f},{235-130*y:.1f}" for x,y in points)
opened,matched=steps(1),steps(0)
print(opened,matched,sep="\n")

check("curent la 1 V [mA]",1/z*1000,20)
check("rezistor serie",z-rs,30)
check("lansare adaptată",z/(2*z),.5)
check("scurt",(0-z)/(0+z),-1)
check("adaptare",(z-z)/(z+z),0)
window=1e12/2e9-.015/speed*1e12
check("intersecție",window,400)
check("captură",window-60-40,300)
check("rezervă",(window-60-40)/2,150)
for name,x,y in [
 ("diferențial",.7-.5,.2),("invers",.5-.7,-.2),
 ("comun",(.7+.5)/2,.6),("zgomot",(.7+.1)-(.5+.1),.2),
 ("reziduu",.1-.06,.04),("tastatură",2e-6/tau,4),
 ("coloană",v*(1-exp(-4)),3.240),("marjă",v*(1-exp(-4)-.7),.930),
 ("punct de lucru",u/i,.030)]:
    check(name,x,y)
assert [2**k for k in reversed(range(8))]==[128,64,32,16,8,4,2,1]
assert ord('A')==int("01000001",2)==65==2**6+2**0
assert len('A'.encode('utf-8'))==1
pixels=1920*1080
assert pixels==2073600 and 3*8==24
assert pixels*24*60==2985984000
check("imagine Gbit/s",pixels*24*60/1e9,2.986)
rate=4*8e9*128/(128+2)
check("PCIe Gbit/s",rate/1e9,31.508)
check("PCIe GB/s",rate/8e9,3.938)
check("PCIe ps",1e12/8e9,125)
assert tau*log(7/3)*1e9 < 1000 and tau*log(7/3)*1e9 > 300
assert 4700*c*log(7/3)*1e9 < 300

page=Path(__file__).with_name("placa.md").read_text()
assert re.findall(r"^## (\d+)\. ",page,re.M)==list(map(str,range(1,13)))
assert len(re.findall(r"^# ",page,re.M))==1
assert sorted(re.findall(r"^\[\[DEMO:(\w+)\]\]$",page,re.M))==["buck","butonul","reflexie"]
assert page.count("\\(")==page.count("\\)") and page.count("\\[")==page.count("\\]")
figs=re.findall(r"```svg\n(.*?)\n```",page,re.S)
assert 3<=len(figs)<=7
curves=[]
for fig in figs:
    root=ET.fromstring(fig)
    assert root.tag=="svg" and root.get("role")=="img" and root.get("aria-label")
    left,top,w,h=map(int,root.get("viewBox").split())
    assert (left,top,w)==(0,0,640)
    boxes=[]
    for node in root.iter():
        assert not set(node.attrib)&{"style","fill","stroke","id","href"}
        assert node.tag in {"svg","path","rect","text","polyline"}
        classes=set(node.get("class","").split())
        assert classes<=set("linie linie2 ajutor punctat plin plin2 plin3 fond mic centru".split())
        if node.tag=="polyline":
            curves.append(node.get("points"))
        if node.tag=="text":
            x,y=float(node.get("x")),float(node.get("y"))
            width=len(node.text)*(7.5 if "mic" in classes else 9)
            x-=width/2 if "centru" in classes else 0
            y0=y-(13 if "mic" in classes else 16)
            assert x>=0 and x+width<=w and y0>=0 and y+3<=h,node.text
            for l,b,r0,t0 in boxes:
                assert x>=r0 or x+width<=l or y0>=t0 or y+3<=b,node.text
            boxes.append((x,y0,x+width,y+3))
assert curves==[rc,phase,summed,opened,matched]
for block in re.findall(r"```text\n(.*?)\n```",page,re.S):
    for line in block.splitlines():
        assert len(line)<=72,(len(line),line)
prose=re.sub(r"```.*?```|\\\[.*?\\\]|\\\(.*?\\\)","",page,flags=re.S)
prose=re.sub(r"\]\(.*?\)","]",prose)
words=len(re.findall(r"\b[^\W\d_]+\b",prose))
assert 8000<=words<=11000,words
print(f"OK: {words} cuvinte în proză, {len(figs)} figuri, {len(curves)} curbe, 3 demonstrații")
