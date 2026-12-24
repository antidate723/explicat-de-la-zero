"""Recalculează exemplele și controlează structura capitolului, fără dependențe."""
from math import atan2, cos, degrees, exp, isclose, log, pi, radians, sin, sqrt
from pathlib import Path
import re
from statistics import mean, pvariance, variance
from xml.etree import ElementTree

pagina = Path(__file__).with_name("senzori.md")
text = pagina.read_text(encoding="utf-8")


def figura():
    # O jumătate de secundă, 200 de segmente pe secundă.
    def punct(f, i):
        return f"{56+1.056*i:.2f} {125-67*sin(2*pi*f*i/1000):.2f}"

    linii = [
        '<svg viewBox="0 0 640 244" role="img" aria-label="Sinusul de 5 Hz și sinusul inversat de 3 Hz coincid la toate cele cinci citiri">',
        '<path class="linie" d="M56 24 H98"/>',
        '<text x="110" y="30">5 Hz</text>',
        '<path class="linie2 punctat" d="M244 24 H286"/>',
        '<text x="298" y="30">3 Hz cu semn opus</text>',
        '<path class="ajutor" d="M45 125 H597"/>',
    ]
    for f, clasa in [(5, "linie"), (-3, "linie2 punctat")]:
        traseu = " L".join(punct(f, i) for i in range(0, 501, 5))
        linii.append(f'<path class="{clasa}" d="M{traseu}"/>')
    for n in range(5):
        x, y = punct(5, 125*n).split()
        assert punct(-3, 125*n).split() == [x, y]
        t = f"{n/8:g}".replace(".", ",")
        linii.append(f'<circle class="plin" cx="{x}" cy="{y}" r="5"/>')
        linii.append(f'<text class="mic centru" x="{x}" y="226">{t} s</text>')
    return "\n".join(linii + ["</svg>"])


def verifica(valoare, rezultat):
    """Rezultatul scris ca șir păstrează precizia afișată în capitol."""
    if isinstance(rezultat, str):
        precizie = len(rezultat.partition(".")[2])
        assert f"{valoare:.{precizie}f}" == rezultat, (valoare, rezultat)
    else:
        assert isclose(valoare, rezultat, abs_tol=1e-12), (valoare, rezultat)
    return valoare


# Distanța de referință, viteza de lucru în aer și definiția metrului.
d, sunet, lumina = 1, 343, 299_792_458
t = verifica(2*d/sunet, "0.005830904")
verifica(t*1000, "5.83")
verifica(2*d/lumina*1e9, "6.67")
verifica(t*sunet, 2)
for dt, scala, optic in [(1e-9, 1e6, "0.149896"), (1e-6, 1e3, "149.896229")]:
    verifica(sunet*dt/2*scala, 0.1715)
    verifica(lumina*dt/2, optic)
verifica(sunet*1e-6/2, 0.0001715)
verifica(d/cos(radians(10)), "1.01543")

# Divizor, temperatură, punte, presiune.
us, r = 3.2, 10_000
curent = verifica(us/(2*r), 0.00016)
u = verifica(curent*r, 1.6)
verifica(r*u/(us-u), r)
t0 = verifica(20+273.15, 293.15)
verifica(us*8000/(r+8000), "1.4222")
log_r = verifica(log(8000/r), "-0.22314")
temp = verifica(1/(1/t0+log_r/3950), "298.09")
verifica(temp-273.15, "24.94")
verifica(40*5, 200)
epsilon = verifica(.01/10, .001)
dr = verifica(r*2*epsilon, 20)
verifica(4*r+2*dr, 40040)
punte = verifica(us*(r+dr)/(2*r+dr)-u, "0.0015984")
verifica(punte*1000, "1.5984")
verifica(1000*.0001, .1)

# Raport capacitiv, canale optice și absorbție.
h, x = 2e-6, .02e-6
cd, cs = 1/(h-x), 1/(h+x)
raport = verifica((cd-cs)/(cd+cs), .01)
verifica(100*x/h, 1)
for factor, total in [(1, 100), (.5, 50)]:
    canale = [factor*i for i in (60, 30, 10)]
    verifica(sum(canale), total)
    assert [i/total for i in canale] == [.6, .3, .1]
