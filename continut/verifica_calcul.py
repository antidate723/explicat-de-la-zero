"""Rulează cu Python 3. Opțiunea --figuri actualizează desenele din capitol."""
import math
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

fisier = Path(__file__).with_name("calcul.md")
pagina = fisier.read_text(encoding="utf-8")
aer, initial, k = 20, 90, 0.1


def temperatura(t):
    return aer + (initial - aer) * math.exp(-k*t)


def euler(h, n):
    t = initial
    for _ in range(n):
        t -= h*k*(t-aer)
    return t


def ro(x, precizie=None):
    valoare = f"{x:g}" if precizie is None else f"{x:.{precizie}f}"
    return valoare.replace(".", ",").replace("-", "−")


def text(x, y, mesaj, mic=False):
    clasa = "centru mic" if mic else "centru"
    return f'<text class="{clasa}" x="{x}" y="{y}">{mesaj}</text>'


def cale(d, clasa="linie"):
    return f'<path class="{clasa}" d="{d}"/>'


def punct(x, y, clasa="plin"):
    return f'<circle class="{clasa}" cx="{x}" cy="{y:g}" r="4"/>'


def figura(titlu, elemente, h=310):
    return "\n".join(["```svg", f'<svg viewBox="0 0 640 {h}" role="img" aria-label="{titlu}">',
                      *elemente, "</svg>", "```"])


def parabola(x0, y0, sx, sy, a, b):
    # Curba Bézier pătratică exactă. Tangentele se întâlnesc la ((a+b)/2, ab).
    return (f"M{x0+sx*a:g} {y0-sy*a*a:g} "
            f"Q{x0+sx*(a+b)/2:g} {y0-sy*a*b:g} {x0+sx*b:g} {y0-sy*b*b:g}")


