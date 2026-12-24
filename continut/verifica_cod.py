"""Recalculează exemplele din cod.md. Rulează cu python3 verifica_cod.py."""
from fractions import Fraction as F
from itertools import product
from math import floor, log2
from pathlib import Path
import re
import struct
import xml.etree.ElementTree as ET

if not __debug__:
    raise RuntimeError("Rulează fără -O pentru verificări prin assert.")
doc = Path(__file__).with_name("cod.md").read_text(encoding="utf-8")


def bits(x, width):
    return format(x, f"0{width}b")


def voltage(x, width):
    return [int(b) * F(4, 5) for b in bits(x, width)]


# Ipotezele electrice, precum și codurile convenite sunt date de intrare.
assert F("3.3") / 11000 == F("0.0003") == F("0.3") / 1000
assert [56 + 660 * F(i, 5) for i in range(5)] == [56, 188, 320, 452, 584]
assert ord("A") == 65 == 4 * 16 + 1 and "A".encode() == bytes([0x41])
assert [2**k for k in reversed(range(8))] == [128, 64, 32, 16, 8, 4, 2, 1]
assert [bits(x, 8) for x in (65, 5, 15)] == ["01000001", "00000101", "00001111"]
assert voltage(5, 8) == [0]*5 + [F(".8"), 0, F(".8")]
for width in (4, 5, 8):
    for x in range(2**width):
        assert sum(int(b) * 2**k for k, b in enumerate(bits(x, width)[::-1])) == x
assert (15 & 1, 15 | 4, 15 ^ 4, ~15 & 15) == (1, 15, 11, 0)
assert (5 << 1, 5 >> 1, (10 << 1) & 15) == (10, 2, 4)

# Codificare independentă a comenzilor RV32I. Simulăm inclusiv apelul și ret.
def immediate(rd, rs, val, op=0x13):
    return ((val & 4095) << 20) | (rs << 15) | (rd << 7) | op


def jal(rd, d):
    return (((d >> 20) & 1) << 31 | ((d >> 1) & 1023) << 21 |
            ((d >> 11) & 1) << 20 | (d & 0xff000) | rd << 7 | 0x6f)


def blt(rs1, rs2, d):
    return (((d >> 12) & 1) << 31 | ((d >> 5) & 63) << 25 |
            rs2 << 20 | rs1 << 15 | 4 << 12 | ((d >> 1) & 15) << 8 |
            ((d >> 11) & 1) << 7 | 0x63)


def signed(x, w):
    return x - (1 << w) if x & (1 << (w-1)) else x


fields = [0, 12, 11, 0, 11, 0x33]
widths = [7, 5, 5, 3, 5, 7]
parts = [bits(v, w) for v, w in zip(fields, widths)]
assert parts == ["0000000", "01100", "01011", "000", "01011", "0110011"]
word = int("".join(parts), 2)
assert (12 << 20, 11 << 15, 11 << 7, 0x33) == (12582912, 360448, 1408, 51)
assert word == 12944819 == 0x00C585B3 and word >> 7 & 31 == 11
octets = word.to_bytes(4, "little")
assert list(octets) == [179, 133, 197, 0] and octets.hex() == "b385c500"
assert sum(x * 256**k for k, x in enumerate(octets)) == word
assert bits(octets[0], 8) == "10110011" and bits(octets[0], 8).count("1") == 5
start = 4096
code = [immediate(11, 0, 0), immediate(12, 0, 1), blt(10, 12, 4120-4104),
        word, immediate(12, 12, 1), jal(0, 4104-4116), immediate(10, 11, 0),
        immediate(0, 1, 0, 0x67)]
memory = {start + 4*i: cmd for i, cmd in enumerate(code)}
memory[4080] = jal(1, start-4080)
assert start+32-4080 == 48 and 4104+32-(4116+32) == -12
assert 4116-16 == 4100 and divmod(4108, 4096) == (1, 12)
assert 9*4096 + 12 == 36876 and list(range(4108, 4112)) == [4108,4109,4110,4111]


