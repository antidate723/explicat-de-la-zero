"""Recalculare independentă a exemplului. Datele de intrare sunt ipotezele paginii."""
from math import sqrt, sin, pi, exp, log, isclose
from pathlib import Path
import re

def calc(nume, *valori):
    print(nume, *(f"{v:.10g}" if isinstance(v, float) else v for v in valori))

def egal(a, b):
    assert isclose(a, b, rel_tol=1e-8, abs_tol=1e-10), (a, b)

litera = ord("A")
calc("Cod", litera, format(litera, "08b"), 2**6 + 2**0)
retea, hz, adaptor, usb = 230, 50, 65, 20
wh, nominal, serie, scris, joc, cpu = 60, 14.8, 4, 10, 45, 28
aer, rt, prag = 25, 2.2, 95
ora = 60 * 60
calc("Bilanț", adaptor/usb, scris/usb, scris*ora, wh*ora, wh/scris, joc-scris)
varf = retea*sqrt(2)
calc("Rețea", 1/hz, 1/(2*hz), varf, varf-2*.8, retea**2, 2*retea**2)
cap = 100e-6
calc("Rezervor", cap*320, cap*320**2/2, .2*.008/cap, 320-.2*.008/cap)

