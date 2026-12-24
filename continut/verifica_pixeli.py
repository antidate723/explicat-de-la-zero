"""Recalculează exemplele și confruntă rezultatele cu pagina vecină."""
from pathlib import Path
import math as m
import re
import xml.etree.ElementTree as ET

page = Path(__file__).with_name("pixeli.md").read_text(encoding="utf-8")
sections = re.split(r"^## \d+\. ", page, flags=re.M)
assert re.findall(r"^## (\d+)\. ", page, re.M) == list(map(str, range(1, 15)))
assert len(re.findall(r"^# ", page, re.M)) == 1
words = len(page.split())
assert 8000 <= words <= 11000
assert re.findall(r"^\[\[DEMO:(\w+)\]\]$", page, re.M) == ["subpixel", "malus", "bayer"]
assert page.count("[[DEMO:") == 3 and "CURBA_SRGB" not in page
checks = 0


def check(section, value, digits=0):
    """Verifică numărul rotunjit în secțiunea în care este explicat."""
    global checks
    number = f"{value:.{digits}f}".replace(".", ",")
    body = sections[section].replace("{,}", ",").replace(r"\,", "")
    assert re.search(r"(?<!\d)" + re.escape(number) + r"(?!\d)", body), (section, number)
    checks += 1


def decode(u):
    return u / 12.92 if u <= .04045 else ((u + .055) / 1.055) ** 2.4


def encode(l):
    return 12.92*l if l <= .0031308 else 1.055*l**(1/2.4) - .055


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


rgb = (255, 180, 40)
maximum = 2**8 - 1
u = [c/maximum for c in rgb]
light = [decode(c) for c in u]
r, g, b = light
for c in range(maximum+1):
    assert round(maximum*encode(decode(c/maximum))) == c
for code in u[1:]:
    for value in (code, (code+.055)/1.055, decode(code)):
        check(3, value, 6)
check(3, b*100, 2)
matrix = ((.4124, .3576, .1805), (.2126, .7152, .0722), (.0193, .1192, .9505))
assert m.isclose(sum(matrix[1]), 1)
X, Y, Z = (dot(row, light) for row in matrix)
for value in (X, Y, Z, dot(matrix[1], u), *(a*z for a, z in zip(matrix[1], light))):
    check(3, value, 6)
for section in (3, 9, 14):
    check(section, Y*200, 2)

width, height, hz, stride = 1920, 1080, 60, 4
pitch = width*stride
count = width*height
offset = 540*pitch + 960*stride
for value in (pitch, offset, count, count*stride, count*hz*3*8):
    check(4, value)
check(5, width*3)
check(5, 1000/hz, 3)
for lines in (height, height+45):
    check(5, 1e6/hz/lines, 3)
cap, volts, resistance = .5e-12, 3, 2e6
check(5, cap*volts*1e12, 1)
check(5, .05e-12/cap, 1)
tau = resistance*cap
assert m.isclose(tau, 1e-6)
for us, precision in ((5, 4), (1, 3)):
    check(5, volts*m.exp(-us*1e-6/tau), precision)
assert m.isclose(m.cos(m.radians(45))**2/2, 1/4)
check(6, m.sqrt(g), 6)
check(6, m.degrees(m.acos(m.sqrt(g))), 2)
pwm = 600
check(7, pwm/hz)
for l in light:
    check(7, l*1e6/pwm, 2)
check(8, 3*count)
ppi = m.hypot(width, height)/24
step = 25.4/ppi
check(9, ppi, 2)
for divisor in (1, 3):
    size = step/divisor
    angle = m.degrees(2*m.atan(size/(2*600)))
    check(9, size, 5)
    check(9, angle*60, 3)
    if divisor == 1:
        check(9, angle, 5)
for refresh in (hz, 2*hz):
    check(9, 600/refresh)
check(9, 600/hz*step, 2)
check(9, 200/.2)
check(9, (200+2)/(.2+2), 2)

exposure = .010
check(10, exposure*pwm)
white = .5*16000
means = [white*l for l in light]
sample = (8000, 3652, 170)
electron, sense = 1.602176634e-19, 1e-14
q = 2*electron/sense
limit = 2**12-1
adc = [min(limit, round(n*electron/sense/q)) for n in sample]
check(10, sample[1]*electron/sense*1000, 2)
for value in (limit+1, limit, limit*2, *adc):
    check(10, value)
