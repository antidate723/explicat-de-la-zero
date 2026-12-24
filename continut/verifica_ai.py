"""Recalculează exemplele și compară figurile și rezultatele cu ai.md."""
from math import exp, log, sqrt, isclose
from pathlib import Path
import re
import xml.etree.ElementTree as ET

pagina = Path(__file__).with_name("ai.md")


def sigmoid(z):
    return 1 / (1 + exp(-z))


def relu(z):
    return max(0, z)


def figuri():
    rezultat = []
    piese = []

    def linie(d, clasa="linie"):
        piese.append(f'<path class="{clasa}" d="{d}"/>')

    def punct(x, y, clasa="plin"):
        piese.append(f'<circle class="{clasa}" cx="{x}" cy="{y}" r="6"/>')

    def text(x, y, mesaj):
        assert len(mesaj)*9/2 <= min(x, 640-x)
        piese.append(f'<text class="centru" x="{x}" y="{y}">{mesaj}</text>')

    def gata(h, titlu):
        svg = '\n'.join([f'<svg viewBox="0 0 640 {h}" role="img" aria-label="{titlu}">',
                         *piese, '</svg>'])
        ET.fromstring(svg)
        rezultat.append(svg)
        piese.clear()

    def curba(f, x0, y0, sx, sy, inceput, sfarsit, clasa="linie"):
        puncte = []
        for i in range(81):
            x = inceput + (sfarsit-inceput)*i/80
            puncte.append(f'{x0+sx*x:g},{y0-sy*f(x):.2f}')
        linie("M"+"L".join(puncte), clasa)

    linie("M90 35V220H550", "ajutor")
    linie("M90 220L490 60")
    linie("M290 220V140", "linie2 punctat")
    for x, y in [(0, 0), (1, 0), (2, 1)]:
        punct(90+200*x, 220-160*y, "plin2")
        text(90+200*x, 246, str(x))
    text(54, 65, "1")
    text(53, 145, "0,5")
    text(210, 54, "predicție = 0,5 × total")
    text(409, 184, "două probe la zero")
    text(565, 246, "total")
    gata(260, "Dreapta ratează cu o jumătate ambele probe cu un bec aprins")

    linie("M125 22V260H435M345 40V150", "ajutor punctat")
    for y, grupa, nume in [(40, "linie", "x = (1; 1)"), (150, "linie2", "w = (1; 0,5)")]:
        linie(f"M125 260L345 {y}", grupa)
        punct(345, y, "plin" if y == 40 else "plin2")
        text(457, y+5, nume)
    text(401, 101, "0,5")
    text(110, 280, "0")
    text(345, 280, "1")
    gata(295, "Doi vectori din aceeași origine și distanța verticală dintre vârfuri")

    linie("M130 42V242H330V42Z", "ajutor")
    linie("M230 42L330 142", "linie2")
    for a in range(2):
        for b in range(2):
            punct(130+200*a, 242-200*b, "plin2" if a*b else "plin")
    for t, nume in [(0, "0"), (.5, "0,5"), (1, "1")]:
        text(130+200*t, 270, nume)
        text(95, 247-200*t, nume)
    text(130, 23, "x₂")
    text(372, 248, "x₁")
    text(484, 50, "Doar (1; 1) trece.")
    text(484, 148, "x₁ + x₂ = 1,5")
    gata(285, "Granița porții ȘI taie laturile de sus și din dreapta la jumătate")

    for centru, functie, nume, clasa in [(160, sigmoid, "Sigmoidă", "linie"), (480, relu, "ReLU", "linie2")]:
        text(centru, 23, nume)
        linie(f"M{centru-130} 198h260M{centru} 40V206", "ajutor")
        for t in [-2, 0, 2]:
            text(centru+60*t, 228, str(t))
        linie(f"M{centru-120} 128h240", "ajutor punctat")
        text(centru-141, 133, "1")
        curba(functie, centru, 198, 60, 70, -2, 2, clasa)
    gata(244, "Aceleași axe pentru sigmoida netedă și rampa cu un colț în origine")

    linie("M80 28V240H580", "ajutor")
    curba(lambda w: (w-3)**2, 80, 240, 80, 20, 0, 6)
    linie("M80 60L200 240", "linie2 punctat")
    for w in [0, .6, 3, 6]:
        punct(80+80*w, round(240-20*(w-3)**2, 2))
        text(80+80*w, 266, str(w).replace(".", ","))
    text(55, 66, "9")
    text(80, 20, "cost")
    text(320, 66, "Panta la plecare este −6.")
    text(602, 245, "w")
    gata(280, "Parabola pierderii, tangenta la zero și prima deplasare spre minim")

    for x, nume in [(90, "Intrări"), (300, "Strat ascuns"), (535, "Ieșire")]:
        text(x, 26, nume)
    for y in [90, 210]:
        for yy in [90, 210]:
            linie(f"M90 {y}L300 {yy}")
        linie(f"M300 {y}L535 150", "linie2")
    for x, y, nume in [(90, 90, "x₁"), (90, 210, "x₂"), (300, 90, "h₁"),
                       (300, 210, "h₂"), (535, 150, "p")]:
        piese.append(f'<circle class="fond" cx="{x}" cy="{y}" r="29"/>')
        piese.append(f'<circle class="linie" cx="{x}" cy="{y}" r="29"/>')
        text(x, y+5, nume)
    text(416, 100, "× 1")
    text(416, 210, "× (−1)")
    gata(255, "Patru legături spre cei doi neuroni ascunși și două spre ieșire")
    return rezultat


