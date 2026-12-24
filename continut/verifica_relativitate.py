"""Recalculează exemplele și controlează structura paginii. Python standard."""
from math import sqrt, hypot, exp, isclose
from pathlib import Path
import re
import xml.etree.ElementTree as ET

def check(label, actual, expected, digits):
    print(label, actual)
    assert round(actual, digits) == expected, (label, actual, expected)

# Datele de intrare și ipotezele sunt precizate în articol.
c = 299_792_458
micro = 10**-6
day = 24 * 60 * 60
beta = 3/5
gamma = 1/sqrt(1-beta**2)
check('gamma', gamma, 1.25, 2)
print('metri într-o microsecundă', c*micro, 'v', beta*c)
print('Galilei', 3+2, 3-2, 1-beta, 1+beta)
print('interferometru în unități L/c', 1/(1-beta), 1/(1+beta), 2*gamma**2, 2*gamma, 2*gamma*(gamma-1))
print('ceas: înălțime, avans, diagonală (secunde-lumină)', 4, beta*4*gamma, 4*gamma)
print('lungime', 5/gamma, 'simultaneitate', -gamma*beta*4)
tau = 2.2
print('miuon', tau*gamma, beta*c*micro*tau, beta*c*micro*tau*gamma, exp(-1), exp(-gamma))
def lorentz(x,t,b=beta):
    return ((x-b*t)/sqrt(1-b*b), (t-b*x)/sqrt(1-b*b))
for x,t in [(3,5),(4,0),(0,5),(5,5),(3,0),(0,10)]:
    X,T=lorentz(x,t)
    print('Lorentz', x,t,X,T,t*t-x*x)
    assert isclose(T*T-X*X,t*t-x*x,abs_tol=1e-12)
    assert all(isclose(a,b,abs_tol=1e-12) for a,b in zip(lorentz(X,T,-beta),(x,t)))
print('compunere', (beta+beta)/(1+beta**2), (1+beta)/(1+beta))
print('gemeni', 3/beta, 2*5/gamma, 5-beta*3, 5+beta*3, 6*beta, 10-10/gamma)
print('impuls, energie', gamma*beta, gamma, gamma-1, beta**2/2, c*c, gamma*beta*c, (gamma-1)*c*c)
assert isclose(gamma**2-(gamma*beta)**2,1)
R=6371*1000
h=20200*1000
r=R+h
mu=398600*1000**3
v=sqrt(mu/r)
rs=2*mu/c**2
print('rază, viteză, beta, g, rs mm', r,v,v/c,mu/R**2,rs*1000)
print('potențiale', -mu/R,-mu/r,mu/R-mu/r)
print('ascensor pe 1 m', 1/c, mu/R**2/c,mu/R**2/c**2)
print('undă', 1e-21*1000/2)
print('timp zbor ms, avans m', 1e3*h/c,v*h/c)
D=day/micro
a=-v**2/(2*c**2)
b=mu*(1/R-1/r)/c**2
for label,x in [('viteză',a),('gravitație',b),('total',a+b)]:
    print(label,x,x*D,x*day*c)
check('viteză',a*D,-7.2,1)
check('gravitație',b*D,45.7,1)
check('total', (a+b)*D,38.5,1)
check('metri', (a+b)*day*c,11546,0)
print('prag km', R/2000)
print('exemplu 2D, unitate km',1000/c/micro)
anchors=[(-3,-4),(3,-4),(0,6)]
def ranges(x,y):
    return [hypot(x-X,y-Y) for X,Y in anchors]
P=[d+1 for d in ranges(1,2)]
print('observații',P)
def solve(obs,history=None):
    x=y=k=0
    for i in range(7):
        d=ranges(x,y)
        rows=[[(x-X)/l,(y-Y)/l,1,p-l-k] for (X,Y),l,p in zip(anchors,d,obs)]
        if history is not None:
            history.append((x, y, k, [row[:] for row in rows]))
        for j in range(3):
            pivot=rows[j][j]
            rows[j]=[z/pivot for z in rows[j]]
            for m in range(3):
                if m!=j:
                    rows[m]=[z-rows[m][j]*w for z,w in zip(rows[m],rows[j])]
        dx,dy,dk=[row[-1] for row in rows]
        x+=dx
        y+=dy
        k+=dk
    assert all(abs(l+k-p)<1e-10 for l,p in zip(ranges(x,y),obs))
    return x,y,k
history = []
for shift in (0,-(a+b)*day*c/1000):
    result=solve([p+shift for p in P],history if shift==0 else None)
    print('decalaj comun',result)
    assert all(isclose(u,w) for u,w in zip(result,(1,2,1+shift)))
print('eroare numai la A', solve([P[0]+.001,*P[1:]]))

# Compară rezultatele cu zecimalele tipărite, inclusiv în tabele.
page = Path(__file__).with_name("relativitate.md").read_text(encoding="utf-8")
plain = page.replace(r",\,", ", ").replace(r"\,", "").replace("{,}", ",").replace("−", "-")


def printed(value, digits, source=plain):
    if isinstance(value, int) and not digits:
        token = str(value)  # c² depășește precizia unui float.
    else:
        token = f"{value:.{digits}f}".replace(".", ",")
    assert re.search(r"(?<!\d)(?<!\d,)" + re.escape(token) + r"(?!\d)", source), token


