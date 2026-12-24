"""Recalculează exemplele și compară figurile cu cele din capitol."""
from math import cos, exp, log1p, log10, pi
from pathlib import Path
import re
from xml.etree import ElementTree

pagina = Path(__file__).with_name("adn.md")
adn = "ATGGCTTGGTAA"
n = len(adn)
h, d = 0.34, 2.37  # nm, modelul ADN B
km = (2 + 6) / 2
vmax = 6 * 0.1


def viteza(s):
    return vmax * s / (km + s)


def figura(titlu, inaltime, elemente):
    return "\n".join([f'<svg viewBox="0 0 640 {inaltime}" role="img" aria-label="{titlu}">',
                      *elemente, '</svg>'])


def eticheta(x, y, text):
    return f'<text class="centru" x="{x}" y="{y}">{text}</text>'


def traseu(date, clasa="linie"):
    return f'<path class="{clasa}" d="{date}"/>'


def curba(puncte, clasa):
    coord = " ".join(f"{x:g},{y:.2f}" for x, y in puncte)
    return f'<polyline class="{clasa}" points="{coord}"/>'


def figuri():
    strat = [eticheta(320, 24, "apă la exterior"), eticheta(320, 212, "apă în celulă")]
    for x in range(50, 591, 36):
        for y, sens in [(55, 1), (175, -1)]:
            strat.append(traseu(f"M{x-5} {y}v{49*sens} M{x+5} {y}v{49*sens}", "linie2"))
            strat.append(f'<circle class="plin" cx="{x}" cy="{y}" r="11"/>')
    strat += [eticheta(320, 248, "Cercurile sunt capetele, liniile sunt cozile.")]
    yield figura("Două foi de fosfolipide cu cozile spre interior", 266, strat)

    # Proiecție idealizată, zece perechi pe tură, fără șanțurile elicei.
    pas = 40
    raza = pas * d / (2 * h)
    def y(t, semn):
        return 175 + semn * raza * cos(2 * pi * t / 10)

    elice = [eticheta(320, 20, "Proiecție laterală a celor două catene")]
    for i in range(n):
        elice.append(traseu(f"M{100+pas*i} {y(i,-1):.2f}V{y(i,1):.2f}", "ajutor"))
    for semn, clasa in [(-1, "linie"), (1, "linie2")]:
        elice.append(curba(((100+i*2, y(i/20, semn)) for i in range(20*(n-1)+1)), clasa))
    elice += [traseu("M65 36H50V314H65 M100 330V340H140V330", "ajutor"),
              eticheta(120, 364, "h = 0,34 nm"), eticheta(390, 364, "Diametrul din stânga este 2,37 nm")]
    yield figura("Distanța axială între trepte și diametrul elicei", 382, elice)

    # Triunghi dreptunghic cu catetele 60 și 80, ipotenuza 100.
    felii = ['<circle class="linie" cx="160" cy="135" r="100"/>',
             traseu("M160 135V75H240Z", "ajutor"),
             traseu("M80 75H240", "linie2"),
             eticheta(140, 110, "x"), eticheta(214, 128, "R"),
             traseu("M380 35H580V235H380Z"),
             traseu("M380 35L580 235M580 35L380 235", "ajutor"),
             traseu("M380 75H420M540 75H580", "linie2"),
             traseu("M420 75H540", "ajutor punctat"),
             eticheta(480, 64, "2x"), eticheta(160, 265, "Sferă"),
             eticheta(480, 265, "Cilindru fără cele două conuri"),
             eticheta(320, 297, "La aceeași înălțime vezi un disc și un inel de arii egale.")]
    yield figura("Secțiuni prin axele corpurilor comparate", 316, felii)

    grafic = [traseu("M80 26V270H600"), eticheta(45, 28, "v"),
              eticheta(601, 303, "[S]"), eticheta(60, 291, "0"),
              traseu("M80 60H600", "ajutor punctat"), eticheta(46, 65, "0,6"),
              eticheta(440, 46, "limita vitezei")]
    for s in (2, 4, 8):
        x, y0 = 80 + 25*s, round(270 - 350*viteza(s))
        grafic += [traseu(f"M80 {y0}H{x}V270", "ajutor punctat"),
                   eticheta(x, 293, s), eticheta(46, y0+5, f"{viteza(s):.1f}".replace(".", ",")),
                   f'<circle class="plin2" cx="{x}" cy="{y0}" r="5"/>']
    grafic.append(curba(((80+5*i, 270-350*viteza(i/5)) for i in range(101)), "linie2"))
    yield figura("Viteza reacției crește tot mai lent când adaugi substrat", 320, grafic)


