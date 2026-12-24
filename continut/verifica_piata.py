"""Reface exemplele din piata.md, fără rețea sau pachete externe."""
from decimal import Decimal as D, getcontext
from pathlib import Path
import re

getcontext().prec = 50


def verifica(nume, valoare, rezultat):
    tinta = D(rezultat)
    rotunjit = D(valoare).quantize(tinta)
    if rotunjit != tinta:
        raise ValueError(f"{nume}: {valoare} diferă de {tinta}")
    print(nume, str(rotunjit).replace(".", ","))


x, y, suma = D(100), D(200000), D(20000)
p = y / x
verifica("Preț inițial", p, "2000")
verifica("Estimare ETH", suma / p, "10")
cerere, oferta = p - 10, p
verifica("Spread", oferta - cerere, "10")
cost = 4 * oferta + 6 * (oferta + 20)
verifica("Prima treaptă", 4 * oferta, "8000")
verifica("A doua treaptă", 6 * (oferta + 20), "12120")
verifica("Total", cost, "20120")
verifica("Preț mediu", cost / 10, "2012")
verifica("Abatere procentuală", (cost / 10 / oferta - 1) * 100, "0.6")
verifica("Rest neexecutat", 10 - 4, "6")
verifica("Capitalizare ipotetică", p * 1000000, "2000000000")
verifica("Încasare din cerere", 3 * cerere + 7 * 1950, "19620")
verifica("Solduri clienți", suma + 5000, "25000")

k = x * y
f = D("0.3") / 100
a = suma * (1 - f)
q = x * a / (y + a)
xn, yn = x - q, y + suma
verifica("Produs", k, "20000000")
verifica("Produs la preț fix", (x - suma / p) * yn, "19800000")
verifica("Comision", suma * f, "60")
verifica("Intrare efectivă", a, "19940")
verifica("Rezervă de calcul", y + a, "219940")
verifica("ETH primiți", q, "9.066109")
verifica("ETH rămași", xn, "90.933891")
verifica("USDC rămași", yn, "220000")
verifica("Produs efectiv", xn * yn, "20005456.03")
verifica("Produs de calcul", xn * (y + a), str(k))
verifica("Cotație nouă", yn / xn, "2419.34")
verifica("Medie", suma / q, "2206.02")
verifica("Abatere procentuală", (suma / q / p - 1) * 100, "10.3009")
ideal = x * suma / yn
verifica("Fără comision", ideal, "9.090909")
verifica("Efectul curbei", suma / p - ideal, "0.909091")
verifica("Efectul taxei", ideal - q, "0.024800")
verifica("Diferență totală", suma / p - q, "0.933891")
verifica("Limită ipotetică", q * D("0.99"), "8.975448")
verifica("Diferență între piețe", yn / xn - p, "419.34")

pret_nou = D(1280)
r = pret_nou / p
xx = (k / pret_nou).sqrt()
yy = k / xx
pastrare = x * pret_nou + y
rezervor = xx * pret_nou + yy
verifica("Raport prețuri", r, "0.64")
verifica("Radical", r.sqrt(), "0.8")
verifica("Rezervă ETH", xx, "125")
verifica("Rezervă USDC", yy, "160000")
verifica("Păstrare", pastrare, "328000")
verifica("Rezervor", rezervor, "320000")
verifica("Diferență", rezervor - pastrare, "-8000")
verifica("Pierdere procentuală", (rezervor / pastrare - 1) * 100, "-2.4390")
verifica("Formula generală", 2 * r.sqrt() / (1 + r), str(rezervor / pastrare))

g, datorie, prag = D(8), D(9600), D("0.8")
verifica("ETH liberi", q - g, "1.066109")
verifica("Garanție", g * p, "16000")
verifica("Plafon inițial", g * p * D("0.7"), "11200")
verifica("Datorie procentuală", datorie / (g * p) * 100, "60")
verifica("Valoare ajustată", g * p * prag, "12800")
verifica("Sănătate", g * p * prag / datorie, "1.3333")
verifica("Preț critic", datorie / (g * prag), "1500")
scazut = D(1440)
verifica("Garanție depreciată", g * scazut, "11520")
verifica("Sănătate după scădere", g * scazut * prag / datorie, "0.96")
plata = datorie / 2
luat = plata * D("1.05") / scazut
verifica("Rambursare", plata, "4800")
verifica("Garanție cedată în USDC", luat * scazut, "5040")
verifica("Bonus", luat * scazut - plata, "240")
verifica("ETH cedați", luat, "3.5")
verifica("ETH rămași blocați", g - luat, "4.5")
verifica("Sold datorie", datorie - plata, "4800")
verifica("Sănătate finală", (g - luat) * scazut * prag / (datorie - plata), "1.08")
dobanda = datorie * D("0.05")
verifica("Dobândă anuală", dobanda, "480")
verifica("Noua datorie", datorie + dobanda, "10080")
verifica("Prag după dobândă", (datorie + dobanda) / (g * prag), "1575")
verifica("Dobândă distribuită", dobanda - 48, "432")
verifica("Randament procentual", (dobanda - 48) / suma * 100, "2.16")
verifica("Participație după emisiune", D(110) / 1100 * 100, "10")
verifica("Participație inițială", D(100) / 1000 * 100, "10")

mm = D("0.005")
for levier, rezultat in [(2, "1005.03"), (5, "1608.04"), (10, "1809.05"), (20, "1909.55")]:
    marja = p / levier
    limita = p * (1 - D(1) / levier) / (1 - mm)
    verifica(f"Levier {levier}", limita, rezultat)
    verifica("Egalitate la prag", marja + limita - p - limita * mm, "0.000000")
verifica("Marjă", p / 10, "200")
verifica("Pierdere", 1900 - p, "-100")
verifica("Scădere procentuală", (1900 / p - 1) * 100, "-5")
verifica("Pierdere procentuală din marjă", (1900 - p) / (p / 10) * 100, "-50")
verifica("Funding", p * D("0.0001"), "0.20")

verifica("Preț mediu peste prima ofertă", cost / 10 - oferta, "12")
verifica("Rezervă la preț fix", x - suma / p, "90")
verifica("Garanție la limită", datorie / prag, "12000")
verifica("Factor la limită", prag * g * 1500 / datorie, "1")
verifica("Bilanț ETH", (q - g) + (g - luat) + luat, "9.066109")
verifica("Bilanț datorie", plata + (datorie - plata), "9600")
verifica("Bilanț USDC în rezervor", y + a + suma * f, "220000")

pagina = Path(__file__).with_name("piata.md")
if pagina.exists():
    md = pagina.read_text(encoding="utf-8")
    for demo in ("amm", "levier"):
        if md.splitlines().count("[[DEMO:" + demo + "]]") != 1:
            raise ValueError(demo)
    for desen in re.findall(r"```text\n(.*?)\n```", md, re.S):
        if max(map(len, desen.splitlines())) > 72:
            raise ValueError(desen)
    if len(re.findall(r"^# ", md, re.M)) != 1:
        raise ValueError("Titlu")
    for deschide, inchide in [(r"\[", r"\]"), (r"\(", r"\)")]:
        if md.count(deschide) != md.count(inchide):
            raise ValueError(deschide)
print("Verificările au trecut.")