for i, mean in enumerate(means):
    check(10, mean, 2 if i else 0)
    check(12, m.sqrt(mean), 2)
    check(12, 100/m.sqrt(mean), 2)
check(12, 4*means[0])
assert 4*means[0] > 10000 > 2*limit
greens, blues = (1830, 1822, 1810, 1842), (82, 88, 86, 84)
for n in (*greens, *blues, sum(greens), (greens[1]+greens[3])/4):
    check(11, n)
recovered = [adc[0], sum(greens)/4, sum(blues)/4]
assert recovered == adc
linear = [k/(white/2) for k in recovered]
codes = [maximum*encode(l) for l in linear]
for i in (1, 2):
    check(11, linear[i], i+3)
    check(11, codes[i], 3)
assert tuple(map(round, codes)) == rgb

# Modelul cu două locuri și DCT ortonormată pe blocul întreg.
mid = 2**7
left, right = rgb[1]-mid, 178-mid
for n in (left, right, left+right, left-right, (left+right)/2, (left-right)/2):
    check(13, n)
indices = range(8)
waves = [[m.cos(m.pi*j*(x+.5)/8) for x in indices] for j in indices]
for j, wave in enumerate(waves):
    assert m.isclose(dot(wave, wave), 4 if j else 8)
basis = [[v/m.sqrt(dot(wave, wave)) for v in wave] for wave in waves]
for i in indices:
    for j in indices:
        assert abs(dot(basis[i], basis[j]) - (i == j)) < 1e-12
result = []
for c, quantum in zip(rgb, (8, 24, 8)):
    coeff = [[sum((c-mid)*basis[i][x]*basis[j][y] for x in indices for y in indices)
              for i in indices] for j in indices]
    assert sum(abs(a) < 1e-10 for row in coeff for a in row) == 63
    dc = coeff[0][0]
    saved = round(dc/quantum)
    restored = saved*quantum
    if c == rgb[1]:
        for n in (dc, saved, restored, restored/8+mid):
            check(13, n)
    result.append(round(restored/8+mid))
assert result == [255, 179, 40]
for section in (13, 14):
    assert str(tuple(result)).replace(" ", "") in sections[section].replace(" ", "")

# Structura, etichetele și geometria numerică din figuri.
for block in re.findall(r"```text\n(.*?)```", page, re.S):
    assert max(map(len, block.splitlines())) <= 72
figures = re.findall(r"```svg\n(.*?)```", page, re.S)
assert 3 <= len(figures) <= 7
classes = set("linie linie2 ajutor punctat plin plin2 plin3 fond mic centru c-r c-g c-b".split())


def labels(node, inherited, height, boxes):
    active = inherited | set(node.get("class", "").split())
    assert active <= classes
    assert not ({"style", "fill", "stroke", "id", "href"} & node.attrib.keys())
    assert node.tag in {"svg", "path", "g", "rect", "circle", "text"}
    if node.tag == "text":
        x, y = float(node.get("x")), float(node.get("y"))
        size, dx = (13, 7.5) if "mic" in active else (16, 9)
        length = len(node.text)*dx
        x -= length/2 if "centru" in active else 0
        assert 0 <= x <= 640-length and size <= y <= height-3, node.text
        for a, b, c, d in boxes:
            assert x >= c or x+length <= a or y <= b or y-size >= d, node.text
        boxes.append((x, y-size, x+length, y))
    for child in node:
        labels(child, active, height, boxes)


for raw in figures:
    root = ET.fromstring(raw)
    assert root.tag == "svg" and root.get("role") == "img" and root.get("aria-label")
    x, y, w, h = map(int, root.get("viewBox").split())
    assert (x, y, w) == (0, 0, 640)
    labels(root, set(), h, [])
for l in light[1:]:
    assert f"{285+280*l:.3f}" in figures[0]
for c in range(0, 256, 5):
    assert f"{80+2*c},{260-220*decode(c/255):.3f}" in figures[1]
assert f"{260-220*g:.3f}" in figures[1]
for n in (*greens, *blues):
    assert f" {n}</text>" in figures[-1]
print(f"OK — {words} cuvinte separate prin spații, 14 secțiuni, {len(figures)} SVG, 3 demo-uri.")
print(f"{checks} confruntări numerice cu textul. sRGB {rgb} → ADC {adc} → JPEG {result}.")
