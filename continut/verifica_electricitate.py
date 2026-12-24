"""Recalculare SI. Rulează fără argumente pentru verificare, cu --figuri pentru regenerare."""
import math as m
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

page = Path(__file__).with_name("electricitate.md")
# Intrări SI, NIST CODATA și ipotezele declarate în pagină
e, h, c = 1.602176634e-19, 6.62607015e-34, 299792458
eps, mu, mass = 8.8541878188e-12, 1.25663706127e-6, 9.1093837139e-31
U, R, C = 5, 10e3, 100e-6
length, A, n, rho = 1, 0.5e-6, 8.5e28, 1.68e-8
q, r = 1e-9, .1
k = 1/(4*m.pi*eps)
E = k*q/r**2
I, tau, Q = U/R, R*C, C*U
vd, rw = I/(n*e*A), rho*length/A
tr = mass/(n*e**2*rho)
W = Q*U/2
def report(**values):
    for name,value in values.items():
        print(f'{name:20} {value:.12g}')

report(k=k, F=q*E, E=E, midpoint=2*E, V=E*r, half=E*r/2,
       work=q*U, electrons=q/e, rate=I/e, drift=vd, days=length/vd/86400,
       relaxation=tr, field=rho*I/A, J=I/A, wire=rw, drop=I*rw,
       corrected=U/(R+rw), power=U*I, wire_power=I**2*rw,
       series=2*R, branch=U/(2*R), midpoint_volts=U/2,
       parallel=R/2, total=2*I, loaded=U/3, load_r=R*1.5,
       Q=Q, count=Q/e, area=C*1e-6/eps, Eplate=U/1e-6, energy=W, tau=tau)
for t in (0, .5, 1, 2, 3, 5, m.log(2), m.log(5)):
    a = m.exp(-t/tau)
    report(t=t, Uc=U*(1-a), Ur=U*a, i=I*a, charge=Q*(1-a),
           stored=W*(1-a)**2, heat=W*(1-a*a), supplied=2*W*(1-a))
B, side, N, radius, L = .2, .04, 100, .01, 1
omega = 1/m.sqrt(L*C)
report(Bwire=mu*I/(2*m.pi*radius), force=e*vd*B, leg=B*I*side,
       torque=N*B*I*side**2, flux=B*side**2, emf=N*B*side**2/.02,
       back=N*B*side**2*omega, current=(U-N*B*side**2*omega)/R,
       RL=L/R, slope=U/L, iRL=I*(1-m.exp(-1)), WL=L*I**2/2,
       omega=omega, f=omega/(2*m.pi), period=2*m.pi/omega,
       peak=Q*omega, critical=2*m.sqrt(L/C), resonance_power=I**2*R)
grid, f = 230, 50
light = 6e14
report(grid_peak=grid*m.sqrt(2), T=1/f, angular=2*m.pi*f,
       ratio=grid/U, secondary=U*m.sqrt(2), primary=I*U/grid,
       flux_e=Q/eps, circulation=mu*I, speed=1/m.sqrt(eps*mu),
       wavelength=c/light, photon=h*light, ev=h*light/e,
       photons=W/(h*light), longwave=c*2*m.pi/omega, waveB=1/c)

def label(x, y, value, small=False):
    cls = 'mic centru' if small else 'centru'
    return f'<text class="{cls}" x="{x}" y="{y}">{value}</text>'


def path(d, cls='linie'):
    return f'<path class="{cls}" d="{d}"/>'


def figure(title, height, *items):
    return '\n'.join(['```svg', f'<svg viewBox="0 0 640 {height}" role="img" aria-label="{title}">',
                      *items, '</svg>', '```'])


def curve(fn, y, scale, cls):
    points = [(70+5*i, y-scale*fn(i/104)) for i in range(105)]
    return path('M'+' L'.join(f'{x} {b:.2f}' for x, b in points), cls)