def execute(n):
    regs = [0]*32
    regs[10] = n
    pc, trace, tests = 4080, [], []
    while pc != 4084:
        assert len(trace) < 100
        trace.append(pc)
        if pc == 4104:
            tests.append((regs[12], regs[11]))
        w = memory[pc]
        op, rd = w & 127, w >> 7 & 31
        a, b = regs[w >> 15 & 31], regs[w >> 20 & 31]
        imm = signed(w >> 20, 12)
        nxt = pc + 4
        if op == 0x13:
            regs[rd] = a + imm
        elif op == 0x33:
            regs[rd] = a + b
        elif op == 0x63:
            assert w >> 12 & 7 == 4
            d = (w >> 31 << 12 | (w >> 7 & 1) << 11 |
                 (w >> 25 & 63) << 5 | (w >> 8 & 15) << 1)
            if a < b:
                nxt = pc + signed(d, 13)
        elif op == 0x6f:
            d = (w >> 31 << 20 | w & 0xff000 | (w >> 20 & 1) << 11 |
                 (w >> 21 & 1023) << 1)
            regs[rd], nxt = nxt, pc + signed(d, 21)
        else:
            assert op == 0x67
            regs[rd], nxt = nxt, (a + imm) & ~1
        regs[0], pc = 0, nxt
    assert regs[1] == 4084
    return regs[10], trace[1:], tests


result, trace, tests = execute(5)
assert result == 15 and execute(0)[0] == 0 and execute(4)[0] == 10
assert tests == [(1,0), (2,1), (3,3), (4,6), (5,10), (6,15)]
assert trace == [4096,4100] + [4104,4108,4112,4116]*5 + [4104,4120,4124]
assert len(trace[:-1]) == 24 and len(trace) == 25 and trace[-6] == 4108
history = [s for _, s in tests[1:]]
assert [8192+4*j for j in range(6)] == [8192,8196,8200,8204,8208,8212]
assert len(history)*4 == 20 and 8192+20-1 == 8211 and history[2] == 6
assert [32768-16*d for d in range(1,5)] == [32752,32736,32720,32704]
assert 32752+12 == 32764 and 4*16 == 64
returns = []


def factorial(n):
    value = 1 if n <= 1 else n * factorial(n-1)
    returns.append(value)
    return value


assert factorial(4) == 24 and returns == [1,2,6,24]
assert [signed(x, 4) for x in (8,7,11,15)] == [-8,7,-5,-1]
assert signed(251,8) == -5 and 32-4 == 28 and signed(6+2,4) == -8
assert (6+11) % 16 == 1
for w in (4, 8, 12, 32):
    for x in range(min(256, 2**w)):
        assert ((~x & (2**w-1))+1) % 2**w == (-x) % 2**w
for n in (0, 5, 65535, 65536):
    assert sum(range(n+1)) == n*(n+1)//2
assert 65535*65536 == 4294901760
assert 65535*65536//2 == 2147450880 < 2**31-1 == 2147483647 < 65536*65537//2 == 2147516416

# Fracții exacte până la rotunjirea explicită în formatul ales.
def f32(x):
    return struct.unpack(">f", struct.pack(">f", x))[0]


rest = F(1,10)
for bit, tenth in [(0,2),(0,4),(0,8),(1,6),(1,2)]:
    digit, rest = divmod(2*rest, 1)
    assert (digit, rest) == (bit, F(tenth, 10))
frac = (F(1,10)*16-1) * 2**23
assert frac == F("5033164.8") and round(frac) == 5033165
packed = int.from_bytes(struct.pack(">f", 0.1), "big")
assert bits(packed,32) == "0"+"01111011"+"10011001100110011001101"
assert packed >> 23 == 127-4 == 123 and packed & (2**23-1) == round(frac)
assert F(f32(.1)) == F(13421773,134217728) == F("0.100000001490116119384765625")
assert 2**23 == 8388608 and 1-127 == -126 and 2**8-1 == 255
assert f32(1.5) == 1.5 and f32(f32(.1)+f32(.2)) == f32(.3)
assert F(2**56,10) == F("7205759403792793.6")
u = F(1,2**55)
assert [x/u for x in (F(.1), F(.2), F(.1)+F(.2), F(3,10), F(.3), F(.1+.2))] == [
    3602879701896397,7205759403792794,10808639105689191,
    F("10808639105689190.4"),10808639105689190,10808639105689192]
assert F(.1+.2)-F(.3) == 2*u and repr(.1+.2) == "0.30000000000000004"
assert 120/(10-4) == 20 and (120+4*5,10*5) == (140,50)
a = b = history[2]
assert (a+4,b+5,a+4+5) == (10,11,15)


def search(values, key):
    lo, hi, visited = 0, len(values)-1, []
    while lo <= hi:
        mid = lo + (hi-lo)//2
        visited.append(mid)
        if values[mid] == key:
            return mid, visited
        if key < values[mid]:
            hi = mid-1
        else:
            lo = mid+1
    return None, visited