def verifica():
    text = pagina.read_text(encoding="utf-8")

    def rezultat(valoare, zecimale=0):
        scris = f"{valoare:,.{zecimale}f}".replace(",", r"\,").replace(".", "{,}")
        assert scris in text, scris
        return scris

    assert re.findall(r"^\[\[DEMO:(\w+)\]\]$", text, re.M) == ["codon", "pcr"]
    assert text.count("[[DEMO:") == 2 and not re.search(r"FIG\d", text)
    assert len(re.findall("^# ", text, re.M)) == 1
    assert list(map(int, re.findall(r"^## (\d+)\.", text, re.M))) == list(range(1, 15))
    for bloc in re.findall(r"```text\n(.*?)```", text, re.S):
        assert max(map(len, bloc.splitlines())) <= 72
    imagini = re.findall(r"```svg\n(.*?)\n```", text, re.S)
    assert imagini == list(figuri())
    for svg in imagini:
        rad = ElementTree.fromstring(svg)
        assert rad.tag == "svg" and rad.get("role") == "img" and rad.get("aria-label")
        for el in rad.iter():
            assert not set(el.attrib) & {"style", "stroke", "fill", "id", "href"}
            if el.tag == "text":
                x, y = int(el.get("x")), int(el.get("y"))
                assert 9*len(el.text)/2 <= min(x, 640-x), el.text
                assert 16 <= y <= int(rad.get("viewBox").split()[-1])-5

    assert 1000**2 == 1_000_000 and 6*1000 == 6000
    tipar = adn.translate(str.maketrans("ATGC", "TACG"))
    assert tipar[::-1] in text and " ".join(tipar) in text
    gc = adn.count("G") + adn.count("C")
    assert (adn.count("G"), gc, n-gc, 3*gc+2*(n-gc)) == (4, 5, 7, 29)
    for lungime in (n*h, (n-1)*h, 10*h):
        rezultat(lungime, 2 if lungime != 10*h else 1)
    genom = round(3.055, 1)*10**9
    lungime = genom*h/10**9
    raza, R = d/2000, 6/2
    volum = pi*raza**2*2*lungime*10**6
    nucleu = 4*pi*R**3/3
    for valoare, precizie in [(lungime, 3), (2*lungime, 3), (2*lungime/6e-6, 0),
                              (raza*1000, 3), (raza, 6), (2*lungime*1e6, 0),
                              (volum, 2), (nucleu, 2), (100*volum/nucleu, 2),
                              (800*volum/nucleu, 2)]:
        rezultat(valoare, precizie)
    assert 4**n == 2**(2*n) and 2*n/8 == 3
    assert " ".join(format("ACGT".index(b), "02b") for b in adn[:3]) in text
    mb = 2*genom/8/1e6
    assert (mb, 2*mb) == (775, 1550)
    M, e = 4*genom, 1e-10
    p0 = exp(M*log1p(-e))
    rezultat(M*e, 2)
    rezultat(100*p0, 2)
    rezultat(100*(1-p0), 2)

    arn = adn.replace("T", "U")
    assert arn[:4] + arn[4:] == arn and " ".join(arn) in text
    assert len(arn[:4]) == 4 and len(arn[4:]) == 8
    for f, pas, echilibru in [(1/4, 12, 12), (1/2, 9, 6)]:
        assert 12*(1-f)+3 == pas and 3/f == echilibru
    assert 4**2 < 20+1 <= 4**3 and 4**3-3 == 61
    cod = dict(AUG="Met", GCU="Ala", GCC="Ala", GUU="Val", UGG="Trp",
               UAG="Stop", UAA="Stop", UGA="Stop")
    mutant = arn[:7]+"A"+arn[8:]
    for mesaj, produs in [(arn, "Met–Ala–Trp"), (mutant, "Met–Ala")]:
        lant = []
        for i in range(0, n, 3):
            aa = cod[mesaj[i:i+3]]
            if aa == "Stop":
                break
            lant.append(aa)
        assert "–".join(lant) == produs and produs in text
        assert len(lant)-1 == (2 if mesaj == arn else 1)
    assert mutant.replace("U", "T") in text
    for sir in (arn[:4]+arn[5:], arn[:3]+arn[6:], arn[:3]+"A"+arn[3:]):
        assert " ".join(sir[i:i+3] for i in range(0, len(sir), 3)) in text
    rezultat(100*sum(a == b for a, b in zip(arn, mutant))/n, 2)

    assert (12/3, 12/6, km, round(vmax, 1)) == (4, 2, 4, 0.6)
    assert [round(viteza(s), 1) for s in (4, 2, 8)] == [0.3, 0.2, 0.4]
    assert (4-6, 8-6) == (-2, 2)
    co2, apa = 6, 12/2
    oxigen = 2*co2+apa
    assert (apa, oxigen, (oxigen-6)/2) == (6, 18, 6)
    rezultat(log10(1/30), 4)
    rezultat(61.5*log10(1/30), 2)
    assert log10(1) == 0
    assert (2*23, 4*23, 92/2) == (46, 92, 46)
    j = 2/4
    assert (j*j, 2*j*j, 3*j*j) == (1/4, 1/2, 3/4)
    aa_mare, mixt, aa_mic = 6, 4, 0
    copii = 2*(aa_mare+mixt+aa_mic)
    p, q = (2*aa_mare+mixt)/copii, (2*aa_mic+mixt)/copii
    assert (p, q, copii*q, 3/copii) == (0.8, 0.2, 4, 0.15)
    frecvente = p*p, 2*p*q, q*q
    assert [round(x, 2) for x in frecvente] == [0.64, 0.32, 0.04]
    assert round(q*q+p*q, 2) == q
    total = sum(frecvente)-q*q/2
    assert round(total, 2) == 0.98
    rezultat((q*q/2+p*q)/total, 4)
    rezultat(100*p**copii, 2)
    assert [10*2**k for k in range(3)] == [10, 20, 40]
    for numar in (2**30, 10*2**30, 10*2**29):
        rezultat(numar)
    print("OK — 14 secțiuni, 4 figuri SVG, 2 demonstrații, scheme și calcule.")


if __name__ == "__main__":
    verifica()
