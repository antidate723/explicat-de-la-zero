"""Reface exemplele de pe tablă. Nu comunică cu nicio rețea."""
from decimal import Decimal as D


def verifica(nume, rezultat, asteptat):
    if rezultat != asteptat:
        raise ValueError(f"{nume}: {rezultat!r} != {asteptat!r}")
    print(nume, rezultat)


# Parametrii din chainparams.cpp și puteri fictive, în unități egale.
verifica("Secunde", (D("2.5") * 60, 1 * 60), (150, 60))
verifica("Ponderi (%)", [100 * 6 / (6 + x) for x in (4, 94)], [60, 6])

ana, bogdan, suma, nonce = 5, 1, 2, 7
verifica("Total inițial", ana + bogdan, 6)


def transfer(a, b, x):
    if not 0 <= x <= a:
        return a, b, False
    return a - x, b + x, True


a, b, succes = transfer(ana, bogdan, suma)
verifica("După transfer", (a, b, a+b, nonce+1, succes), (3, 3, 6, 8, True))
verifica("Sold insuficient", transfer(ana, bogdan, 6), (5, 1, False))
verifica("Permisiune", (a - 3, 3 - 3), (0, 0))

# Stiva are vârful în dreapta. SUB scoate întâi descăzutul.
stiva = []
urme = []
for op in (suma, ana, "SUB", bogdan, suma, "ADD"):
    if op == "SUB":
        stiva.append(stiva.pop() - stiva.pop())
    elif op == "ADD":
        stiva.append(stiva.pop() + stiva.pop())
    else:
        stiva.append(op)
    urme.append(stiva.copy())
verifica("Stivă", urme, [[2], [2, 5], [3], [3, 1], [3, 1, 2], [3, 3]])

gwei = 10**9
wei = gwei**2
verifica("Conversii", (gwei, wei), (1000000000, 1000000000000000000))
limita, consum, baza, prioritate, plafon = 60000, 50000, 20, 2, 30
varf = min(prioritate, plafon - baza)
pret = baza + varf
ars, bonus = consum*baza, consum*varf
taxa = consum*pret
verifica("Gaz", (limita-consum, plafon-baza, varf, pret, limita*plafon),
         (10000, 10, 2, 22, 1800000))
verifica("gwei", (ars, bonus, taxa, ars+bonus), (1000000, 100000, 1100000, taxa))
sold = D("0.01")
verifica("ETH", tuple(D(x)/gwei for x in (limita*plafon, ars, bonus, taxa))
         + (sold-D(taxa)/gwei,), tuple(map(D, ("0.0018","0.001","0.0001","0.0011","0.0089"))))
verifica("Plafon strâns", (21-baza, min(prioritate, 21-baza)+baza), (1, 21))


def taxa_urmatoare(b, u, t):
    delta = b * abs(u-t) // t // 8
    return b + max(1, delta) if u > t else b - delta


tinta = 10_000_000
verifica("Blocuri", (2*tinta, 15_000_000-tinta, D(5_000_000)/tinta), (20_000_000, 5_000_000, D("0.5")))
verifica("Bază nouă în gwei", [D(taxa_urmatoare(baza*gwei, u, tinta))/gwei
          for u in (15_000_000, tinta, 5_000_000)], [D("21.25"), 20, D("18.75")])
verifica("Diferență", D(baza)/2/8, D("1.25"))
verifica("Rotunjire minimă", taxa_urmatoare(1, tinta+1, tinta), 2)

greutati = [4, 3, 2, 1]
total = sum(greutati)
prag = (2*total+2)//3
verifica("Voturi", (total, 2*total, prag, sum(greutati[:2]), 2*prag-total),
         (10, 20, 7, 7, 4))
verifica("Recompense fictive", [14*x//prag for x in greutati[:2]], [8, 6])
verifica("Penalizare fictivă", 4-1, 3)
verifica("Lot", (6*10, 12+6*2, (12+6*2)//6), (60, 24, 4))

# Angajamente de jucărie în subgrupul de ordin 11 modulo 23.
def c(v, r):
    return pow(2, v, 23)*pow(3, r, 23) % 23


verifica("Baze", [pow(x, 11, 23) for x in (2, 3)], [1, 1])
verifica("Angajament", (2**2, 3**3, 4*27, 108//23, c(2, 3)), (4, 27, 108, 4, 16))
verifica("Rest și total", (c(3, 1), c(5, 4), c(3, 1)*c(2, 3)%23), (1, 16, 16))
verifica("Garanție (%)", [100*x//2 for x in (3, 1)], [150, 50])
verifica("LUNA fictiv", [D(2)/p for p in (D(2), D("0.5"), D("0.1"))], [1, 4, 20])
oferta = a+b+3-1
circulatie = oferta-2
verifica("Ofertă", (oferta, circulatie, circulatie+1, circulatie*2, 10*2), (8, 6, 7, 12, 20))
verifica("Punte", (a-2, 2+2, (2+2)-2), (1, 4, 2))

verifica("Permisiune disponibilă", min(a, 3), 3)
verifica("Voturi fără primul validator", sum(greutati[1:]), 6)
verifica("Suprapunere", (2*prag, 2*prag-total, 14//prag), (14, 4, 2))
verifica("Factori Pedersen", (2**3, 8*3, 3+1, 2**5, 3**4), (8, 24, 4, 32, 81))
verifica("Bilete libere și reprezentări", (b-2)+2, b)

# Verifică și transcrierea numerelor în pagina din proiect.
from pathlib import Path
import re

pagina = Path(__file__).with_name("altcoin.md")
if pagina.exists():
    md = pagina.read_text(encoding="utf-8")
    verifica("Titluri", len(re.findall(r"^# ", md, re.M)), 1)
    verifica("Demo", md.splitlines().count("[[DEMO:gaz]]"), 1)
    for rezultat in (a, b, taxa, ars, bonus, limita, consum, limita*plafon):
        scris = f"{rezultat:,}".replace(",", " ")
        if scris not in md.replace(r"\,", " "):
            raise ValueError(f"Lipsește valoarea {scris}")
    for rezultat in (D(taxa)/gwei, sold-D(taxa)/gwei, D(ars)/gwei,
                      D(bonus)/gwei, D(taxa_urmatoare(baza*gwei, 15_000_000, tinta))/gwei):
        scris = str(rezultat).replace(".", ",")
        if scris not in md.replace("{,}", ","):
            raise ValueError(f"Lipsește valoarea {scris}")
    for desen in re.findall(r"^```text\n(.*?)^```", md, re.M | re.S):
        if any(len(rand) > 72 for rand in desen.splitlines()):
            raise ValueError(desen)
    for inceput, sfarsit in [(r"\[", r"\]"), (r"\(", r"\)")]:
        verifica("Delimitatori " + inceput, md.count(inceput), md.count(sfarsit))