figures = [
    figure('La mijloc ambele câmpuri sunt orientate spre sarcina negativă', 178,
           label(190, 24, '0,10 m'), label(450, 24, '0,10 m'),
           path('M60 34H580 M320 31V148', 'ajutor punctat'),
           '<circle class="linie" cx="60" cy="85" r="22"/>',
           '<circle class="linie2" cx="580" cy="85" r="22"/>',
           path('M50 85H70 M60 75V95'), path('M570 85H590', 'linie2'),
           label(210, 65, 'de la plus'), label(210, 111, 'de la minus'),
           path('M320 60H418 M408 53L418 60L408 67'),
           path('M320 106H418 M408 99L418 106L408 113', 'linie2'),
           label(320, 167, 'mijloc'), label(60, 135, '+1 nC'), label(580, 135, '−1 nC')),
    figure('Volumul de cupru corespunzător deplasării medii a electronilor', 205,
           path('M75 50H550 M75 150H550'),
           '<ellipse class="linie" cx="75" cy="100" rx="18" ry="50"/>',
           '<ellipse class="linie" cx="550" cy="100" rx="18" ry="50"/>',
           '<ellipse class="linie2" cx="270" cy="100" rx="18" ry="50"/>',
           '<ellipse class="ajutor punctat" cx="405" cy="100" rx="18" ry="50"/>',
           path('M270 29H405 M270 23V35 M405 23V35', 'ajutor'),
           label(338, 17, 'derivă × timp'), label(186, 106, 'aria A'),
           path('M383 100H300 M310 93L300 100L310 107', 'linie2'),
           label(338, 188, 'deriva electronilor spre stânga')),
    figure('Între plăci câmpul electric merge de la plus spre minus', 184,
           path('M100 40H540 M100 140H540'),
           *[label(x, 26, '+')+label(x, 167, '−') for x in range(120, 521, 80)],
           *[path(f'M{x} 52v76 m-6 -9l6 9 6 -9', 'linie2') for x in range(120, 521, 80)],
           path('M560 40H580 M570 40V140 M560 140H580', 'ajutor'),
           label(600, 96, 'd'), label(62, 46, '+Q'), label(62, 146, '−Q')),
    figure('Tensiunile pe condensator și rezistor în primele cinci secunde', 292,
           label(180, 22, 'pe condensator'), label(460, 22, 'pe rezistor'),
           path('M76 17H104'), path('M366 17H394', 'linie2'),
           path('M70 50V250H590 M70 50H590 M174 50V250', 'ajutor punctat'),
           label(35, 56, '5 V'), label(35, 255, '0 V'),
           *[label(70+104*i, 278, f'{i} s') for i in range(6)],
           curve(lambda t: U*(1-m.exp(-5*t/tau)), 250, 40, 'linie'),
           curve(lambda t: U*m.exp(-5*t/tau), 250, 40, 'linie2')),
    figure('În câmp spre dreapta cele două forțe rotesc rama în sens orar', 232,
           path('M180 110H460', 'ajutor'),
           *[f'<circle class="linie" cx="{x}" cy="110" r="15"/>' for x in (165,475)],
           '<circle class="plin" cx="165" cy="110" r="4"/>',
           path('M467 102L483 118 M483 102L467 118'),
           path('M165 92V25 M158 35L165 25L172 35 M475 128V195 M468 185L475 195L482 185', 'linie2'),
           label(132, 42, 'F'), label(507, 187, 'F'),
           path('M242 60H398 M388 53L398 60L388 67'),
           label(320, 41, 'câmp B'), label(320, 139, 'ax'),
           '<circle class="plin" cx="320" cy="110" r="4"/>',
           label(165, 165, 'spre tine'), label(475, 75, 'în pagină')),
    figure('O perioadă de tensiune alternativă și nivelul efectiv pozitiv', 296,
           path('M70 30V250 M70 140H590', 'ajutor'),
           path(f'M70 {140-100/m.sqrt(2):.2f}H590', 'linie2 punctat'),
           label(34, 45, '325', True), label(34, 75, '230', True),
           label(34, 145, '0', True), label(34, 245, '−325', True),
           label(101, 19, 'volți'), label(493, 55, 'nivel efectiv'),
           curve(lambda u: grid*m.sqrt(2)*m.sin(2*m.pi*u), 140, 100/(grid*m.sqrt(2)), 'linie'),
           *[label(70+130*i, 277, f'{i*5} ms') for i in range(5)]),
]

