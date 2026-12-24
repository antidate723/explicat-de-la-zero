"""Laborator didactic. Python 3.10+, cu RIPEMD-160 disponibil în hashlib."""
import hashlib
import math
import struct
from fractions import Fraction
from pathlib import Path

def sha(data):
    return hashlib.sha256(data).digest()

def double(data):
    return sha(sha(data))

def num(data):
    return int.from_bytes(data, 'big')

def le(data):
    return int.from_bytes(data, 'little')

def show(label, data):
    print(label, data.hex())

def rot(x, k, bits=32):
    return (x >> k | x << (bits-k)) % (1 << bits)

unit = 100
fee = 1
change = 5*unit - 2*unit - fee
msg = f'U0|B={2*unit}|A={change}'.encode('ascii')
bad = msg.replace(b'200', b'300')
assert change == 299 and 300+change > 500
assert (num(msg)^num(bad)).bit_count() == 1
print(msg, len(msg), msg.hex(), 2**256)
for x in [85,48,85^48,rot(85,2,8),50,51]:
    print(x, f'{x:08b}', hex(x))
assert (2**32-1+2)%2**32 == 1
for data in [msg,bad]:
    show('SHA',sha(data))
    print('mod n',num(sha(data))%79)
print('diferențe', (num(sha(msg))^num(sha(bad))).bit_count())
print('aniversări',[(i,1-math.prod((365-j)/365 for j in range(i))) for i in [22,23]])

# Constante SHA-256 din părțile fracționare ale radicalilor.
def constant(prime, degree):
    value = prime << (32*degree)
    lo, hi = 0, value
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**degree <= value:
            lo = mid
        else:
            hi = mid
    return lo % 2**32

def compress(data):
    primes = [x for x in range(2, 320) if all(x%j for j in range(2,math.isqrt(x)+1))][:64]
    initial = [constant(x,2) for x in primes[:8]]
    state = initial
    mod = 2**32
    block = data+b'\x80'+bytes((55-len(data))%64)+struct.pack('>Q',8*len(data))
    show('padding',block)
    words = list(struct.unpack('>16I',block))
    for i in range(16,64):
        x,y = words[i-15],words[i-2]
        small0 = rot(x,7)^rot(x,18)^(x>>3)
        small1 = rot(y,17)^rot(y,19)^(y>>10)
        words.append((words[i-16]+small0+words[i-7]+small1)%mod)
    for i, prime in enumerate(primes):
        a,b,c,d,e,f,g,h = state
        big1 = rot(e,6)^rot(e,11)^rot(e,25)
        big0 = rot(a,2)^rot(a,13)^rot(a,22)
        ch = (e&f)^(~e&g)
        maj = (a&b)^(a&c)^(b&c)
        k = constant(prime,3)
        t1 = (h+big1+ch+k+words[i])%mod
        t2 = (big0+maj)%mod
        state = [(t1+t2)%mod,a,b,c,(d+t1)%mod,e,f,g]
        if i == 0:
            for row in [initial,[words[0],words[16],k,big1,big0,ch,maj,t1,t2],state]:
                print(' '.join(f'{v:08x}' for v in row))
            for v in [e,f,g,ch,rot(e,6),rot(e,11),rot(e,25),big1]:
                print(f'{v:032b}')
    return struct.pack('>8I',*((x+y)%mod for x,y in zip(initial,state)))

assert compress(msg) == sha(msg)
p,n,G,d = 67,79,(2,22),13
O = None
def add(P,Q,trace=False):
    if P is O or Q is O:
        return Q if P is O else P
    x,y = P
    u,v = Q
    if x == u and (y+v)%p == 0:
        return O
    t,b = (3*x*x,2*y) if P == Q else (v-y,u-x)
    inv = pow(b,-1,p)
    m = t*inv%p
    X = (m*m-x-u)%p
    Y = (m*(x-X)-y)%p
    assert (Y*Y-X**3-7)%p == 0
    if trace:
        print(P,Q,t%p,b%p,inv,m,(X,Y))
    return X,Y

def mul(s,P=G):
    R = O
    for bit in bin(s)[2:]:
        R = add(R,R)
        if bit == '1':
            R = add(R,P)
    return R

points = {(x,y) for x in range(p) for y in range(p) if (y*y-x**3-7)%p == 0}
assert G in points and len(points)+1 == n
R = O
for j in range(1,n+1):
    R = add(R,G)
    assert R == mul(j) and (R is O) == (j == n)
