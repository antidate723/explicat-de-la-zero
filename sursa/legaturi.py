# python3 sursa/legaturi.py pagina…  →  verifică ancorele interne și linkurile externe
import re,sys,os,html,urllib.request,concurrent.futures as cf
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site');P={f:open(f'{S}/{f}').read() for f in os.listdir(S) if f.endswith('.html')};E={}
for n in sys.argv[1:]:
    for l in set(re.findall(r'<a [^>]*href="([^"]+)"',P[n+'.html'])):
        l=html.unescape(l)
        if l.startswith('http'): E.setdefault(l,n);continue
        f,_,a=l.partition('#');f=f or n+'.html'
        if f not in P or a and f'id="{a}"' not in P[f]: print('INTERN',n,l)
def v(u):
    try: return urllib.request.urlopen(urllib.request.Request(u.split('#')[0],headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/130'}),timeout=20).status
    except Exception as e: return getattr(e,'code',type(e).__name__)
with cf.ThreadPoolExecutor(12) as x:
    for u,r in zip(E,x.map(v,E)):
        if r!=200: print(r,E[u],u)
print(len(E),'externe')
