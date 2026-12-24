"""Recalculează exemplele și compară figurile cu modelul, fără a scrie fișiere."""
from math import comb, exp, log, log10, sqrt, pi, erfc, isclose
from pathlib import Path
import re
import xml.etree.ElementTree as ET

page = Path(__file__).with_name("reactii.md")
NA, kb, e0 = 6.02214076e23, 1.380649e-23, 1.602176634e-19
R, F = NA * kb, NA * e0
T, T0 = 273.15 + 25, 298
c, volume = 0.1, 25
lot = c * volume  # mmol
n = lot / 1000
kd, ki, k2 = 0.3, 0.1, 3
kw = 1e-14


def ph(v):
    d = (lot - c*v)/(volume+v)
    root = sqrt(d*d + 4*kw)
    h = (d+root)/2 if d >= 0 else 2*kw/(root-d)
    assert isclose(h-kw/h, d, abs_tol=1e-15)
    return -log10(h)


def density(energy, temp):
    rt = R*temp/1000  # kJ/mol
    return 2*sqrt(energy/pi)*exp(-energy/rt)/rt**1.5


def barrier(t, peak):
    # Două arce cu pantă nulă la extremități, în unități arbitrare.
    u = 2*t if t <= .5 else 2*(1-t)
    base = 0 if t <= .5 else -30
    return base+(peak-base)*u*u*(3-2*u)


def graph(title, xlabel, xmax, ymin, ymax, ticks, labels, curves, samples):
    def x(v):
        return 68+540*v/xmax

    def y(v):
        return 238-175*(v-ymin)/(ymax-ymin)

    def label(a, b, s):
        return f'<text class="mic centru" x="{a:g}" y="{b:g}">{s}</text>'

    lines = [f'<svg viewBox="0 0 640 298" role="img" aria-label="{title}">',
             label(320, 18, title),
             '<path class="ajutor" d="M68 54V238H614"/>']
    for v in ticks:
        lines.append(f'<path class="ajutor" d="M{x(v):g} 238v5"/>')
        lines.append(label(x(v), 260, str(v).replace('.', ',')))
    for v in labels:
        lines.append(label(32, y(v)+4, str(v).replace('.', ',')))
        lines.append(f'<path class="ajutor" d="M62 {y(v):g}h6"/>')
    for i, (name, fn) in enumerate(curves):
        css = 'linie2 punctat' if i else 'linie'
        left = 96+270*i if len(curves) == 2 else 215
        lines.append(f'<path class="{css}" d="M{left} 39h38"/>')
        lines.append(label(left+126, 43, name))
        pts = [(x(v), y(fn(v))) for v in samples]
        assert all(67.99 <= a <= 608.01 and 62.99 <= b <= 238.01 for a, b in pts)
        path = 'M'+' '.join(f'{a:.2f},{b:.2f}' for a, b in pts)
        lines.append(f'<path class="{css}" d="{path}"/>')
    return '\n'.join(lines+[label(320, 285, xlabel), '</svg>'])


def figures():
    grid = [i/100 for i in range(101)]
    near = [25+sign*10**(-i/5) for i in range(36) for sign in (-1, 1)]
    return {
        'FIGkin': graph('Concentrația lui A în mol/L', 'timp în secunde',
                        10, 0, c, range(0, 11, 2), [0, .05, .1],
                        [('ordinul întâi', lambda t: c*exp(-kd*t)),
                         ('ordinul doi', lambda t: c/(1+k2*c*t))], [10*t for t in grid]),
        'FIGbar': graph('Energie relativă în unități arbitrare', 'progresul rearanjării',
                        1, -35, 55, [], [-30, 0, 30, 50],
                        [('fără catalizator', lambda t: barrier(t, 50)),
                         ('cu catalizator', lambda t: barrier(t, 30))], grid),
        'FIGdist': graph('Densitatea probabilității în mol/kJ', 'energie în kJ/mol',
                         20, 0, .2, range(0, 21, 5), [0, .1, .2],
                         [('298 K', lambda v: density(v, T0)),
                          ('596 K', lambda v: density(v, 2*T0))], [20*t*t for t in grid]),
        'FIGph': graph('Titrarea acidului clorhidric', 'volum de NaOH în mL',
                       50, 0, 14, range(0, 51, 5), [0, 7, 14],
                       [('pH ideal', ph)], sorted(set(near+[50*t for t in grid])))
    }