assert 67 == 44+23 and 44 == 23+21 and 23 == 21+2 and 21 == 10*2+1
assert 32*44-21*67 == 1
for i,j in [(1,1),(2,1),(3,3),(6,6),(12,1),(2,2),(4,1)]:
    add(mul(i),mul(j),True)
Q = mul(d)
P = 2**256-2**32-977
assert (P%4)==3
print('p real',P)
pub = bytes([2+Q[1]%2,Q[0]])
digest = hashlib.new('ripemd160',sha(pub)).digest()
payload = b'\x00'+digest
checksum = double(payload)[:4]
abc = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
value = num(payload+checksum)
addr = ''
while value:
    value, digit = divmod(value,len(abc))
    addr = abc[digit]+addr
addr = '1'+addr
assert len(abc)==58 and digest[0] and sum(abc.index(c)*58**j for j,c in enumerate(addr[::-1])) == num(payload+checksum)
for label,val in [('Q',pub),('SHA Q',sha(pub)),('160',digest),('control',checksum)]:
    show(label,val)
print(addr)
z = num(sha(msg))%n
k = 5  # Doar pentru exemplul public. Nu folosi într-un portofel.
r = mul(k)[0]%n
s = pow(k,-1,n)*(z+r*d)%n
assert r and s
print('semnare',z,k,r,s,pow(k,-1,n),z+r*d)
def verify(data):
    w = pow(s,-1,n)
    u,v = num(sha(data))*w%n,r*w%n
    X = add(mul(u),mul(v,Q),True)
    print('verificare',w,u,v,mul(u),mul(v,Q),X)
    return X is not O and X[0]%n == r
assert verify(msg) and not verify(bad)
tx = msg+f'|Q={pub.hex()}|r={r}|s={s}'.encode()
print(tx)
A,B,C,D = map(double,[b'miner=1',tx,b'C',b'D'])
L,F = double(A+B),double(C+D)
root = double(L+F)
for label,val in zip('ABCDLFR',[A,B,C,D,L,F,root]):
    show(label,val)
assert double(double(B+A)+F)!=root
bits = 0x1f100000
target = (bits & 0x7fffff) << (8*((bits>>24)-3))
assert target == 2**244
def header(i,tree=root):
    return struct.pack('<I32s32sIII',1,bytes(32),tree,1700000000,bits,i)
def mine():
    for i in range(2**32):
        h = double(header(i))
        if i<3:
            show(str(i),h[::-1])
        if le(h)<=target:
            return i,h
    raise ValueError('Spațiu epuizat')
