"""Recalculează exemplele și compară rezultatele cu pagina, fără dependențe."""
from itertools import product
from math import exp, expm1, isclose, log, log1p, sqrt
from pathlib import Path
import re
import xml.etree.ElementTree as ET

pagina = Path(__file__).with_name("semiconductori.md").read_text(encoding="utf-8")
sectiuni = re.split(r"^## \d+\. ", pagina, flags=re.M)
assert re.findall(r"^## (\d+)\. ", pagina, re.M) == list(map(str, range(1, 15)))
assert len(re.findall(r"^# ", pagina, re.M)) == 1
assert re.findall(r"^\[\[DEMO:(\w+)]]$", pagina, re.M) == ["dioda", "mosfet", "sumator"]
assert pagina.count("[[DEMO:") == 3
for bloc in re.findall(r"\x60{3}text\n(.*?)\x60{3}", pagina, re.S):
    assert max(map(len, bloc.splitlines())) <= 72
figuri = re.findall(r"\x60{3}svg\n(.*?)\x60{3}", pagina, re.S)
assert len(figuri) == 7
for figura in figuri:
    rad = ET.fromstring(figura)
    assert rad.tag == "svg" and rad.get("role") == "img" and rad.get("aria-label")
    x, y, lat, alt = map(int, rad.get("viewBox").split())
    assert (x, y, lat) == (0, 0, 640)
    for nod in rad.iter():
        assert nod.tag in {"svg", "path", "g", "circle", "text", "rect", "polyline"}
        assert not set(nod.attrib) & {"id", "style", "stroke", "fill", "href"}
        assert set(nod.get("class", "").split()) <= set(
            "linie linie2 ajutor punctat plin plin2 plin3 fond mic centru".split())
    for grup in rad.iter():
        for t in grup.findall("text"):
            clase = grup.get("class", "") + " " + t.get("class", "")
            lungime = len(t.text) * (7.5 if "mic" in clase else 9)
            start = float(t.get("x")) - (lungime/2 if "centru" in clase else 0)
            assert 0 <= start <= lat - lungime and 13 <= float(t.get("y")) <= alt-3, t.text


def scris(cap, valoare, zecimale=0):
    """Verifică rotunjirea la precizia tipărită, inclusiv virgula LaTeX."""
    numar = f"{valoare:.{zecimale}f}".replace(".", ",")
    continut = sectiuni[cap].replace("{,}", ",").replace(r"\,", "")
    assert re.search(r"(?<!\d)" + re.escape(numar) + r"(?!\d)", continut), (cap, numar)


# NIST, Ioffe și ipotezele din enunț. Unități în cm, V, A, F, J.
q, kb, h, c = 1.602176634e-19, 1.380649e-23, 6.62607015e-34, 299792458
T, ni, na, nd, dens = 300, 1e10, 1e16, 1e16, 5e22
eps = 11.7 * 8.85419e-12 / 100
ut = kb*T/q
scris(2, 1.12*q/1e-19, 4)
latura = 1e-6 / 1e-2
vol = latura**3
assert isclose(vol, 1e-12) and isclose(dens*vol, 5e10)
scris(3, ni*vol, 2)
scris(3, nd*vol)
scris(3, dens/nd)
minoritar = 2*ni**2/(sqrt(nd**2 + 4*ni**2)+nd)
assert isclose(minoritar, 1e4) and isclose(minoritar/nd, 1e-12, abs_tol=0)
vbi = ut*log(na*nd/ni**2)
w = sqrt(2*eps*vbi/q*(1/na+1/nd))
for v, nr in [(ut, 6), (vbi, 4), (eps*1e12, 5), (w*1e5, 3),
              (w*1e4, 4), (w*1e4/2, 3), (round(2*vbi/w, -1), 0)]:
    scris(4, v, nr)
print(f"pn: {vbi:.7f} V, {w*1e4:.6f} µm, {2*vbi/w:.2f} V/cm")

isat = 1e-12


def dioda(v):
    return isat*expm1(v/ut)*1000  # mA


def curba():
    puncte = " ".join(f"{75+i*4},{220-2*dioda(.5+i/800):.3f}" for i in range(121))
    return (f'<polyline class="linie2" points="{puncte}"/>\n'
            f'<circle class="plin2" cx="395" cy="{220-2*dioda(.6):.3f}" r="4"/>')


assert curba() in figuri[3]
for v, nr in [(vbi-.6, 4), (.6/ut, 3), (exp(.6/ut)/1e10, 5),
              (dioda(.6), 3), (dioda(.55), 3), (ut*log(10)*1000, 2),
              (h*c/(2*q)*1e9, 0), (ut*log1p(.01/isat), 4), (.99/(1-.99), 0)]:
    scris(5, v, nr)
assert dioda(0) == 0
print(f"Diodă: {dioda(.6):.6f} mA, {dioda(.55):.6f} mA")

