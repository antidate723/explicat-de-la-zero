"""Reface exemplul din sistem.md. Timpii sunt exprimați în microsecunde."""
from collections import deque
from pathlib import Path
import re
import xml.etree.ElementTree as ET

a = ord('A')
assert a == 65 and f'{a:08b}' == '01000001' and chr(a).encode() == b'A'
print(a, 2**6 + 2**0, 300, 1000, 10**6)
print("alimentare", 3.3, 0.9, 1.1, 0.8, 2.0)
print("contact", 3.3/(10000+100)*1e3, 3.3*100/10100, 3.3/2)
print("memorie", list(range(8)), (2+6)//2)
sample = [250 + n*1000 for n in range(7)]
stable = sample[2:]
ready = stable[-1]+150+100
print(sample, ready)
def schedule(q=2000, switch=100):
    jobs = dict(E=6000, R=3000, S=4000)
    queue = deque(jobs)
    now = 0
    done = {}
    trace = []
    while queue:
        p = queue.popleft()
        if trace and trace[-1][0]!=p:
            now += switch
        start = now
        dt = min(q,jobs[p])
        jobs[p] -= dt
        now += dt
        trace.append((p,start,now))
        if jobs[p]:
            queue.append(p)
        else:
            done[p] = now
    return trace,done
trace,done = schedule()
for q in (2000,1000,6000):
    t,d = schedule(q)
    print(q,t,d,13000/t[-1][2],(sum(d.values())-13000)/3000)
va = 0x00007F3A12345678
page = 4*1024
indices = [(va>>k)&511 for k in (39,30,21,12)]
off = va%page
print(va,va//page,indices,off,hex(off))
for i,n in enumerate(indices):
    print(n,bin(n),f'{n:09b}',n*8,hex((i+1)*page+n*8))
print(hex(0xabc*page+off),0xabc*page+off,0xabc, 2**48, 2**36*8, 2**39, 2**30, 2**21)
print(0x2a7c%page,hex(7*page+0xa7c),7*page+0xa7c)
print("écran",1920*1080*4,(200*1920+300)*4,1920*1080*4*60)
submit=ready+done['E']+600
frame=1000000/60
scan=frame*2 + frame*200/1080
print(ready,submit,frame,frame*2-submit,scan,scan+2000,scan+2000+frame)
print("save",50000+200+800+1500,4096*8,4096/512)