def desene():
    axe = cale("M70 32V260H600", "ajutor")
    grafic = cale(parabola(70, 260, 160, 24, 0, 3))
    baza = [axe, grafic]
    for i in range(4):
        x, y = 70+160*i, 260-24*i*i
        baza.extend([text(x, 284, i), punct(x, y)])
        if i:
            baza.extend([cale(f"M70 {y}H{x}V260", "ajutor punctat"), text(48, y+5, i*i)])
    yield figura("Pozițiile mașinii la fiecare secundă pe curba s = t²",
                 baza + [text(85, 18, "poziție (m)"), text(595, 284, "t (s)")])

    yield figura("Secanta de la (1, 1) la (2, 4) urcă trei unități la un pas de o unitate", [
        axe, cale(parabola(70, 260, 200, 45, 0, 2.25)),
        cale("M270 215H470V80", "ajutor punctat"),
        cale("M210 255.5L530 39.5", "linie2"),
        punct(270, 215, "plin2"), punct(470, 80, "plin2"),
        text(220, 202, "(1, 1)"), text(410, 69, "(2, 4)"),
        text(370, 239, "pas 1"), text(526, 154, "urcare 3"),
        text(70, 18, "poziție (m)"), text(550, 287, "timp (s)")])

    yield figura("Dreptunghiul crește cu două fâșii și cu un colț comun", [
        cale("M100 90H390V240H100Z", "fond"),
        cale("M100 35H390V90H100ZM390 90H500V240H390Z", "plin3"),
        cale("M390 35H500V90H390Z", "plin2"),
        cale("M100 35H500V240H100ZM390 35V240M100 90H500", "ajutor"),
        text(245, 171, "uv"), text(245, 69, "u Δv"), text(445, 171, "v Δu"),
        text(245, 268, "u"), text(445, 268, "Δu"), text(72, 170, "v"),
        text(72, 68, "Δv"), cale("M505 62H531", "ajutor"), text(578, 68, "Δu Δv")], 285)

    trepte = [axe, text(90, 20, "înălțime"), text(599, 284, "x")]
    for i in range(7):
        x, y = 70+80*i, 260-24*(i/2)**2
        trepte.append(text(x, 284, ro(i/2)))
        if i < 6:
            trepte.extend([cale(f"M{x} 260V{y:g}h80V260Z", "fond"),
                           cale(f"M{x} 260V{y:g}h80V260", "linie2")])
    yield figura("Șase trepte de lățime 0,5 sub parabolă, cu înălțimea citită la stânga",
                 trepte + [grafic, *[punct(70+80*i, 260-6*i*i) for i in range(6)],
                           text(48, 49, 9), cale("M70 44H550", "ajutor punctat")])

    yield figura("La aria până la 1 se adaugă fâșia dintre 1 și 1,1", [
        cale(parabola(70, 260, 400, 125, 0, 1)+"V260Z", "fond"),
        cale(parabola(70, 260, 400, 125, 1, 1.1)+"V260H470Z", "plin3"),
        axe, cale("M470 135V260M510 108.75V260", "linie2"),
        cale(parabola(70, 260, 400, 125, 0, 1.35)),
        text(70, 18, "f(u)"), text(70, 284, 0), text(470, 284, 1),
        text(510, 284, "1,1"), text(600, 284, "u"), text(368, 236, "A(1)"),
        text(331, 62, "fâșia nouă"), cale("M390 57H490V105", "ajutor")])

    # Triunghi cu catete în raport 3/4, pe un cerc de rază grafică 240.
    h = math.atan(3/4)
    x, y = 100+240*math.cos(h), 240-240*math.sin(h)
    exterior = 240-240*math.tan(h)
    yield figura("Triunghiul înscris, sectorul de unghi h și triunghiul exterior", [
        cale(f"M100 240H340A240 240 0 0 0 {x:g} {y:g}Z", "fond"),
        cale(f"M100 240H340V{exterior:g}Z", "linie2"),
        cale(f"M340 240A240 240 0 0 0 {x:g} {y:g}Z"),
        cale(f"M{x:g} {y:g}V240", "ajutor punctat"),
        cale("M162 240A62 62 0 0 0 149.6 202.8", "ajutor"),
        punct(x, y), text(190, 216, "h"), text(78, 246, "O"),
        text(196, 267, "cos h"), text(316, 180, "sin h", True),
        text(400, 48, "vârful exterior"), text(435, 160, "sin h / cos h"),
        text(340, 267, "(1, 0)"), text(193, 91, "punct pe cerc"),
        cale("M255 86L284 94", "ajutor")], 290)

    def pozitie(t, temp):
        return f"{70+40*t:g} {260-3*(temp-aer):.2f}"

    exact = "L".join(pozitie(i/4, temperatura(i/4)) for i in range(41))
    pasi = "L".join(pozitie(5*i, euler(5, i)) for i in range(3))
    yield figura("Răcirea exactă și cele două segmente Euler de câte cinci minute", [
        axe, text(72, 18, "T (°C)"), text(46, 55, 90), text(46, 265, 20),
        *[text(70+40*t, 286, t) for t in (0, 5, 10)], text(560, 286, "minute"),
        cale("M270 155V260M470 182.75V260", "ajutor punctat"),
        cale("M"+exact), cale("M"+pasi, "linie2"),
        *[punct(70+200*i, 260-3*(euler(5, i)-aer), "plin2") for i in range(3)],
        text(552, 181, "exact 45,752"), text(552, 215, "Euler 37,5")])


figuri = list(desene())
bloc = r"(?ms)^(?:FIG\d+|```svg\n.*?\n```)$"
if sys.argv[1:] == ["--figuri"]:
    assert len(re.findall(bloc, pagina)) == len(figuri)
    ordine = iter(figuri)
    pagina = re.sub(bloc, lambda _: next(ordine), pagina)
    fisier.write_text(pagina, encoding="utf-8")
assert re.findall(bloc, pagina) == figuri
for svg in figuri:
    radacina = ElementTree.fromstring(svg.split("\n", 1)[1].removesuffix("\n```"))
    inaltime = int(radacina.get("viewBox").split()[-1])
    etichete = []
    for nod in radacina.iter("text"):
        x, y = float(nod.get("x")), float(nod.get("y"))
        mic = "mic" in nod.get("class")
        raza = len(nod.text)*(7.5 if mic else 9)/2
        sus = y-(13 if mic else 16)
        assert 0 <= x-raza and x+raza <= 640 and 0 <= sus and y+4 <= inaltime
        for st, dr, top, jos in etichete:
            assert x+raza <= st or x-raza >= dr or sus >= jos or y+4 <= top, nod.text
        etichete.append((x-raza, x+raza, sus, y+4))