def egal(a, b):
    if isinstance(b, (tuple, list)):
        assert len(a) == len(b), (a, b)
        for x, y in zip(a, b):
            egal(x, y)
    else:
        assert isclose(a, b, abs_tol=1e-9), (a, b)


def produs(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b))


def inmulteste(a, b):
    return [[produs(rand, col) for col in zip(*b)] for rand in a]


def softmax(s, t=1):
    e = [exp(x/t) for x in s]
    return [x/sum(e) for x in e]


def verifica():
    md = pagina.read_text(encoding="utf-8")
    assert re.findall(r"^## (\d+)\.", md, re.M) == list(map(str, range(1, 15)))
    assert md.count("\n# ") == 0 and md.startswith("# ")
    assert sorted(re.findall(r"^\[\[DEMO:(\w+)\]\]$", md, re.M)) == ["gradient", "neuron", "softmax"]
    assert md.count("[[DEMO:") == 3 and not re.search(r"FIG\d", md)
    assert re.findall(r"```svg\n(.*?)\n```", md, re.S) == figuri()
    for bloc in re.findall(r"```text\n(.*?)\n```", md, re.S):
        for linie in bloc.splitlines():
            assert len(linie) <= 72, linie
    continut = re.sub(r"```svg.*?```", "", md, flags=re.S)
    continut = continut.replace("{,}", ",").replace("−", "-")
    assert 8000 <= len(continut.split()) <= 11000

    def afisat(x, n=6):
        rezultat = f"{x:.{n}f}".replace(".", ",")
        assert rezultat in continut, (rezultat, x)
        return rezultat

    def rand(*valori):
        cautat = "| " + " | ".join(str(x).replace(".", ",") for x in valori) + " |"
        assert cautat in continut, cautat

    date = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for a, b in date:
        rand(a, b, a+b, a*b)
        egal(int(sigmoid(a+b-1.5) >= .5), a*b)
    for bias, cost in [(0, .125), (-.25, .0625)]:
        erori = [.5*(a+b)+bias-a*b for a, b in date]
        egal(produs(erori, erori)/len(date), cost)
        afisat(cost, len(str(cost))-2)
    x, w = [1, 1], [1, .5]
    egal([produs(x, x), produs(w, w), produs(w, x)], [2, 1.25, 1.5])
    egal(sum((u-v)**2 for u, v in zip(x, w)), .25)
    egal(inmulteste([w, w[::-1]], [[1, 1], [1, 0]]), [[1.5, 1], [1.5, .5]])
    for z in [-1, 0, .5, 1, 2]:
        egal(relu(z)-relu(z-1), min(1, max(0, z)))
    for v in [exp(1), exp(-.5), 1+exp(-.5), sigmoid(.5)]:
        afisat(v)

    scores = [2, 1, .1]
    p = softmax(scores)
    for nume, s, prob in zip(["cub", "cilindru", "obstacol"], scores, p):
        rand(nume, s, afisat(exp(s)), afisat(prob))
    afisat(sum(map(exp, scores)))
    for j in [0, 2]:
        afisat(-log(p[j]))
    egal(softmax([s-2 for s in scores]), p)
    g = [v-(i == 0) for i, v in enumerate(p)]
    for v in g:
        afisat(v)
    w = 0
    for i in range(4):
        grad = 2*(w-3)
        rand(i, f"{w:g}", f"{(w-3)**2:.8g}", f"{grad:g}")
        w -= .1*grad
    for eta in [.1, .5, 1, 1.1]:
        egal(6*eta-3, (1-2*eta)*(-3))
    egal([6*.5, 6-2*(6-3)], [3, 0])

    imagine = [[0, 1, 0, 1]]*2
    filtru = [[-.5, .5]]*2
    def aplica(f):
        return [sum(produs(r[c:c+2], k) for r, k in zip(imagine, f))
                for c in range(len(imagine[0])-len(f[0])+1)]
    contrast = aplica(filtru)
    egal(contrast, [1, -1, 1])
    egal(aplica([r[::-1] for r in filtru[::-1]]), [-1, 1, -1])
    egal(len(contrast)*sum(map(len, filtru)), 12)
    x = [int(relu(z) > .5) for z in contrast[::2]]
    egal(x, [1, 1])

    def detector(t, intrare):
        h = [relu(produs(t[2*i:2*i+2], intrare)+t[4+i]) for i in range(2)]
        z = produs(t[6:8], h)+t[8]
        return h, z, sigmoid(z), -log(sigmoid(z))

    t = [1, .5, .5, 1, -.5, -.5, 1, -1, 0]
    h, z, prob, cost = detector(t, x)
    egal([h, z, prob, cost], [[1, 1], 0, .5, log(2)])
    afisat(cost)
    delta = prob-1
    egal(-prob*(1-prob)/prob, delta)
    ascuns = [delta*v*(a > 0) for v, a in zip(t[6:8], h)]
    grad = [d*a for d in ascuns for a in x]+ascuns+[delta*a for a in h]+[delta]
    dx = [produs(ascuns, t[j:4:2]) for j in range(2)]
    egal(dx, [-.25, .25])
    # Diferențe centrate, independente de formulele retropropagării.
    for i, d in enumerate(grad+dx):
        def pierdere(pas):
            valori = t+x
            valori[i] += pas
            return detector(valori[:9], valori[9:])[3]
        egal((pierdere(1e-5)-pierdere(-1e-5))/2e-5, d)
    nou = [a-.1*d for a, d in zip(t, grad)]
    for a, d, b in zip(t, grad, nou):
        rand(f"{a:g}", f"{d:g}", f"{b:g}")
    h, z, prob, cost = detector(nou, x)
    egal([h, z, h[0]*nou[6], h[1]*nou[7]], [[1.15, .85], .45, 1.2075, -.8075])
    for v in [prob, cost, detector(nou, [0, 0])[2]]:
        afisat(v)
    assert prob > .5
    opus = detector(t, [0, 0])[2]
    egal([(delta+opus)/2, (grad[6]+opus*0)/2], [0, -.25])
    egal(t[0]-.1*(grad[0]+.1*t[0]), 1.04)

    m = u = c = adam = 0
    for i, d in enumerate([delta, opus], 1):
        m = .8*m+.2*d
        u = .9*u+.1*d*d
        c -= .1*m
        mh, uh = m/(1-.8**i), u/(1-.9**i)
        adam -= .1*mh/(sqrt(uh)+.01)
        egal([m, u, c, uh], [[-.1, .025, .01, .25], [.02, .0475, .008, .25]][i-1])
        afisat(adam)
    afisat(mh)
    egal([1-.8**2, 1-.9**2], [.36, .19])

    vocabular = "Robotul vede un cub cilindru obstacol".split()
    E = [[1, 0], [0, 0], [0, 1], [1, 1], [-1, 0], [0, -1]]
    pozitii = [[0, 0], [0, 1], [1, 0]]
    adrese = [vocabular.index(cuv) for cuv in "Robotul vede un".split()]
    egal(adrese, [0, 1, 2])
    X = [[a+b for a, b in zip(E[i], loc)] for i, loc in zip(adrese, pozitii)]
    egal(X, [[1, 0], [0, 1], [1, 1]])
    Wq, Wk, Wv = [[0], [log(2)]], [[1], [0]], [[1, 0], [0, 1]]
    Q, K, V = [inmulteste(X, matrice) for matrice in [Wq, Wk, Wv]]
    egal(Q, [[0], [log(2)], [log(2)]])
    egal(K, [[1], [0], [1]])
    egal(V, X)
    def atentie(semn):
        return [softmax([semn*produs(q, k)/sqrt(len(k)) for k in K[:i+1]])
                + [0]*(len(K)-i-1) for i, q in enumerate(Q)]
    A = atentie(1)
    egal(A, [[1, 0, 0], [2/3, 1/3, 0], [.4, .2, .4]])
    egal([sum(v > 0 for r in A for v in r), sum(map(len, A))], [6, 9])
    O = inmulteste(A, V)
    egal(O, [[1, 0], [2/3, 1/3], [.8, .6]])
    egal(inmulteste(A, [[0, 0]]+V[1:])[-1], [.4, .6])
    A2 = atentie(-1)
    egal(A2[-1], [.25, .5, .25])
    alt = inmulteste(A2, V)[-1]
    egal(alt, [.5, .75])
    egal([(a+b)/2 for a, b in zip(O[-1], alt)], [.65, .675])
    r = [a+b for a, b in zip(X[-1], O[-1])]
    mu = sum(r)/len(r)
    var = sum((a-mu)**2 for a in r)/len(r)
    u = [(a-mu)/sqrt(var+.03) for a in r]
    egal([r, mu, var, u], [[1.8, 1.6], 1.7, .01, [.5, -.5]])
    B1, B2 = [[1, 0], [0, 1]], [[1, 1], [0, 0]]
    activ = [relu(a) for a in inmulteste([u], B1)[0]]
    f = inmulteste([activ], B2)[0]
    H = [a+b for a, b in zip(u, f)]
    egal([activ, f, H], [[.5, 0], [.5, .5], [1, 0]])
    D = [scores, [0, 1, -1]]
    egal(inmulteste([H], D)[0], scores)
    def marime(matrice):
        return sum(map(len, matrice))
    parti = [marime(E), marime(pozitii), marime(Wq)+marime(Wk), marime(Wv),
             2*len(u), marime(B1)+len(activ)+marime(B2)+len(f), marime(D)]
    egal(parti, [12, 6, 4, 4, 4, 12, 6])
    egal([sum(parti), sum(parti)+len(t), sum(parti)+len(H)*3], [48, 57, 54])
    afisat(softmax(scores+[0]*3)[0])
    D2 = [[a-.1*hi*d for a, d in zip(linie, g)] for linie, hi in zip(D, H)]
    rand(*[afisat(a) for a in D2[0]])
    egal(D2[1], D[1])
    rand(*D[1])
    afisat(softmax(inmulteste([H], D2)[0])[0])
    for temp in [.5, 1, 2]:
        rand(temp, *[afisat(v) for v in softmax(scores, temp)])
    afisat(sum(p[:2]))
    assert .4 < p[0] < .8 < sum(p[:2]) and .8 < softmax(scores, .5)[0]
    afisat(sum(p[:2])/2)
    for v in [sigmoid(1), -log(sigmoid(1)), -log(sigmoid(-1))]:
        afisat(v)
    a, zgomot, estimat = .8, -.5, -.4
    b = sqrt(1-a*a)
    pixel = a*imagine[0][1]+b*zgomot
    egal([b, pixel, (estimat-zgomot)**2, (pixel-b*estimat)/a], [.6, .5, .01, .925])
    print("OK — 14 secțiuni, 6 figuri, 3 demonstrații, scheme de cel mult 72 de caractere.")
    print("OK — regresie, neuroni, gradient, 9 parametri și 2 intrări verificați numeric, optimizatori.")
    print("OK — imagine, atenție, Transformer, antrenare, temperatură, preferințe și difuzie.")


if __name__ == "__main__":
    verifica()