for value, digits in [
    (c * micro, 6), (beta * c, 1), (1 - beta**2, 2),
    (sqrt(1 - beta**2), 1), (2 * gamma**2, 3), (2 * gamma * (gamma-1), 3),
    (tau * gamma, 2), (beta * c * micro * tau, 2),
    (beta * c * micro * tau * gamma, 2), (100 * exp(-1), 2),
    (100 * exp(-gamma), 2), (2 * beta / (1 + beta**2), 6),
    (5 - 3 * beta, 1), (5 + 3 * beta, 1), (6 * beta, 1), (8/gamma, 1),
    (gamma * beta, 2), (gamma - 1, 2), (beta**2 / 2, 2),
    (c**2, 0), ((gamma - 1) * c**2 / 1e16, 3),
    (mu / R**2, 5), (1e9 / c, 3), (mu / R**2 / c**2 * 1e16, 3),
    (rs * 1000, 3), (r / 1000, 0), (v, 2), (v / c * 1e5, 3),
    (-mu/R, 2), (-mu/r, 2), (mu/R - mu/r, 2),
    (a * 1e11, 5), (b * 1e10, 5), (R / 2000, 1),
    (h / c, 6), (v * h / c, 0), (1000 / c / micro, 6),
]:
    printed(value, digits)

for name, rate in [("Mișcare", a), ("Gravitație", b), ("Împreună", a+b)]:
    row = next(line for line in plain.splitlines() if line.startswith(f"| {name} |"))
    printed(rate * D, 4, row)
    printed(rate * day * c, 2, row)
    assert row.count("+" if rate > 0 else "-") == 2

# Compară și cu raportul exact din metrica pentru orbita circulară.
# Raționalizarea diferenței de radicali evită scăderea a două valori aproape egale.
top = 1 - (2*mu/r + v*v) / c**2
base = 1 - 2*mu/R / c**2
exact = (2*mu/R - 2*mu/r - v*v) / c**2 / (sqrt(base)*(sqrt(top)+sqrt(base)))
assert isclose(exact, a+b, rel_tol=2e-9)
assert isclose(1/R, 3/(2*(R+R/2)))

for observation, row in zip(P, history[0][3]):
    printed(observation, 6)
    printed(row[-1], 6)
ea, eb, ec = [row[-1] for row in history[0][3]]
for value in (ea-eb, (ea+eb)/2, (ea+eb)/2-ec):
    printed(value, 6)
for j in (0, 1, 3):
    printed(history[1][3][1][j], 6)
for index, (x, y, clock, _) in enumerate(history[1:4], 1):
    cells = [f"{value:.6f}".replace(".", ",") for value in (x, y, clock)]
    assert f"| {index} | " + " | ".join(cells) + " |" in page

offset = (a+b)*day*c/1000
printed(offset, 6)
printed(1-offset, 6)
x, y, _ = solve([P[0]+.001, *P[1:]])
dx, dy = (x-1)*1000, (y-2)*1000
for value in (x, y):
    printed(value, 6)
for value in (dx, dy, hypot(dx, dy)):
    printed(value, 3)

# Structura paginii și poziția demonstrațiilor interactive.
assert len(re.findall(r"^# ", page, re.M)) == 1
sections = re.split(r"^## ", page, flags=re.M)[1:]
assert 10 <= len(sections) <= 14
for number, section in enumerate(sections, 1):
    assert section.startswith(f"{number}. ")
    for subnumber, part in enumerate(section.split("\n### ")[1:], 1):
        assert part.startswith(f"{number}.{subnumber}. ")
for name, number in (("ceas", 3), ("gps", 11)):
    marker = f"[[DEMO:{name}]]"
    assert page.count(marker) == 1 and marker in sections[number-1].splitlines()
for block in re.findall(r"^```text\n(.*?)^```", page, re.M | re.S):
    assert max(map(len, block.splitlines())) <= 72

figures = [ET.fromstring(block) for block in
           re.findall(r"^```svg\n(.*?)^```", page, re.M | re.S)]
assert 3 <= len(figures) <= 7
classes = set("linie linie2 ajutor punctat plin plin2 plin3 fond mic centru".split())
for figure in figures:
    assert figure.tag == "svg" and figure.get("role") == "img" and figure.get("aria-label")
    left, top_edge, width, height = map(int, figure.get("viewBox").split())
    assert (left, top_edge, width) == (0, 0, 640)
    boxes = []
    for element in figure:
        assert element.tag in {"path", "circle", "text"}
        assert set(element.attrib) <= {"x", "y", "cx", "cy", "r", "class", "d"}
        css = set(element.get("class", "").split())
        assert css <= classes
        if element.tag == "text":
            x, y = float(element.get("x")), float(element.get("y"))
            size, unit = (13, 7.5) if "mic" in css else (16, 9)
            span = len(element.text) * unit
            if "centru" in css:
                x -= span / 2
            assert 0 <= x <= x+span <= width and 0 <= y-size <= y+3 <= height
            for x1, y1, x2, y2 in boxes:
                assert x+span <= x1 or x >= x2 or y+3 <= y1 or y-size >= y2
            boxes.append((x, y-size, x+span, y+3))

# Verificări la scara fiecărui desen.
assert hypot(421-295, 224-56) == 42 * 4 * gamma
assert isclose((460-310)/(298-48), beta)
assert isclose((298-148)/(560-310), beta)
for time in (5-3*beta, 5+3*beta):
    assert f"L198 {316-28*time:.1f}" in page or f"M198 {316-28*time:.1f}" in page
orbit = figures[4].findall("circle")
for earth in orbit[1:3]:
    assert float(earth.get("r")) == round(float(orbit[0].get("r")) * R/r, 3)
points = [(int(node.get("cx")), int(node.get("cy"))) for node in figures[5].findall("circle")]
assert points == [(294+26*x, 202-26*y) for x,y in anchors+[(1,2), (0,0)]]
print(f"OK — {len(sections)} secțiuni, {len(figures)} figuri, ambele demonstrații și calculele verificate.")
