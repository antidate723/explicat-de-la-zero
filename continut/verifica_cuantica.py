"""Recalculează exemplele și verifică pagina alăturată, fără dependențe."""
from itertools import product
from math import cos, exp, expm1, isclose, pi, sin, sinh, sqrt
from pathlib import Path
import re
from xml.etree import ElementTree

page = Path(__file__).with_name("cuantica.md").read_text(encoding="utf-8")
body = re.sub(r"```svg.*?```", "", page, flags=re.S).replace("{,}", ",").replace(r"\,", "")
sections = re.split(r"^## \d+\. ", body.replace("−", "-"), flags=re.M)
assert len(sections) == 15
errors = []
count = 0


def check(section, value, digits=6, exponent=0):
    """Caută valoarea rotunjită chiar în secțiunea care o folosește."""
    global count
    count += 1
    token = f"{value / 10**exponent:.{digits}f}".replace(".", ",")
    if exponent:
        token += r"\cdot10^{" + str(exponent) + "}"
    if not re.search(r"(?<![\d,])" + re.escape(token) + r"(?!\d)", sections[section]):
        errors.append(f"§{section} lipsește {token} ({value!r})")


def same(x, y):
    assert isclose(x, y, rel_tol=1e-11, abs_tol=1e-14), (x, y)


# CODATA 2022, tabelul NIST citat în pagină. Unități SI.
c, h, kB = 299792458, 6.62607015e-34, 1.380649e-23
ev, m, eps = 1.602176634e-19, 9.1093837139e-31, 8.8541878188e-12
hb = h / (2*pi)
nm, um, mm = 1e-9, 1e-6, 1e-3
wavelength, d, D, temp = 500*nm, 50*um, 1, 5000
f = c/wavelength
photon = h*f/ev
ratio = h*f/(kB*temp)
check(2, c, 0)
check(2, h, 8, -34)
check(2, ev, 9, -19)
check(2, kB, 6, -23)
check(2, f, 8, 14)
check(2, h*f, 6, -19)
for value in (photon, kB*temp/ev, ratio, exp(-ratio), photon/expm1(ratio)):
    check(2, value)

E, V, width = 1, 2, 0.3*nm  # E și V în eV
work = photon-E
check(3, work)
check(3, photon/2)
assert photon/2 < work
p = sqrt(2*m*E*ev)
wave_e = h/p
check(3, m, 10, -31)
check(3, p, 6, -25)
check(3, p/m, 0)
check(3, wave_e/nm)
z = 1+1j
assert z*1j == -1+1j and z*1j**2 == -z and z**2 == 2j
same(abs(z)**2, 2)
check(4, wavelength/(2*nm), 0)
spacing = wavelength*D/d
check(5, wavelength/d, 2)
check(5, spacing/mm, 0)
check(5, spacing/(2*mm), 0)
check(5, spacing*d/(2*D*nm), 0)
check(5, D*wavelength/sqrt(d*d-wavelength**2)/mm, 4)
check(5, wave_e*D/d/um, 4)
same(2*0.01, 2/100)
dp = hb/(2*nm)
check(6, hb, 6, -34)
check(6, dp, 5, -26)
check(6, 100*dp/p, 2)
check(7, p/hb*nm)
check(7, E*ev/hb, 6, 15)

L = nm
ground = h*h/(8*m*L*L*ev)
check(8, ground*ev, 5, -20)
for n in range(1, 6):
    energy = f"{ground*n*n:.6f}".replace(".", ",")
    assert f"| {n} | {n} | {n-1} | {energy} |" in sections[8]
w = (E-ground)/(3*ground)
same((1-w)*ground+w*4*ground, E)
central = 0.5+1/pi
check(8, central, 5)
check(8, 100*central, 0)
same(sum(2*sin(pi*(0.25+(i+0.5)/400000))**2 for i in range(200000))/400000, central)


def transmission(energy, height, a):
    delta = height-energy
    if delta == 0:
        return 1/(1+m*height*ev*a*a/(2*hb*hb))
    arg = sqrt(2*m*abs(delta)*ev)*a/hb
    factor = sinh(arg) if delta > 0 else sin(arg)
    return 1/(1+height**2*factor**2/(4*energy*abs(delta)))


kappa = sqrt(2*m*(V-E)*ev)/hb
T = transmission(E, V, width)
for value in (kappa*nm, kappa*width, T, transmission(E, V, 2*width), exp(-2*kappa*width)):
    check(9, value)
check(9, T*100, 2)
check(9, transmission(E, V, width+0.1*nm)*100, 2)
for sign in (-1, 1):
    same(transmission(V+sign*1e-12, V, width), transmission(V, V, width))