nonce,h = mine()
assert len(header(nonce))==80
print('nonce',nonce)
show('antet',header(nonce))
show('bloc',h[::-1])
modified = double(double(A+double(tx.replace(msg,bad)))+F)
assert modified!=root and le(double(header(nonce,modified)))>target
show('modificat',double(header(nonce,modified))[::-1])
prob = Fraction(target+1,2**256)
print('probabilitate',float(prob),float(1/prob),int(1/prob),1-(1-float(prob))**4096)
print('ajustare',2016*600,2016*600//86400,2016*600//2)
for gap in [1,2,3,6]:
    print(gap,100*Fraction(1,4)**gap,float(100*Fraction(1,4)**gap))
coin = 10**8
sub = 50*coin
rewards = [sub>>j for j in range(sub.bit_length())]
total = sum(rewards)*210000
print(len(rewards),rewards[-2:],total,210000*2*sub-total)
assert total == 2099999997690000 and sub>>33 == 0

# Exemplele intermediare și rotunjirile din tabele.
assert [5*unit-200-x for x in (299,0,301)] == [1,300,-1]
assert [v*coin//unit for v in (500,200,299,1)] == [500000000,200000000,299000000,1000000]
assert [ord(ch) for ch in 'U0|B=2A93'] == [85,48,124,66,61,50,65,57,51]
assert [rot(x,1,8) for x in (50,51)] == [25,153]
assert 64+16+4+1 == 85 and (85^48)==101 and (85^48).bit_count()==4
assert 2**32==4294967296 and len(msg)*8==112 and 512-112-1-64==335
assert (335-7)//8==41 and sha(msg)[0]^sha(bad)[0]==0x56
assert (num(sha(msg))^num(sha(bad))).bit_count()==115
assert [round(100*(1-math.prod((365-j)/365 for j in range(i))),2) for i in [22,23]]==[47.57,50.73]
assert math.comb(23,2)==253 and (10+5)%12==3 and (-2)%12==10
assert [x**3+7 for x in range(-2,3)]==[-1,6,7,8,15]
assert 22**2==7*p+15 and (-22)%p==45 and 52**3%p+7==49
assert 12*32==5*p+49 and 44*32==1408 and 17*4==68
assert 49**2-4==35*p+52==2397 and 49*(2-52)-22==-37*p+7==-2472
assert 60**2-52-2==52*p+62==3546 and 60*(52-62)-7==-10*p+63==-607
assert mul(78)==(2,45) and mul(80)==G and bin(d)=='0b1101'
assert [mul(j) for j in (2,3,4,5,6,12,13)]==[(52,7),(62,63),(25,17),(46,40),(11,20),(14,65),(55,17)]
assert 67-17==50 and len(payload+checksum)==25 and 55==3*16+7
assert [int(sha(msg).hex()[:j],16)%n for j in range(1,4)]==[4,78,70]
assert (z,k,r,s)==(24,5,46,77) and num(sha(bad))%n==25
assert 26**2-25-2==649 and 26*(25-46)-17==-563
assert 46*13==598 and 16*622==9952==125*n+77
assert 24*39==936==11*n+67 and 46*39==1794==22*n+56 and 25*39%n==27
assert [mul(67),mul(56,Q),mul(27)]==[(14,2),(54,50),(17,37)]
assert 2**10==1024 and 10*len(root)==320 and 2*len(root)==64
assert [struct.calcsize(fmt) for fmt in ('<I','32s','<I32s32sII','<I32s32sIII')]==[4,32,76,80]
assert nonce==3318==12*256+246 and nonce+1==3319
assert 16**5==2**20 and target==2**(20+8*28)
assert round(100*(1-(1-float(prob))**4096),2)==63.22
assert 2016*600==1209600==14*86400 and 2016-1==2015
assert [Fraction(t,14) for t in (7,14,28)]==[Fraction(1,2),1,2]
assert [int(1/prob)*i for i in (1,2,3)]==[4095,8190,12285]
assert [100*Fraction(1,4)**j for j in (1,2,3,6)]==[25,6.25,1.5625,0.0244140625]
assert [x*210000//coin for x in rewards[:4]]==[10500000,5250000,2625000,1312500]
assert [Fraction(x,coin) for x in rewards[:4]]==[50,25,12.5,6.25]
assert rewards[31:]==[2,1] and 210000*2*sub-total==2310000
assert Fraction(total,coin)==Fraction('20999999.9769')
assert Fraction(210000*2*sub-total,coin)==Fraction('0.0231')

# Verifică și transcrierea în fișierul pe care îl citește elevul.
import re
doc = Path(__file__).with_name('crypto.md').read_text(encoding='utf-8')
assert len(re.findall(r'^# ',doc,re.M))==1
assert re.findall(r'^## (\d+)\. ',doc,re.M)==list(map(str,range(1,20)))
assert re.findall(r'^\[\[DEMO:(\w+)\]\]$',doc,re.M)==['avalansa','curba','semnatura','lant']
assert doc.count(r'\[')==doc.count(r'\]') and doc.count(r'\(')==doc.count(r'\)')
parts = doc.split('```')
assert len(parts)%2==1
for diagram in parts[1::2]:
    assert diagram.startswith('text\n') and max(map(len,diagram.splitlines()))<=72
assert tx.decode() in doc and addr in doc and str(2**256) in doc.replace('\n','')
assert header(nonce).hex() in doc.replace('\n','') and f'{target:064x}' in doc
for data in [sha(msg),sha(bad),B,root,h[::-1],double(header(nonce,modified))[::-1],digest,checksum]:
    assert data.hex() in doc.replace(' ','')
hashes = [sha(msg),sha(pub),A,B,C,D,L,F,root,h[::-1]]+[double(header(i))[::-1] for i in range(3)]
for left,right in re.findall(r'([a-f0-9]{8})…([a-f0-9]{8})',doc):
    assert any(x.hex().startswith(left) and x.hex().endswith(right) for x in hashes),(left,right)
print('OK — calcule, semnătură, modificări, arbore, minare și document')