doc = page.read_text(encoding='utf-8')
if sys.argv[1:] == ['--figuri']:
    for i, block in enumerate(figures, 1):
        doc = doc.replace(f'FIG{i}\n', block+'\n')
    blocks = iter(figures)
    doc = re.sub(r'```svg\n.*?\n```', lambda _: next(blocks), doc, flags=re.S)
    page.write_text(doc, encoding='utf-8')

assert re.findall(r'```svg\n.*?\n```', doc, re.S) == figures
for block in figures:
    root = ET.fromstring(block.split('\n', 1)[1].rsplit('\n', 1)[0])
    height = int(root.attrib['viewBox'].split()[-1])
    boxes = []
    for element in root.iter():
        assert not set(element.attrib) & {'style','fill','stroke','id','href'}
        if element.tag == 'text':
            x, y = int(element.attrib['x']), int(element.attrib['y'])
            small = 'mic' in element.attrib['class']
            w = len(element.text)*(7.5 if small else 9)/2
            top = y-(13 if small else 16)
            assert w <= x <= 640-w and 0 <= top < y <= height-3
            for left, right, upper, lower in boxes:
                assert x+w < left or x-w > right or y+3 < upper or top > lower
            boxes.append((x-w, x+w, top, y+3))

assert re.findall(r'^## (\d+)\.', doc, re.M) == list(map(str, range(1,15)))
assert re.findall(r'\[\[DEMO:(.*?)\]\]', doc) == ['camp','rc','spectru']
assert all(doc.count('\n[[DEMO:'+key+']]\n') == 1 for key in ('camp','rc','spectru'))
for flow in re.findall(r'```text\n(.*?)\n```', doc, re.S):
    assert max(map(len, flow.splitlines())) <= 72

# Valorile tipărite sunt în unitățile din pagină, cu precizia fiecărui rezultat.
plain = re.sub(r'```svg.*?```', '', doc, flags=re.S)
assert 8000 <= len(plain.split()) <= 11000
plain = plain.replace('{,}', ',').replace(r'\,', '').replace(' ', '')
sections = re.split(r'^## \d+\. ', plain, flags=re.M)
checks = 0


def check(section, value, digits):
    global checks
    printed = f'{value:.{digits}f}'.replace('.', ',')
    assert re.search(r'(?<![\d,])'+re.escape(printed)+r'(?!\d|,\d)', sections[section]), (section, printed)
    checks += 1


motor_emf = N*B*side**2*100
motor_i = (U-motor_emf)/R
report(motor_input=U*motor_i, motor_heat=R*motor_i**2, mechanical=motor_emf*motor_i,
       doubled_distance=q*E/4, half_slope=U/(2*tau), doubled_tau=2*tau,
       doubled_R_power=U**2/(2*R), fixed_I_power=I**2*2*R,
       doubled_frequency_lambda=c/(2*light), doubled_photon=2*h*light,
       half_count=W/(2*h*light), ramp=U/tau, stored_peak=L*(Q*omega)**2/2)