same(transmission(V+(pi*hb/width)**2/(2*m*ev), V, width), 1)
omega = 2*ground*ev/hb
check(10, hb*omega/ev)
check(10, omega, 6, 15)
check(10, 3*ground)
check(10, 4*ground)

check(11, eps, 10, -12)
check(11, ev, 9, -19)
a0 = hb**2/(m*(ev**2/(4*pi*eps)))
atom = -hb**2/(2*m*a0**2*ev)
gap = atom/4-atom
check(11, a0/nm)
for value in (atom, atom/4, gap):
    check(11, value)
check(11, h*c/(gap*ev*nm), 3)
same(-atom/ground, (L/(pi*a0))**2)
assert 2*sum(2*l+1 for l in range(2)) == 8


def hadamard(a, b):
    return (a+b)/sqrt(2), (a-b)/sqrt(2)


for sign in (1, -1):
    a, b = sqrt(1-T), sign*sqrt(T)
    x, y = hadamard(a, b)
    same(x*x+y*y, 1)
    same(x*x, 0.5+sign*sqrt(T*(1-T)))
    check(13, x*x)
    check(14, x*x)
    same(hadamard(x, y)[1], b)
same(((1+0.5)**2+(sqrt(3)/2)**2)/4, 3/4)
for a, b, x, y in product((-1, 1), repeat=4):
    assert abs(a*(x+y)+b*(x-y)) == 2
correlations = []
for u, v in product((0, pi/4), (pi/8, -pi/8)):
    def rows(angle):
        return ((cos(angle), sin(angle)), (-sin(angle), cos(angle)))
    probs = [(a*c1+b*d1)**2/2 for (a,b), (c1,d1) in product(rows(u), rows(v))]
    same(sum(probs), 1)
    same(probs[0]+probs[1], 0.5)
    same(probs[0]+probs[2], 0.5)
    corr = probs[0]-probs[1]-probs[2]+probs[3]
    same(corr, cos(2*(u-v)))
    correlations.append(corr)
S = sum(correlations[:3])-correlations[3]
same(S, 2*sqrt(2))
for section in (13, 14):
    check(section, S)
for x, y in product((0, 1), repeat=2):
    out = hadamard((-1)**x/sqrt(2), (-1)**y/sqrt(2))
    same(out[x ^ y]**2, 1)
for value in (photon, work, wave_e/nm, ground, 2*ground, atom, T):
    check(14, value)
check(14, wave_e*D/d/um, 4)
check(14, 100*T, 2)

assert re.findall(r"^\[\[DEMO:(.*?)\]\]$", page, re.M) == ["fante", "groapa", "tunel"]
assert page.count("[[DEMO:") == 3 and not re.search(r"^FIG\d", page, re.M)
for block in re.findall(r"```text\n(.*?)```", page, re.S):
    assert max(map(len, block.splitlines())) <= 72
figures = re.findall(r"```svg\n(.*?)```", page, re.S)
assert len(figures) == 6
curves = []
for figure in figures:
    root = ElementTree.fromstring(figure)
    assert root.tag == "svg" and root.get("role") == "img" and root.get("aria-label")
    left, top, width_px, height = map(int, root.get("viewBox").split())
    assert (left, top, width_px) == (0, 0, 640)
    for node in root.iter():
        assert node.tag in {"svg", "path", "text", "circle"}
        assert not set(node.attrib).intersection({"style", "fill", "stroke", "id", "href"})
        if node.tag == "text":
            x, y = int(node.get("x")), int(node.get("y"))
            half = len(node.text)*(7.5 if "mic" in node.get("class") else 9)/2
            assert half <= x <= 640-half and 16 <= y <= height-4
        if node.get("d", "").count("L") == 120:
            curves.append(node.get("d"))
functions = (lambda t: 180-130*(1+cos(2*pi*(3*t-1.5)))/2,
             lambda t: 98-53*sin(2*pi*t),
             lambda t: 285-85*sin(2*pi*t)**2,
             lambda t: 180-135*exp(-(6*t-3)**2/2))
assert len(curves) == len(functions)
for curve, fn in zip(curves, functions):
    for j, point in enumerate(curve[1:].split("L")):
        x, y = map(float, point.split(","))
        assert x == 80+4*j and abs(y-fn(j/120)) <= 0.005001
if errors:
    raise SystemExit("\n".join(errors))
print(f"OK — {count} valori în text, 5 niveluri, 4 curbe, 6 SVG, 3 demonstrații, CHSH = {S:.6f}")