assert search(history,15) == (4,[2,3,4])
assert search([1,15,6,10,3],15)[0] is None
for n in (5,1024):
    assert max(len(search(range(n),i)[1]) for i in range(-1,n+1)) == floor(log2(n))+1
assert n/10 == 102.4 and n*log2(n) == 10240
assert [sum(range(k)) for k in (5,1024)] == [10,523776]
left, right, merged = [1,15], [3,6,10], []
while left and right:
    merged.append((left if left[0] < right[0] else right).pop(0))
assert len(merged) == 4 and merged+left+right == history

# Toate intrările unei coloane și toți termenii transportului pe două coloane.
def column(a,b,c):
    p, g = a ^ b, a & b
    return p ^ c, g | (p & c)


for a,b,c in product(range(2),repeat=3):
    s,t = column(a,b,c)
    assert a+b+c == s+2*t
    assert f"| {a} | {b} | {c} | {a+b+c} | {s} | {t} |" in doc
    for x,y in product(range(2),repeat=2):
        p = x ^ y
        assert column(x,y,t)[1] == (x & y) | (p & a & b) | (p & (a ^ b) & c)
for a,b in [(6,4),(10,5)]:
    total = carry = 0
    for pos in range(32):
        digit,carry = column(a >> pos & 1,b >> pos & 1,carry)
        total += digit << pos
    assert total == a+b
assert voltage(10,4) == [F(".8"),0]*2 and voltage(15,4) == [F(".8")]*4
assert voltage(6,4) == [0,F(".8"),F(".8"),0]
femto = F(1,10**15)
cap, volts, duration = 2*femto, F(".8"), F(40,10**12)
charge = cap*volts
assert charge == F("1.6")*femto and charge/duration == F(40,10**6)
assert cap*100 == 200*femto and cap*100*volts**2 == 128*femto

# Contractul paginii și geometria etichetelor SVG.
assert len(re.findall(r"^# ",doc,re.M)) == 1
assert list(map(int,re.findall(r"^## (\d+)\. ",doc,re.M))) == list(range(1,14))
assert re.findall(r"^\[\[DEMO:(\w+)\]\]$",doc,re.M) == ["masina","stiva","float32"]
assert doc.count("[[DEMO:") == 3 and 8000 <= len(doc.split()) <= 11000
for block in re.findall(r"```text\n(.*?)```",doc,re.S):
    assert max(map(len,block.splitlines())) <= 72
figs = re.findall(r"```svg\n(.*?)```",doc,re.S)
assert len(figs) == 5
classes = set("linie linie2 ajutor punctat plin plin2 plin3 fond mic centru".split())
for num, svg in enumerate(figs,1):
    root = ET.fromstring(svg)
    assert root.tag == "svg" and root.get("role") == "img" and root.get("aria-label")
    x0,y0,width,height = map(int,root.get("viewBox").split())
    assert (x0,y0,width) == (0,0,640)
    boxes = []
    for el in root.iter():
        assert el.tag in {"svg","g","rect","path","text"}
        assert not set(el.attrib).intersection({"style","fill","stroke","id","href"})
        assert set(el.get("class","").split()) <= classes
    for parent in root.iter():
        for label in parent.findall("text"):
            attrs = (parent.get("class","")+" "+label.get("class","")).split()
            x,y = int(label.get("x")),int(label.get("y"))
            w,h = (7.5,13) if "mic" in attrs else (9,16)
            size = w*len(label.text)
            left = x-size/2 if "centru" in attrs else x
            right = left+size
            assert 0 <= left < right <= width and h <= y <= height-3, label.text
            for l,r,top,bottom in boxes:
                assert right <= l or left >= r or y+3 <= top or y-h >= bottom, label.text
            boxes.append((left,right,y-h,y+3))
    if num == 3:
        assert [int(el.get("width")) for el in root.findall("rect")] == [18*w for w in widths]
        assert [label.text for label in root.iter("text") if label.get("y") == "79"] == parts
    if num == 4:
        assert [int(t.get("x")) for t in root.iter("text") if t.get("y") == "31"] == [50+108*j for j in range(6)]
print(f"OK — {len(doc.split())} cuvinte separate prin spații, 13 secțiuni, 5 figuri, 3 demonstrații.")
print(f"RV32I — {len(trace)-1} comenzi înainte de ret, suma(5) = {result}, ADD = {word:#010x}.")
print("Verificate: memorie, stivă, întregi, binary32/64, algoritmi, porți, curent și energie.")
