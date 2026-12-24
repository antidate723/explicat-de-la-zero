"""Reface exemplul din procesor.md. Rulează cu python3 verifica_procesor.py."""
from itertools import accumulate
from math import log2, isclose
from pathlib import Path
import re
import xml.etree.ElementTree as ET

a = [3,5,7,9,11,13,8,9]
base, pc = 0x1240, 0x1000
n = len(a)
end = base + 4*n
f = 4*10**9
period = 10**9/f
assert period == .25 and 1/period == 4 and 80/period == 320
assert ord('A') == sum(a) == 2**6+1 == 65 and f'{sum(a):08b}' == '01000001'
assert bytes(a[-1:]) == (9).to_bytes(4,'little')[:1]
assert (65).to_bytes(1,'little') == 'A'.encode()
assert 2**5 == 32 and 2**8 == 256 and 2**32-1 == 4294967295
for x in range(2):
    for y in range(2):
        for c in range(2):
            assert x+y+c == (x^y^c)+2*((x&y)|((x^y)&c))
assert sum(a[:-1]) == 56
print(list(accumulate(a)), base,end)
d = (pc - (pc + 4*4)) % (1 << 13)
code = [10<<15 | 2<<12 | 5<<7 | 3, 5<<20 | 6<<15 | 6<<7 | 51,
        4<<20 | 10<<15 | 10<<7 | 19, 4095<<20 | 11<<15 | 11<<7 | 19,
        (d>>12)<<31 | ((d>>5)&63)<<25 | 11<<15 | 1<<12 |
        ((d>>1)&15)<<8 | ((d>>11)&1)<<7 | 99]
for i,w in enumerate(code):
    print(hex(pc+4*i),f'{w:032b}',f'{w:08X}',w.to_bytes(4,'little').hex(' '))

assert isclose(3.3/3300, .001) and .001*1000 == 1
assert [2**i for i in reversed(range(8))] == [128,64,32,16,8,4,2,1]
carry = value = 0
received = []
for bit in range(8):
    received.append(carry)
    carry, digit = divmod(((56 >> bit)&1)+((9 >> bit)&1)+carry, 2)
    value += digit << bit