def verify():
    md = page.read_text(encoding="utf-8")
    parts = re.split(r'^## (\d+)\. ', md, flags=re.M)
    assert parts[1::2] == list(map(str, range(1, 15)))
    sections = [s.replace('{,}', ',').replace('−', '-').replace(r'\,', '')
                for s in parts[::2]]
    count = 0

    def check(section, value, expected):
        nonlocal count
        digits = len(expected.partition('.')[2])
        result = f'{value:.{digits}f}'
        assert result == expected, (section, result, expected)
        token = re.escape(expected.replace('.', ','))
        assert re.search(r'(?<!\d)'+token+r'(?!\d)', sections[section]), (section, expected)
        count += 1

    def group(section, *pairs):
        for value, expected in pairs:
            check(section, value, expected)

    a = 1
    carbon, water = a, 4*a//2
    oxygen = (2*carbon+water)//2
    assert (a, oxygen, carbon, water) == (1, 2, 1, 2)
    group(2, (NA/1e23,'6.02214076'), (kb*1e23,'1.380649'), (e0*1e19,'1.602176634'),
          (n,'0.0025'), (lot,'2.5'), (n*NA/1e21,'1.506'), (c/2,'0.05'))
    xi = min(3/a, 5/oxygen)
    assert (xi, 3-xi, 5-oxygen*xi, carbon*xi, water*xi) == (lot, .5, 0, 2.5, 5)
    gas = n*R*T/100000
    group(3, (3/xi,'1.2'), (R,'8.31446'), (T,'298.15'), (gas,'0.000061974'),
          (gas*1e6,'61.974'))
    bonds = [4*413, 2*495, -2*799, -4*463]
    hf = [-74.87, 0, -393.52, -241.83, -285.83]
    products = hf[2]+2*hf[3]
    H = products-hf[0]-2*hf[1]
    liquid = H+2*(hf[4]-hf[3])
    group(4, *zip(bonds, ['1652','990','-1598','-1852']),
          (sum(bonds[:2]),'2642'), (sum(bonds[2:]),'-3450'), (sum(bonds),'-808'),
          (n*sum(bonds),'-2.020'), (products,'-877.18'), (H,'-802.31'),
          (n*H,'-2.006'), (hf[3]-hf[4],'44.00'), (liquid,'-890.31'), (n*liquid,'-2.226'))
    ways = [comb(4,i) for i in range(5)]
    assert ways == [1,4,6,4,1] and sum(ways) == 2**4 == 16
    S = 213.79+2*188.84-186.25-2*205.15
    G = H*1000-T*S
    group(5, (exp(1),'2.71828'), (kb*log(ways[2])*1e23,'2.474'), (S,'-5.08'),
          (-H*1000/T,'2690.96'), (-G/T,'2685.88'), (G/1000,'-800.795'), (n*G/1000,'-2.002'))
    t = 5
    first, second = c*exp(-kd*t), c/(1+k2*c*t)
    group(6, (-kd*t,'-1.5'), (first,'0.02231'), (first*volume,'0.558'),
          (kd*c,'0.03'), (kd*c*t,'0.15'), (log(2)/kd,'2.310'), (k2*c*c,'0.03'),
          (second,'0.04'), (second*volume,'1'), (1/(k2*c),'3.333'))
    x = 50000/(R*T0)
    tail = erfc(sqrt(x))+2*sqrt(x/pi)*exp(-x)
    ratio = exp(x*(1-T0/308))
    group(7, (x,'20.180'), (exp(-x)*1e9,'1.722'), (tail*1e9,'8.939'),
          (ratio,'1.926'), (kd*ratio,'0.578'), (exp(x/5),'56.60'))
    b = kd/(kd+ki)
    exponent = -G/(R*T*log(10))
    group(8, (b,'0.75'), (b*lot,'1.875'), ((1-b)*lot,'0.625'),
          (kd*(1-b)*lot,'0.1875'), (ki*b*lot,'0.1875'), (b*(1-exp(-(kd+ki)*t)),'0.6485'),
          (kd/ki,'3'), (-R*T0*log(kd/ki)/1000,'-2.722'), (-G,'800795.398'),
          (exponent,'140.29'), (10**(exponent-140),'1.96'))
    veq = lot/c
    half = lot/2
    group(9, (veq,'25'), (24*c,'2.4'), ((lot-24*c)/(volume+24),'0.002041'),
          (ph(24),'2.690'), (14-ph(26),'2.708'), (ph(26),'11.292'),
          (half,'1.25'), (half+.25,'1.5'), (-log10(1e-5)+log10((half+.25)/(half-.25)),'5.176'))
    row = [f'{ph(v):.3f}'.replace('.', ',') for v in (0,12.5,24.9,25,25.1,50)]
    assert '| pH ideal | '+' | '.join(row)+' |' in md, row
    charge = 2*F*n
    current, resistance = .5, .2
    duration = charge/current
    group(10, (F,'96485.33'), (charge,'482.43'), (duration,'964.85'),
          (duration/60,'16.08'), (charge/3600,'0.1340'), (charge/3.6,'134'))
    E = .34-(-.76)
    loss = R*T*log(10)/(2*F)
    group(11, (E,'1.10'), (-2*F*E/1000,'-212.27'), (charge*E,'530.67'),
          (loss,'0.02958'), (E-loss,'1.0704'), (.9*current*duration/(2*F)*1000,'2.25'),
          (current*resistance,'0.1'), (current**2*resistance,'0.05'), (E-current*resistance,'1.00'))
    U = 3.7
    group(12, (.4-.1,'0.3'), (1-.4+.1,'0.7'), (round(F*U,-3),'357000'),
          (charge/F*1000,'5'), (charge*U,'1785'), (charge*U/3600,'0.496'))
    m = 100
    group(13, (charge/(2*F)*1000,'2.5'), (2*m,'200'), (4*m,'400'), (4*m+2,'402'))
    group(14, (gas*1e6,'61.974'), (H*n,'-2.006'), (first*volume,'0.558'),
          (charge,'482.43'), (charge*E,'530.67'), (charge*U,'1785'))
    assert md.count('[[DEMO:') == 3
    for demo in ('arrhenius','echilibru','titrare'):
        assert md.count('\n[[DEMO:'+demo+']]\n') == 1
    assert len(re.findall('^# ', md, re.M)) == 1
    blocks = re.findall(r'```(\w+)\n(.*?)\n```', md, re.S)
    svgs = [body for kind, body in blocks if kind == 'svg']
    assert len(svgs) == 7 and all(g in svgs for g in figures().values())
    for kind, body in blocks:
        if kind == 'text':
            assert max(map(len, body.splitlines())) <= 72
    for body in svgs:
        root = ET.fromstring(body)
        assert root.tag == 'svg' and root.get('aria-label') and root.get('role') == 'img'
        height = int(root.get('viewBox').split()[-1])
        boxes = []
        for element in root.iter():
            assert element.tag in ('svg','text','path','circle')
            assert not set(element.attrib).intersection('style fill stroke id href'.split())
            classes = set(element.get('class','').split())
            assert classes <= set('linie linie2 ajutor punctat plin plin2 plin3 fond mic centru'.split())
            if element.tag == 'text':
                small = 'mic' in classes
                w = len(element.text)*(7.5 if small else 9)
                x = float(element.get('x'))-(w/2 if 'centru' in classes else 0)
                y = float(element.get('y'))
                top = y-(13 if small else 16)
                assert 0 <= x <= 640-w and 0 <= top < y <= height-3, element.text
                assert all(x+w <= l or x >= r or y+3 <= u or top >= d
                           for l,r,u,d in boxes), element.text
                boxes.append((x,x+w,top,y+3))
    prose = re.sub(r'```.*?```','',md,flags=re.S)
    words = len(prose.split())
    assert 8000 <= words <= 11000
    print(f'{count} rezultate, tabelul de pH, 4 grafice, 7 SVG, 3 demo-uri, 14 secțiuni, {words} cuvinte în afara schemelor.')


if __name__ == '__main__':
    verify()