assert re.findall(r"^## (\d+)\.", pagina, re.M) == list(map(str, range(1, 15)))
assert re.findall(r"^\[\[DEMO:(\w+)\]\]$", pagina, re.M) == ["panta", "aria", "euler"]
for schema in re.findall(r"```text\n(.*?)```", pagina, re.S):
    assert max(map(len, schema.splitlines())) <= 72


def rand(*valori):
    linie = "| " + " | ".join(map(str, valori)) + " |"
    assert linie in pagina.splitlines(), linie


def verifica(obtinut, asteptat):
    assert math.isclose(obtinut, asteptat, abs_tol=1e-12, rel_tol=1e-12), (obtinut, asteptat)


def rotunjit(x, cifre, sectiune):
    # Caută rezultatul în secțiunea relevantă, cu virgula din formulele LaTeX.
    valoare = ro(x, cifre).replace("−", "-")
    fragment = pagina.split(f"## {sectiune}. ", 1)[1].split("\n## ", 1)[0]
    assert valoare in fragment.replace("{,}", ",").replace("−", "-"), valoare


# Poziții, rapoarte de diferențe, produs, compunere și extreme.
def f(x):
    return x*x


for t in range(4):
    rand(t, f"{t} × {t}", f(t), f(t)-f(t-1) if t else "—")
    verifica(2*t-f(t), 1-f(t-1))
assert [2*t-f(t) for t in range(4)] == [0, 1, 0, -3]
assert [2-2*t for t in range(4)] == [2, 0, -2, -4]
for h in (1, .1, .01, -.01, -.1):
    panta = (f(1+h)-f(1))/h
    rand(ro(h), ro(1+h), ro(f(1+h)), ro(panta))
    verifica(panta, 2+h)
    verifica(abs(h)/h, math.copysign(1, h))
h = .1
verifica(2*h, .2)
verifica(h*h, .01)
verifica(f(1+h)-1, .21)
verifica(2*(2*1)*2, 8)
verifica((f(3)-f(0))/3/2, 1.5)
verifica(2*.5, 1)
verifica(3*.5, 1.5)
verifica(f(1.5)-f(1), 1.25)

# Treptele, integrala și media pe fâșie.
for i in range(6):
    x = i/2
    rand(ro(x), ro(f(x)), ro(f(x)/2))
for n in (1, 6, 12, 1000):
    dx = 3/n
    stanga = sum(f(i*dx)*dx for i in range(n))
    dreapta = sum(f(i*dx)*dx for i in range(1, n+1))
    verifica(sum(i*i for i in range(n)), n*(n-1)*(2*n-1)/6)
    verifica(stanga, 27/6*(1-1/n)*(2-1/n))
    verifica(dreapta-stanga, 27/n)
    if n == 6:
        rotunjit(stanga, 3, 5)
        rotunjit(dreapta, 3, 5)
        verifica(dreapta-stanga, 4.5)
arie = 3**3/3
verifica(arie, 9)
verifica(3*(2*3)/2, f(3))
verifica(f(3)-f(1), 8)
verifica((1+h)**3-1, .331)
rotunjit(((1+h)**3-1)/(3*h), 4, 6)

# Logaritmul, exponențiala, tangenta și restul Taylor.
for n in (1, 10, 100, 1000):
    rand(n, ro((1+1/n)**n, 6))
rotunjit(math.exp(1), 6, 7)
verifica(math.log(4)-math.log(2), math.log(2))
verifica(1+2*h, 1.2)
verifica(1+2*h+h*h, f(1+h))
cubic = h-h**3/math.factorial(3)
rotunjit(cubic, 8, 8)
assert abs(math.sin(h)-cubic) <= h**4/math.factorial(4) < .00000417
assert math.cos(h) <= math.sin(h)/h <= 1

# Răcire, descărcare și integrare numerică.
exces = initial-aer
verifica(exces, 70)
for t in range(0, 21, 5):
    T = temperatura(t)
    rand(t, ro(T, 3), ro(-k*(T-aer), 3))
