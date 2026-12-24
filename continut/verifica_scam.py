"""Reface exemplele din lecție, fără acces la internet."""
from decimal import Decimal as D, ROUND_HALF_UP, getcontext
from fractions import Fraction
from pathlib import Path
import re

getcontext().prec = 80


def verifica(obtinut, asteptat):
    if obtinut != asteptat:
        raise ValueError(f"Am obținut {obtinut}, așteptam {asteptat}")


def bani(suma):
    return D(suma).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def lei(suma):
    return f"{bani(suma):,.2f}".replace(",", " ").replace(".", ",")


depunere, rata, luna, an = 1000, D(1) / 100, 30, 365


def sold(zile):
    return depunere * (1 + rata) ** zile


s = D(depunere)
for zi in range(1, an + 1):
    s += s * rata
    if zi in (1, 2, luna, an):
        verifica(bani(s), bani(sold(zi)))
        print("Ziua", zi, lei(s))

verifica(sold(1) - depunere, 10)
verifica(lei(sold(2) - sold(1)), "10,10")
verifica(lei(sold(2)), "1 020,10")
verifica(depunere * (1 + an * rata), 4650)
verifica(round(s / depunere, 6), D("37.783434"))
verifica(lei(s), "37 783,43")
procent = (s / depunere - 1) * 100
verifica(lei(procent), "3 678,34")
print("Randament anual", lei(procent), "%")

g = bani(sold(luna) - depunere)
verifica(lei(g), "347,85")
verifica(g / depunere, D("0.34785"))
n, casa = 10, D(0)
randuri = []
for i in range(1, 9):
    plata = n * g
    necesar = max(0, plata - casa)
    # Transformăm în bani întregi pentru împărțirea cu rotunjire în sus.
    unitati = depunere * 100
    m = (int(necesar * 100) + unitati - 1) // unitati
    rest = casa + m * depunere - plata
    verifica(0 <= rest < depunere, True)
    rand = f"| {i} | {n} | {lei(casa)} | {lei(plata)} | {m} | {lei(rest)} |"
    randuri.append(rand)
    print(rand)
    if i == 1:
        verifica(lei(plata - 3 * depunere), "478,50")
    if i == 2:
        verifica(necesar / depunere, D("4.3484"))
    if i == 4:
        veniti = m - 1
        disponibil = casa + veniti * depunere
        lipsa = plata - disponibil
        incasat = (i - 1) * g
        verifica(veniti, 8)
        verifica(lei(disponibil), "8 042,45")
        verifica(lei(lipsa), "653,80")
        verifica(lei(lipsa - g), "305,95")
        verifica(lei(incasat), "1 043,55")
        verifica(lei(incasat - depunere), "43,55")
        print("Deficit în scenariul real al poveștii", lei(lipsa))
    casa, n = rest, n + m

niveluri = [2**j for j in range(3)]
verifica(niveluri, [1, 2, 4])
verifica(sum(niveluri), 2**len(niveluri) - 1)
verifica(niveluri[-1] - sum(niveluri[:-1]), 1)

x = y = depunere
k = x * y
y += depunere
q = x - Fraction(k, y)
x -= q
verifica((k, q, x, y), (1000000, 500, 500, 2000))
verifica((y / x, q * y / x), (4, 2000))
for nume, rezultat in (("Primul vânzător", "1 000,00"), ("Bogdan", "333,33")):
    plata = y - Fraction(k, x + q)
    verifica(plata, y * q / (x + q))
    x, y = x + q, y - plata
    verifica(x * y, k)
    valoare = D(plata.numerator) / plata.denominator
    verifica(lei(valoare), rezultat)
    print(nume, lei(valoare), "Rezerve", x, y)
verifica(x, 1500)
verifica(lei(depunere - valoare), "666,67")
verifica(lei(D(y.numerator) / y.denominator), "666,67")
verifica((min(q, 10), min(q, q + 1)), (10, 500))

baza = len("0123456789ABCDEF")
h = len("AB") + len("9F")
libere = 40 - h
verifica((baza, h, baza**h, libere), (16, 4, 65536, 36))
verifica(baza**h * baza**libere, baza**40)
print("Probabilitate", Fraction(1, baza**h), "Șiruri compatibile", baza**libere)

# Verifică și transcrierea în fișierul Markdown alăturat.
text = Path(__file__).with_name("scam.md").read_text(encoding="utf-8")
verifica(re.findall(r"^\| \d+ \| .*", text, re.M), randuri)
for suma in (s, procent, g, disponibil, lipsa, lipsa - g, incasat,
             incasat - depunere, valoare, depunere - valoare):
    vizibil = text.replace(r"\,", " ").replace("{,}", ",")
    verifica(lei(suma) in vizibil, True)
verifica(re.findall(r"^\[\[DEMO:(\w+)\]\]$", text, re.M), ["ponzi", "adrese"])
verifica(len(re.findall("^# ", text, re.M)), 1)
capitole = re.findall(r"^## (\d+)\. ", text, re.M)
verifica(list(map(int, capitole)), list(range(1, len(capitole) + 1)))
desene = re.findall(r"^```text\n(.*?)^```$", text, re.M | re.S)
verifica(2 * len(desene), text.count("```"))
for desen in desene:
    for linie in desen.splitlines():
        if len(linie) > 72:
            raise ValueError(f"{len(linie)} caractere: {linie}")
print("Verificări trecute.", len(desene), "desene.")