i1 = verifica(100*.8, 80)
i2 = verifica(100*exp(2*log(.8)), 64)
verifica(i1-i2, 16)
verifica((2/100)/(1/100), 2)

# Amplificator, RC, comparator SAR și ceasul receptorului.
castig = verifica(1+19/1, 20)
intrare = verifica(.105*castig, 2.1)
verifica(2*intrare, 4.2)
tau = verifica(1000*10e-9, 10e-6)
verifica(1e-6/tau*intrare, .21)
verifica(intrare*(1-exp(-10e-6/tau)), "1.3275")
pas = 50e-6
y = verifica(intrare*(1-exp(-pas/tau)), "2.0859")
benzi = verifica(2**3, 8)
q = verifica(us/benzi, .4)
cod = 0
for bit, sir, prag in [(4, "100", 1.6), (2, "110", 2.4), (1, "101", 2)]:
    proba = cod+bit
    assert f"{proba:03b}" == sir
    if verifica(proba*q, prag) <= y:
        cod = proba
assert cod == int(y/q) == 5
centru = verifica((cod+.5)*q, 2.2)
verifica(centru-y, "0.1141")
verifica(q/2, .2)
brut = verifica(5.95+pas*1000, 6)
verifica(brut*sunet/2000, 1.029)
verifica(1/5, .2)
verifica(1/40, .025)
verifica(40/5, 8)
for n in range(40):
    verifica(sin(2*pi*5*n/8), -sin(2*pi*3*n/8))

# Encoder și Hall.
dt = .02
m = verifica(4*100, 400)
pas_roata = verifica(.20/m, .0005)
ds = verifica(20*pas_roata, .010)
v = verifica(ds/dt, .50)
verifica(pas_roata/dt, .025)
verifica(verifica(.01*.02, .0002)/verifica(1e6*.0001, 100), 2e-6)

# MEMS și orientare.
verifica(verifica(.5*h/1e-9, 1000)*raport, 10)
g, unghi = 9.80665, radians(10)
fx = verifica(g*sin(unghi), "1.7029")
fz = verifica(g*cos(unghi), "9.6577")
verifica(fx/fz, "0.17633")
z = verifica(degrees(atan2(fx, fz)), 10)
ac = verifica(2*radians(10)*.1, "0.0349066")
omega = verifica(degrees(verifica(ac/(2*.1), "0.174533")), 10)
verifica(degrees(atan2(1, 1)), 45)

# Statistică și regresie, inclusiv fiecare rând al tabelului.
citiri = [9, 11, 9, 11]
verifica(mean(citiri), 10)
verifica(pvariance(citiri), 1)
verifica(variance(citiri), 4/3)
verifica(sqrt(pvariance(citiri)/len(citiri)), .5)
timpi, distante = [3, 6, 9], [.4865, .9980, 1.5155]
tm, dm = verifica(mean(timpi), 6), verifica(mean(distante), 1)
u = [i-tm for i in timpi]
w = [i-dm for i in distante]
for i, j in zip(w, [-.5135, -.002, .5155]):
    verifica(i, j)
D = verifica(sum(i*i for i in u), 18)
H = verifica(sum(i*j for i, j in zip(u, w)), 3.087)
a = verifica(H/D, .1715)
b = verifica(dm-a*tm, -.029)
for i, j, pred, rez in zip(timpi, distante, [.4855, 1, 1.5145], [.001, -.002, .001]):
    verifica(j-verifica(a*i+b, pred), rez)
ecou = verifica(a*brut+b, 1)
verifica(-b/a, "0.1691")
verifica(brut-t*1000, -b/a)

# Cele două filtre primesc aceeași predicție și aceeași observație.
verifica(980.665/100, g)
predictie = verifica(9.6+omega*dt, 9.8)
verifica(.1*dt, .002)
verifica(.1*dt*verifica(60/dt, 3000), 6)
alpha = .98
corectie = verifica((1-alpha)*(z-predictie), .004)
verifica(predictie+corectie, 9.804)
verifica(alpha**verifica(1/dt, 50), "0.3642")
verifica(sqrt(alpha)**2, alpha)


