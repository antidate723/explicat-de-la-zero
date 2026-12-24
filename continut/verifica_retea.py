"""Reface exemplele din retea.md. Date publice de test, fără bani reali."""
from collections import defaultdict, deque
from decimal import Decimal
from fractions import Fraction
from hashlib import pbkdf2_hmac, sha256
import hmac
from itertools import combinations
from math import ceil
from pathlib import Path
import re


def verifica(obtinut, asteptat):
    if obtinut != asteptat:
        raise AssertionError(f"Am obținut {obtinut!r}, așteptam {asteptat!r}")


intrare, bogdan, tarif = 50_000, 20_000, 3
verifica(Decimal(bogdan) / 10**8, Decimal("0.0002"))
verifica(intrare - bogdan, 30_000)
verifica(bogdan + 30_001, 50_001)


def cuvinte(biti):
    # Submulțimea folosită din lista englezească BIP39, indexată de la 0.
    lista = {0: "abandon", 3: "about", 102: "art"}
    verifica(2**11, 2048)
    verifica(2**11 - 1, 2047)
    date = bytes(biti // 8)
    binar = "".join(f"{octet:08b}" for octet in date)
    primul = f"{sha256(date).digest()[0]:08b}"
    control = primul[:biti // 32]
    sir = binar + control
    grupe = [sir[i:i + 11] for i in range(0, len(sir), 11)]
    indici = [int(g, 2) for g in grupe]
    n, ultim, inceput = {128: (12, 3, "00110111"),
                         256: (24, 102, "01100110")}[biti]
    verifica(primul, inceput)
    verifica(indici, [0] * (n - 1) + [ultim])
    verifica(len(sir), n * 11)
    verifica(len(binar) - (n - 1) * 11, 7 if biti == 128 else 3)
    verifica(grupe[-1], "00000000011" if n == 12 else "00001100110")
    verifica(control == "0" * len(control), False)
    print("BIP39", len(date), "octeți,", 2**biti, "șiruri posibile,",
          primul, control, len(sir), "biți,", n, "cuvinte,", grupe[-1], ultim)
    return " ".join(lista[i] for i in indici)


fraza = cuvinte(128)
cuvinte(256)
# Exemplul este integral ASCII, deci normalizarea NFKD nu schimbă nimic.
seed = pbkdf2_hmac("sha512", fraza.encode(), b"mnemonic", 2048)
radacina = hmac.digest(b"Bitcoin seed", seed, "sha512")
indice = 2**31 + 84
verifica(indice, 2_147_483_732)
date = bytes(1) + radacina[:32] + indice.to_bytes(4, "big")
ramura = hmac.digest(radacina[32:], date, "sha512")
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
k = int.from_bytes(radacina[:32], "big")
t = int.from_bytes(ramura[:32], "big")
copil = (k + t) % n
verifica(0 < k < n and t < n and copil != 0, True)
prefixe = [x[:8].hex() for x in (seed, radacina, ramura, copil.to_bytes(32, "big"))]
verifica(prefixe, ["5eb00bbddcf06908", "1837c1be8e2995ec",
                   "db3254aa9427b842", "f36a166922514e2e"])
print("BIP32", indice, *prefixe)
verifica(len(list(combinations("ABC", 2))), 3 * 2 // 2)


def stiva(cheie, semnatura_valida):
    # Simulare simbolică. Nu verifică o semnătură criptografică.
    s = ["s", cheie]
    marimi = [len(s)]
    s.append(s[-1])
    marimi.append(len(s))
    s.append("H(" + s.pop() + ")")
    marimi.append(len(s))
    s.append("H(P)")
    marimi.append(len(s))
    if s.pop() != s.pop():
        return "amprente diferite"
    marimi.append(len(s))
    verifica((s.pop(), s.pop()), ("P", "s"))
    s.append(semnatura_valida)
    verifica(marimi + [len(s)], [2, 3, 3, 4, 2, 1])
    return s[-1]


verifica(stiva("P", True), True)
verifica(stiva("Q", True), "amprente diferite")
verifica(stiva("P", False), False)


def distante(oprite=""):
    vecini = defaultdict(set)
    for a, b in "AC AD CE DF EF EM FG MG".split():
        if a not in oprite and b not in oprite:
            vecini[a].add(b)
            vecini[b].add(a)
    d = {"A": 0}
    coada = deque(d)
    while coada:
        a = coada.popleft()
        for b in sorted(vecini[a]):
            if b not in d:
                d[b] = d[a] + 1
                coada.append(b)
    print("Noduri oprite", oprite or "niciunul", "runde", d)
    return d


d = distante()
verifica(d, dict(A=0, C=1, D=1, E=2, F=2, M=3, G=3))
verifica([sum(r <= i for r in d.values()) for i in range(max(d.values()) + 1)],
         [1, 3, 5, 7])
verifica(distante("E")["M"], 4)
verifica(set(distante("EF")), set("ACD"))
verifica(distante("CD"), {"A": 0})
verifica(len(set(["operator", "operator"])), 1)

baza = (4 + 1 + 1 + 4, 32 + 4 + 1 + 4, 2 * (8 + 1 + 22))
verifica(baza, (10, 41, 62))
b = sum(baza)
extra = 2 + 1 + 1 + 70 + 1 + 33
total = b + extra
greutate = 3 * b + total
v = ceil(Fraction(greutate, 4))
verifica((b, extra, total, 4*b, greutate, v), (113, 108, 221, 452, 560, 140))
v_lung = ceil(Fraction(greutate + 1, 4))
verifica((v_lung, v_lung * tarif), (141, 423))
taxa = tarif * v
rest = intrare - bogdan - taxa
utxo = {("U", 0): intrare}
valoare = utxo.pop(("U", 0))
utxo.update({("T", 0): bogdan, ("T", 1): rest})
verifica((len(utxo), sum(utxo.values()), valoare - sum(utxo.values())),
         (1 - 1 + 2, 49_580, 420))
verifica((rest, intrare - rest, taxa), (29_580, 20_420, 420))
print("T", greutate, "unități,", v, "vB,", taxa, "sat,", utxo)
tinta, vc = 5, 110
nou = v * tinta
verifica((nou, nou - taxa, intrare - bogdan - nou), (700, 280, 29_300))
pachet = v + vc
fc = tinta * pachet - taxa
verifica((pachet, fc + taxa, fc, bogdan - fc), (250, 1250, 830, 19_170))
verifica(Fraction(taxa + fc, pachet), tinta)
verifica((vc * tinta, taxa + vc * tinta), (550, 970))
verifica(Fraction(taxa + vc * tinta, pachet), Fraction("3.88"))
print("RBF", nou, "sat, CPFP", fc, "sat")

grup = [i for i in range(1000) if i <= 99]
blocuri = [i for i in grup if i <= 1]
verifica([(i in grup, i in blocuri) for i in (317, 42, 1)],
         [(False, False), (True, False), (True, True)])
verifica((len(grup), len(blocuri)), (100, 2))
proportie = Fraction(len(blocuri), len(grup))
verifica((100 * proportie, 1 / proportie), (2, 50))
acceptate = 125 - 5
energie = Decimal(3000) / 1000 * 24
cost = energie * Decimal("0.80")
verifica((acceptate, acceptate * 6, energie, cost), (120, 720, 72, Decimal("57.60")))
print("Grup", acceptate * 6, "sat, consum", energie, "kWh, cost", cost, "lei")
h, varf = 900, 902
verifica([max(0, i - h + 1) for i in range(h - 1, varf + 1)], [0, 1, 2, 3])
verifica(varf - h, 2)
verifica([sum([4] * j) for j in (2, 3)], [8, 12])
q = Fraction(51, 100)
verifica((100*q, 100*(1-q), 100*(2*q-1)), (51, 49, 2))
vechi = set("ABC")
verifica((len(vechi), len(vechi - {"C"}), len(vechi | {"D"})), (3, 2, 4))

secret = bytes([7]) * 32
amprenta = sha256(secret).hexdigest()
verifica(amprenta[:16], "4bb06f8e4e3a7715")
m = bogdan * 1000
f = 1000 + m * 100 // 1_000_000
verifica((m, f, f % 1000), (20_000_000, 3000, 0))
dus = bogdan + f // 1000
lb = varf + 18
ld = lb + 40
verifica((dus, lb, ld, ld - lb), (20_003, 920, 960, 40))
a, d1, d2, b0 = 50_000, 10_000, 35_000, 5_000
verifica((a + d1, d2 + b0, d1 + d2), (60_000, 40_000, 45_000))
verifica(bogdan - b0, 15_000)
solduri = (a - dus, d1 + dus, d2 - bogdan, b0 + bogdan)
verifica(solduri, (29_997, 30_003, 15_000, 25_000))
ana, stanga, dreapta, final = solduri
verifica((ana + stanga, dreapta + final), (a + d1, d2 + b0))
dana = stanga + dreapta
verifica((dana, dana - d1 - d2, final - b0), (45_003, 3, bogdan))
verifica(ana - a + dana - d1 - d2 + final - b0, 0)
verifica((intrare - rest) - dus, 417)
print("Lightning", amprenta, lb, ld, solduri)
print("Toate calculele au trecut.")

# Verifică și transcrierea în fișierul local, dacă există.
pagina = Path(__file__).with_name("retea.md")
if pagina.is_file():
    text = pagina.read_text(encoding="utf-8")
    verifica(text.count("[[DEMO:retea]]"), 1)
    verifica(text.count("\n[[DEMO:retea]]\n"), 1)
    verifica(len(re.findall(r"^# ", text, re.M)), 1)
    sectiuni = re.findall(r"^## (\d+)\. ", text, re.M)
    verifica(list(map(int, sectiuni)), list(range(1, 15)))
    desene = re.findall(r"^```text\n(.*?)^```$", text, re.M | re.S)
    verifica(text.count("```"), 2 * len(desene))
    latime = max(len(l) for desen in desene for l in desen.splitlines())
    verifica(latime <= 72, True)
    for sir in prefixe + [amprenta[:16], "29 580", "29 997", "30 003", "20 003"]:
        verifica(sir in text, True)
    print(len(desene), "desene, lățime maximă", latime)