cox = 3.45e-7
psi = ut*log(na**2/ni**2)
qd = sqrt(2*eps*q*na*psi)
vox = qd/cox
vth, k, vdd = 1, 2, 3  # V, mA/V², V
for v, nr in [(psi, 5), (qd*1e8, 4), (vox, 4), (vox, 5), (vth-psi-vox, 5)]:
    scris(6, v, nr)


def mos(g, d):
    u = max(0, g-vth)
    z = min(d, u)
    return k*z*(u-z/2)


assert [mos(3, d) for d in range(4)] == [0, 3, 4, 4]
assert mos(1, 3) == 0 and mos(3, 2) == k/2*(3-vth)**2
scris(7, 1000/(k*(vdd-vth)))
scris(7, 1000/mos(3, 1))
scris(8, vdd/2, 1)
scris(8, mos(vdd/2, vdd/2), 2)
scris(8, .8-.2, 1)
print("MOSFET:", mos(3, 1), mos(3, 2), "mA")


def nand(a, b):
    return 1-(a & b)


def coloana(a, b, cin):
    d = nand(a, b)
    p = nand(nand(a, d), nand(b, d))
    j = nand(p, cin)
    s = nand(nand(p, j), nand(cin, j))
    return p, s, nand(d, j)


def rand(*valori):
    return "| " + " | ".join(map(str, valori)) + " |"


for a, b, ci in product(range(2), repeat=3):
    p, si, co = coloana(a, b, ci)
    assert rand(a, b, ci, p, a & b, p & ci, si, co) in sectiuni[9]
    assert a+b+ci == si+2*co
    assert nand(nand(a, a), nand(b, b)) == (a | b)
    assert ((a & b) | ((1-a) & ci)) == (b if a else ci)


def aduna(a, b, ci=0):
    suma = 0
    for i in range(4):
        x, y = (a >> i) & 1, (b >> i) & 1
        p, si, co = coloana(x, y, ci)
        if (a, b) == (5, 3) and (i != 0 or ci == 0):
            assert rand(i, x, y, ci, p, si, co) in sectiuni[9]
        suma += si << i
        ci = co
    return suma, ci


for a, b, ci in product(range(16), range(16), range(2)):
    s, co = aduna(a, b, ci)
    assert a+b+ci == s+16*co
for n, tensiuni in [(5, [0, 3, 0, 3]), (3, [0, 0, 3, 3]), (8, [3, 0, 0, 0])]:
    assert [int(bit)*vdd for bit in f"{n:04b}"] == tensiuni
scris(9, 4*(4+4+1)*4)
scris(14, 4*9)
assert 2*2+2 == 6 and 2**2*4 == 16
timp = 1+7+2
f = 1e9/timp
scris(10, f/1e6)
scris(10, .8-.5, 1)
for v in (0, vdd):
    vf = (v+9*vdd/2)/10
    scris(10, vf, 2)
    scris(10, abs(vf-vdd/2), 2)


def executa(program, verifica):
    mem = [5, 3, 0, 0]
    pc = acc = 0
    for ciclu in range(1, 5):
        op, adr = divmod(program[pc], 4)
        if op == 0:
            acc = mem[adr]
        elif op == 1:
            acc = aduna(acc, mem[adr])[0]
        elif op == 2:
            mem[adr] = acc
        if verifica:
            linie = next(l for l in sectiuni[11].splitlines() if l.startswith(f"| {ciclu} |"))
            assert linie.startswith(f"| {ciclu} | {pc:02b} | {op:02b} {adr:02b} |")
            assert linie.endswith(f"| {acc:04b} | {mem[2]:04b} |")
            if ciclu > 1:
                scris(11, ciclu*timp)
        if op == 3:
            return mem[2]
        pc += 1


assert executa([0, 5, 10, 12], True) == 8
assert executa([0, 4, 10, 12], False) == 10
assert 5 & 3 == 5 & 1 == 1
scris(11, 2*timp+1)
print("Sumator: 512 combinații. Procesor: 4 cicluri și varianta modificată.")
etape = (2, 3, 2)
assert sum(etape) == 7
per = 1+max(etape)+2
for n in (1, 3, 10):
    scris(12, (len(etape)+n-1)*per)
scris(12, 10*timp)
scris(12, (100*2+5*60)/100)
scris(12, 2+60)
energie = 20e-15*vdd**2
scris(12, energie*1e15)
scris(12, energie*f/4*1e6, 1)
scris(12, mos(vdd/2, vdd), 2)
assert (8 & ~5).bit_count() == 1 and (5 & ~8).bit_count() == 2
assert isclose(na*latura, 1e12) and isclose(na*latura**3, 1e4)
cd = .40*13.5/.33
scris(13, cd, 2)
for aria in (1, 2):
    scris(13, 100*exp(-.2*aria), 2)
    assert isclose((1-.2*aria/10**6)**10**6, exp(-.2*aria), rel_tol=1e-7)
print(f"Rayleigh: {cd:.4f} nm. Randament: {exp(-.2):.2%}, {exp(-.4):.2%}.")
print("OK: 14 secțiuni, 7 SVG, 3 demonstrații, scheme de maximum 72 de caractere.")