assert received[::-1] == [0,1,1,1,0,0,0,0] and value-2**4 == 49
assert 30+170+30+20 == period*1000 == 250 and 250+10 == 260
assert 2**4 == 16 and int('00110',2)==6 and int('00101',2)==5
assert sum([7,5,5,3,5,7]) == 32 and 32//8 == 4
assert 16**3+2*16**2+4*16 == base == 4672 and n*a[0] == 24
assert (1<<12)-1 == 4095 and 8+4095 == 4103
assert (8+2**32-1) % 2**32 == 7
assert [f'{w:08X}' for w in code] == '00052283 00530333 00450513 FFF58593 FE0598E3'.split()
assert code[1].to_bytes(4,'little').hex(' ') == '33 03 53 00'
w = code[-1]
offset = ((w>>31)<<12 | ((w>>7)&1)<<11 | ((w>>25)&63)<<5 | ((w>>8)&15)<<1)
offset -= (offset>>12)*8192
assert pc+16 == 4112 and pc+20 == 4116 and offset == -16
# Interpretează cuvintele codificate, inclusiv revenirea la început.
registers = [0]*32
registers[10:12] = [base,n]
memory = b''.join(x.to_bytes(4,'little') for x in a)
ip = pc
trace, rows = [], []
while ip != pc+20:
    assert len(trace) < 40
    word = code[(ip-pc)//4]
    op, dest = word&127, (word>>7)&31
    left, right = registers[(word>>15)&31], registers[(word>>20)&31]
    imm = (word>>20)-(word>>31)*4096
    trace.append(ip)
    next_ip = ip+4
    if op == 3:
        addr = left+imm
        registers[dest] = int.from_bytes(memory[addr-base:addr-base+4],'little')
    elif op == 51:
        registers[dest] = left+right
    elif op == 19:
        registers[dest] = left+imm
    else:
        assert op == 99
        if left != right:
            next_ip = ip+offset
        rows.append((len(rows)+1,addr,registers[5],registers[6],registers[10],registers[11],
                     'da' if left != right else 'nu'))
    ip = next_ip
assert registers[6] == 65 and registers[10:12] == [4704,0]
assert len(trace) == 40 and len(rows) == 8
page = Path(__file__).with_name('procesor.md').read_text(encoding='utf-8')
for i, word in enumerate(code):
    assert f'| `0x{pc+4*i:04X}` |' in page and f'| `{word:08X}` |' in page

def table_row(*values):
    return '| ' + ' | '.join(map(str,values)) + ' |'
for row in rows:
    assert table_row(*row) in page
q = 2
errors = 0
for j, *_, remaining, outcome in rows:
    guess = 'da' if q>=2 else 'nu'
    new = max(0,min(3,q+(1 if remaining else -1)))
    errors += guess != outcome
    assert table_row(j,remaining,q,guess,outcome,new,'da' if guess != outcome else 'nu') in page
    q = new
assert (q,errors)==(2,1) and errors/n == .125 and errors/len(trace) == .025
N,k = len(trace),5
assert N*k==200 and k*period==1.25 and period/2==.125
assert N+k-1==44 and 44*period==11 and N/2==20 and 1/2==.5
# Datele din EX sunt disponibile în ciclul următor. Pentru lw, după MEM.
def simulate(latencies, forwarding=True):
    free_ex, ready, writes = 3, {}, {}
    latencies = iter(latencies)
    stages = []
    for ip in trace:
        word = code[(ip-pc)//4]
        op, dest = word&127, (word>>7)&31
        src = [(word>>15)&31]
        if op in (51,99):
            src.append((word>>20)&31)
        limits = ready if forwarding else writes
        ex = max([free_ex]+[limits.get(r,0) for r in src])
        mem = next(latencies) if op==3 else 1
        wb = ex+mem+1
        if op != 99:
            ready[dest] = wb if op==3 else ex+1
            writes[dest] = wb+1
        free_ex = ex+mem
        stages.append((ex,wb))
    return stages
short = simulate([1]*n)
assert short[:2]==[(3,5),(5,7)] and simulate([1]*n,False)[1]==(6,8)
C = short[-1][1]
assert C==52 and C/N==1.3 and (C+2)/N==1.35 and (C+2)*period==13.5
assert [C+1,C+1+2*errors]==[53,55]
K,L,ways = 32*2**10,64,8
sets = K//L//ways
assert (K,K//L,sets,L//4)==(32768,512,64,16)
assert divmod(end-4,L)==(73,28) and divmod(73,sets)==(1,9)
assert base+L-1==4735 and 4708+4*(n-1)==4736 and end-base==32
assert 32-log2(sets)-log2(L)==20 and f'{end-4:08X}'=='0000125C'
assert f'{end-4:032b}'=='00000000000000000001'+'001001'+'011100'
times = list(accumulate([4,12,36,int(80/period)]))
assert times==[4,16,52,372] and [t*period for t in times]==[1,4,13,93]
cold = [times[-1]]+[times[0]]*(n-1)
assert sum(cold)*period/n == 1+(3+9+80)/8 == 12.5
assert simulate([4]*n)[1][0]==8 and simulate([4]*n)[-1][1]==76
assert times[-1]-4==368 and simulate(cold)[-1][1]==444
assert (76*period,444*period,444/N,446*period)==(19,111,11.1,111.5)

def misses(side, column):
    cache = [[] for _ in range(sets)]
    count = 0
    for i in range(side):
        for j in range(side):
            index = j*side+i if column else i*side+j
            block = (base+4*index)//L
            group = cache[block%sets]
            if block in group:
                group.remove(block)
            else:
                count += 1
                if len(group)==ways:
                    group.pop(0)
            group.append(block)
    return count
D = 1024
assert 4*D == 4096 == sets*L and 4*(D+1)-4*D==4
assert D**2==1048576 and misses(D,False)==65536 and misses(D,True)==D**2
assert 65536/D**2==.0625 and 1+80*.0625==6 and 1+80==81
print('Cicluri până la ultimul salt:', C, simulate([4]*n)[-1][1],simulate(cold)[-1][1])


assert int(log2(4))==2 and (K//L)*2//8 == 128
assert 4*32==128 and (end-4).to_bytes(4,'little')[0]==0x5C
assert a[-1].to_bytes(4,'little').hex(' ')=='09 00 00 00'
assert 65^65 == 0 and 24^65 != 0
lanes = [x+y for x,y in zip(a[:4],a[4:])]
assert lanes==[14,18,15,18] and [sum(lanes[:2]),sum(lanes[2:])]==[32,33]
assert sum(lanes)==65 and 4+2+1==7 and 2**3==n
cap,u = 2e-15,.8
charge = cap*u
assert isclose(charge,1.6e-15) and isclose(charge/20e-12,80e-6)
assert isclose(charge*u/2,cap*u**2/2)
new_f = 5e9
p0,p1 = 5e-9*u**2*f,5e-9*.9**2*new_f
assert isclose(p0,12.8) and isclose(p0/u,16) and isclose(p1,20.25)
assert 1e12/new_f==200 and 250-1e12/new_f==50 and 80e-9*new_f==400
assert new_f/f-1==.25 and round((p1/p0-1)*100,1)==58.2
fraction = .8
assert isclose(1/(1-fraction+fraction/4),2.5) and isclose(1/(1-fraction),5)
assert [int(i) for i in re.findall(r'^## (\d+)\.',page,re.M)]==list(range(1,14))
assert page.count('\n# ')==0 and page.startswith('# ')
assert sorted(re.findall(r'^\[\[DEMO:(\w+)\]\]$',page,re.M))==['banda','cache','predictor']
for block in re.findall(r'```text\n(.*?)```',page,re.S):
    assert max(map(len,block.splitlines()))<=72
figures = re.findall(r'```svg\n(.*?)```',page,re.S)
assert 3<=len(figures)<=7
for figure in figures:
    root = ET.fromstring(figure)
    assert root.tag=='svg' and root.get('role')=='img' and root.get('aria-label')
    x0,y0,width,height = map(int,root.get('viewBox').split())
    assert (x0,y0,width)==(0,0,640)
    boxes=[]
    for node in root.iter():
        assert node.tag in ('svg','rect','path','text')
        assert not set(node.attrib).intersection(['style','fill','stroke','id','href'])
        classes = set(node.get('class','').split())
        assert classes<=set('linie linie2 ajutor punctat plin plin2 plin3 fond mic centru'.split())
        if node.tag=='text':
            x,y = int(node.get('x')),int(node.get('y'))
            w = len(node.text)*(7.5 if 'mic' in classes else 9)
            h = 13 if 'mic' in classes else 16
            left = x-w/2 if 'centru' in classes else x
            assert 0<=left<=width-w and h<=y<=height-3,node.text
            for l,r,t,b in boxes:
                assert left>=r or left+w<=l or y-h>=b or y+2<=t,node.text
            boxes.append((left,left+w,y-h,y+2))
# Coordonatele fronturilor și lățimile câmpurilor din desene.
assert [100+120*i for i in range(5)]==[100,220,340,460,580]
for fig,fields in [(2,[7,5,5,3,5,7]),(4,[20,6,6])]:
    rects = ET.fromstring(figures[fig]).findall('rect')
    assert [int(r.get('width')) for r in rects]==[18*b for b in fields]
    assert [int(r.get('x')) for r in rects]==[32+18*sum(fields[:i]) for i in range(len(fields))]
words = re.sub(r'```.*?```|[|]|---','',page,flags=re.S).split()
assert 8000<=len(words)<=11000,len(words)
print(len(words),'cuvinte în afara blocurilor de cod,',len(figures),'figuri. Toate verificările au trecut.')