assert m.isclose(U*motor_i, motor_emf*motor_i+R*motor_i**2)
assert m.isclose(W, L*(Q*omega)**2/2)
assert round(1/m.sqrt(eps*mu)) == c
assert m.isclose(omega*L, 1/(omega*C))
assert m.isclose(grid*(I*U/grid), I**2*R)
assert m.isclose(sum((grid*m.sqrt(2)*m.sin(2*m.pi*i/104))**2 for i in range(104))/104, grid**2)
for section, values in {
    2: [(q/e/1e9,2),(k/1e9,3),(q*E*1e7,2),(E,3),(E,0),(2*E,0)],
    3: [(q*U*1e9,0),(E*r,2),(E*r/2,2)],
    4: [(rw,4),(I,4),(I/e/1e15,2),(vd*1e8,2),(vd*1e9,1),
        (length/vd/86400,0),(I/A,0),(rho*I/A*1e5,2),(I*rw*1e6,1),(tr*1e14,2)],
    5: [(U/(R+rw)*1e3,7),(R*2/1e3,0),(I*500,2),(U/2,1),(R/2e3,0),
        (I*2e3,0),(R*1.5e-3,0),(U/3,2),(U*I*1e3,1),(I**2*rw*1e9,1)],
    6: [(Q*1e6,0),(Q/e/1e15,2),(C*1e-6/eps,2),(U/1e-6/1e6,0),(W*1e3,2),(U*Q*1e3,1)],
    7: [(tau,0),(U/tau,0),(U/(2*tau),1),(tau*m.log(5),3),(tau*m.log(2),3),
        (Q*(1-m.exp(-1))*1e6,2),(2*W*(1-m.exp(-1))*1e3,4),
        (W*(1-m.exp(-1))**2*1e3,4),(W*(1-m.exp(-2))*1e3,4)],
    8: [(e*vd*B*1e27,2),(B*I*side*1e6,0),(N*B*I*side**2*1e5,1)],
    9: [(B*side**2,5),(N*B*side**2/.02,1),(motor_emf,1),(motor_i*1e3,2),
        (U*motor_i*1e3,1),(R*motor_i**2*1e3,3),(motor_emf*motor_i*1e3,3),
        (L/R*1e6,0),(U/L,0),(I*(1-m.exp(-1))*1e3,3),(L*I**2/2*1e7,2)],
    10: [(omega,0),(omega/(2*m.pi),2),(2*m.pi/omega,5),(Q*omega,2),(2*m.sqrt(L/C),0)],
    11: [(grid*m.sqrt(2),2),(1/f,3),(grid/U,0),(U*m.sqrt(2),2),(I*U/grid*1e6,2),
         (I**2*R*1e3,1)],
    12: [(Q/eps/1e7,3),(mu*I*1e10,3),(I*m.exp(-1)*1e6,1)],
    13: [(c,0),(1e9/c,3),(I**2*rw*1e9,1),(c/light*1e9,2),(h*light*1e19,3),(h*light/e,3)],
    14: [(W/(h*light)/1e15,2),(h*light/e,3),(Q*omega*1e3,0),(c/light*1e9,2),
         (omega/(2*m.pi),2),(U*(1-m.exp(-1)),3),(U*m.exp(-1),3),(I*m.exp(-1)*1e6,1)]
}.items():
    for value, digits in values:
        check(section, value, digits)

check(13, c*2*m.pi/omega/1000, 0)
rows = [line for line in sections[7].splitlines() if line.startswith('| ' + r'\(')]
assert len(rows) == 6
for row, t in zip(rows, (0, .5, 1, 2, 3, 5)):
    a = m.exp(-t/tau)
    numbers = re.findall(r'\d+(?:,\d+)?', row)
    assert len(numbers) == 4
    for literal, computed in zip(numbers, (t, U*(1-a), U*a, I*a*1e6)):
        digits = len(literal.partition(',')[2])
        assert f'{computed:.{digits}f}'.replace('.', ',') == literal, (t, literal, computed)
    assert m.isclose(U*Q*(1-a), W*(1-a)**2+W*(1-a*a))
print(f'OK: {checks} rezultate, {len(rows)} rânduri RC, 14 secțiuni, 6 figuri și 3 marcaje.')