jumatate = math.log(2)/k
rotunjit(jumatate, 4, 9)
verifica(temperatura(jumatate), 55)
verifica(temperatura(2*jumatate), 37.5)
verifica(-k*(55-aer), -3.5)
verifica(initial/2, 45)
verifica(1/k, 10)
rotunjit(math.exp(-1), 6, 11)
rotunjit(temperatura(1/k)-aer, 3, 11)
for pas in (5, 2.5, 1, .5):
    n = round(10/pas)
    rezultat = euler(pas, n)
    verifica(rezultat, aer+exces*(1-k*pas)**n)
    eroare = abs(temperatura(10)-rezultat)
    rand(ro(pas), n, ro(rezultat, 4), ro(eroare, 4))
    assert eroare <= 10*exces*k*k*pas/2
rotunjit(euler(2.5, 4), 7, 10)
verifica(euler(5, 1), 55)
verifica(euler(5, 2), 37.5)
M = exces*k*k
verifica(M, .7)
verifica(M*5**2/2, 8.75)
rotunjit(temperatura(5)-euler(5, 1), 3, 10)
for pas, factor in [(2.5, .75), (5, .5), (10, 0), (15, -.5), (20, -1)]:
    verifica(1-k*pas, factor)
    verifica(euler(pas, 1), aer+exces*factor)
verifica(euler(15, 1), -15)
assert euler(15, 2) > aer

# Oscilator, gradient și integrală dublă.
x, v = 1, 2
unghi = math.tau/4
verifica(x*math.cos(unghi)+v*math.sin(unghi), 2)
verifica(v*math.cos(unghi)-x*math.sin(unghi), -1)
x1, v1 = x+h*v, v-h*x
verifica(x1, 1.2)
verifica(v1, 1.9)
verifica(v1*v1+x1*x1, 5.05)
verifica(v1*v1+x1*x1, (1+h*h)*(x*x+v*v))


def J(x, y):
    return x*x+y*y


y = 2
verifica(J(x, y), 5)
for nou, valoare, panta in [(J(x+h, y), 5.21, 2.1), (J(x, y+h), 5.41, 4.1)]:
    verifica(nou, valoare)
    verifica((nou-J(x, y))/h, panta)
p, q = -h*2*x, -h*2*y
verifica(x+p, .8)
verifica(y+q, 1.6)
verifica(J(x, y)+2*x*p+2*y*q, 3)
verifica(J(x+p, y+q), 3.2)
verifica(p*p+q*q, .2)
verifica(J(x-2*x, y-2*y), J(x, y))
integrala = 3*arie+3*arie
verifica(integrala, 54)
verifica(integrala/3**2, 6)

# Reluarea înregistrării cu PID continuu și apoi cu citiri separate.
kp, ki, kd = .1, .03, .05
tinta = f(3)
for t, memorie, componente, comanda in [
        (1, 26/3, (.8, .26, -.1), .96), (3, 18, (0, .54, -.30), .24)]:
    I = tinta*t-t**3/3
    verifica(I, memorie)
    termeni = kp*(tinta-f(t)), ki*I, kd*(-2*t)
    for calcul, valoare in zip(termeni, componente):
        verifica(calcul, valoare)
    verifica(sum(termeni), comanda)
    rotunjit(sum(termeni), 2, 13)
dt = .5
erori = [tinta-f(i*dt) for i in range(3)]
assert erori == [9, 8.75, 8]
I = dt*sum(erori[:-1])
D = (erori[-1]-erori[-2])/dt
verifica(I, 8.875)
verifica(D, -1.5)
rotunjit(ki*I, 5, 13)
rotunjit(kd*D, 3, 13)
rotunjit(kp*erori[-1]+ki*I+kd*D, 5, 13)
verifica(-.01/.1, -.1)
verifica(-.01/.01, -1)
rotunjit(sum(f(i/2)/2 for i in range(6)), 3, 14)
rotunjit(temperatura(10), 3, 14)
print("OK — 14 secțiuni, 7 figuri, 3 demonstrații, tabele și exemple numerice.")