def kalman(p, P, obs, R):
    K = P/(P+R)
    nou = (1-K)*p+K*obs
    var = (1-K)**2*P+K**2*R
    verifica(var, (1-K)*P)
    return K, nou, var


Q = verifica((5*dt)**2, .01)
P = verifica(.24+Q, .25)
K, theta, P_nou = kalman(predictie, P, z, 1)
verifica(K, .2)
verifica(theta-predictie, .04)
verifica(theta, 9.84)
verifica(P_nou, .20)
verifica(sqrt(P_nou), "0.4472")
verifica(theta-10, -.16)

# Transmisie, odometrie, ecou și frânare.
numar = verifica(brut/1000/pas, 120)
assert f"{round(numar):08b}" == "01111000"
transmisie = verifica((1+8+1)/10000, .001)
verifica(v*transmisie, pas_roata)
proiectie = cos(radians(theta))
dx = verifica(ds*proiectie, "0.00985289")
d_pred = verifica(1.012-dx, "1.00214711")
verifica(v*t, "0.00292")
Kd, distanta, Pd = kalman(d_pred, .020**2, ecou, .010**2)
verifica(Kd, .8)
verifica(distanta, "1.00043")
verifica(Pd, .00008)
verifica(sqrt(Pd), "0.00894")
oprire = verifica(v*(.04+.40/2), .12)
prag = verifica(.90+oprire*proiectie, "1.01823")
assert distanta < prag
verifica(distanta-oprire*proiectie, "0.8822")

# Structură, curbe reproduse punct cu punct, etichete și margini.
assert re.findall(r"^# (.*)$", text, re.M) == ["Cum merg senzorii"]
assert re.findall(r"^## (\d+)\. ", text, re.M) == list(map(str, range(1, 14)))
assert re.findall(r"^\[\[DEMO:(\w+)\]\]$", text, re.M) == ["ecou", "adc", "filtru"]
assert text.count("[[DEMO:") == 3 and "FIG_" not in text
assert text.count(r"\[") == text.count(r"\]")
assert text.count(r"\(") == text.count(r"\)")
for bloc in re.findall(r"```text\n(.*?)```", text, re.S):
    assert all(len(ligne) <= 72 for ligne in bloc.splitlines())
figuri = re.findall(r"```svg\n(.*?)\n```", text, re.S)
assert 3 <= len(figuri) <= 7 and figura() in figuri
cuvinte = len(re.sub(r"```.*?```", "", text, flags=re.S).split())
assert 8000 <= cuvinte <= 11000
clase = set("linie linie2 ajutor punctat plin plin2 plin3 fond mic centru".split())
for svg in figuri:
    rad = ElementTree.fromstring(svg)
    assert rad.tag == "svg" and rad.get("role") == "img" and rad.get("aria-label")
    x0, y0, latime, inaltime = map(int, rad.get("viewBox").split())
    assert (x0, y0, latime) == (0, 0, 640)
    etichete = []
    for nod in rad.iter():
        assert nod.tag in {"svg", "path", "text", "rect", "circle"}
        assert not {"style", "fill", "stroke", "id", "href"} & nod.attrib.keys()
        stil = set(nod.get("class", "").split())
        assert stil <= clase
        if nod.tag == "text":
            x, y = float(nod.get("x")), float(nod.get("y"))
            w = len(nod.text)*(7.5 if "mic" in stil else 9)
            h = 13 if "mic" in stil else 16
            if "centru" in stil:
                x -= w/2
            assert 0 <= x <= latime-w and h <= y <= inaltime-3, nod.text
            for st, sus, dr, jos in etichete:
                assert x+w <= st or x >= dr or y <= sus or y-h >= jos, nod.text
            etichete.append((x, y-h, x+w, y))
print(f"OK — calcule, {cuvinte} cuvinte în afara blocurilor de cod, "
      f"13 secțiuni, {len(figuri)} figuri SVG, 3 demonstrații.")
