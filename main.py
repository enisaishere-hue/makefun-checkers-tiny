import os,json
from http.client import HTTPConnection
from urllib.parse import urlparse
R=[i//4 for i in range(32)]
F=[i%4*2+(i//4&1) for i in range(32)]
FW=[[]for _ in range(32)];BW=[[]for _ in range(32)]
JF=[[]for _ in range(32)];JB=[[]for _ in range(32)]
for i in range(32):
 r,f=R[i],F[i]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   j=a*4+(b-(a&1))//2
   (FW if dr>0 else BW)[i].append(j)
   c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:(JF if dr>0 else JB)[i].append((c*4+(d-(c&1))//2,j))
def cap(b,s,i,pt,out):
 p=b[i];n=0
 for l,o in(JF[i]+JB[i] if p%2==0 else JF[i] if s==0 else JB[i]):
  q=b[o]
  if q and(q-1)//2!=s and not b[l]:
   n+=1;b[l]=p;b[i]=0;b[o]=0
   if p%2 and(l//4==7 if s==0 else l//4==0):out.append(tuple(pt+[l]))
   else:cap(b,s,l,pt+[l],out)
   b[i]=p;b[o]=q;b[l]=0
 if not n and len(pt)>1:out.append(tuple(pt))
def hc(b,s):
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for l,o in(JF[i]+JB[i] if p%2==0 else JF[i] if s==0 else JB[i]):
    q=b[o]
    if q and(q-1)//2!=s and not b[l]:return 1
 return 0
def gen(b,s):
 if hc(b,s):
  c=[]
  for i,p in enumerate(b):
   if p and(p-1)//2==s:cap(b,s,i,[i],c)
  return c
 m=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for t in(FW[i]+BW[i] if p%2==0 else FW[i] if s==0 else BW[i]):
    if not b[t]:m.append((i,t))
 return m
def cp(m):return abs(R[m[1]]-R[m[0]])==2
def ap(b,m):
 c=b[:];p=c[m[0]]
 for a,z in zip(m,m[1:]):
  c[z]=p;c[a]=0
  if abs(R[z]-R[a])==2:
   r=(R[a]+R[z])//2;f=(F[a]+F[z])//2;c[r*4+(f-(r&1))//2]=0
 if p%2 and(m[-1]//4==7 if p==1 else m[-1]//4==0):c[m[-1]]=p+1
 return c
V=[[0]*32 for _ in range(5)]
for i in range(32):
 V[1][i]=100+R[i]*8+(6 if R[i]==0 else 0)+(4 if 2<=F[i]<=5 else 0)
 V[2][i]=263-abs(F[i]*2-7)//2
for i in range(32):
 V[3][i]=-V[1][31-i]
 V[4][i]=-V[2][31-i]
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=V[p][i]
 return s
T={};H={};N=[0];B=[6000];P=[0]
class X(Exception):pass
def sr(b,s,d,a,be,q,pl):
 N[0]+=1
 if N[0]>B[0]:raise X
 if q>=40:return 0
 k=(bytes(b),s,d,q);e=T.get(k);bm=None
 if e:
  f,v,bm=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=a:return v
 ms=gen(b,s)
 if not ms:return -99990+pl
 if d<=0:
  if not hc(b,s):return ev(b) if s==0 else -ev(b)
  if d<=-8:return ev(b) if s==0 else -ev(b)
 def sc(m):
  v=H.get((m[0],m[-1]),0)
  if m==bm:v+=100000
  if cp(m):v+=500+100*len(m)
  elif m[-1]//4==7 and s==0 or m[-1]//4==0 and s==1:v+=40
  return -v
 if len(ms)>2:ms.sort(key=sc)
 a0=a;bv=-10**9;bb=ms[0]
 for m in ms:
  v=-sr(ap(b,m),1-s,d-1,-be,-a,q+(0 if cp(m) else 1),pl+1)
  if v>bv:bv=v;bb=m
  if v>a:a=v
  if a>=be:break
 if bv<=a0:T[k]=(2,bv,bb)
 elif bv>=be:T[k]=(1,bv,bb)
 else:T[k]=(0,bv,bb)
 if a>=be and not cp(bb):H[(bb[0],bb[-1])]=H.get((bb[0],bb[-1]),0)+d*d
 return bv
def nm(m):return ''.join('abcdefgh'[F[i]]+str(R[i]+1) for i in m)
def ch(pos):
 pt=pos.split();b=['.bBwW'.index(c) for c in pt[0]]
 s=0 if pt[1]=='b' else 1;q=int(pt[2])
 ms=gen(b,s)
 if len(ms)==1:return nm(ms[0])
 n=sum(1 for p in b if p)
 B[0]=7000 if n>18 else 11000 if n>12 else 17000 if n>6 else 30000
 if q>=30:B[0]=5000
 elif P[0]>120:B[0]//=2
 N[0]=0;best=ms[0]
 for d in range(1,13):
  try:
   ms.sort(key=lambda m:0 if m==best else 1)
   bv=-10**9;bb=best
   for m in ms:
    v=-sr(ap(b,m),1-s,d-1,-10**9,10**9,q+(0 if cp(m) else 1),1)
    if v>bv:bv=v;bb=m
   best=bb
  except X:break
 return nm(best)
u=urlparse(os.environ['MAKEFUN_ENV_URL'])
c=HTTPConnection(u.hostname,u.port or 80,timeout=120)
def call(p,o):
 c.request('POST',p,json.dumps(o),{'Content-Type':'application/json'})
 r=c.getresponse();return json.loads(r.read())
while 1:
 g=call('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  P[0]=g.get('plies',0)
  try:m=ch(g['position'])
  except Exception:m=g['legal_moves'][0]
  h=call('/move',{'game':g['game'],'move':m})
  if h.get('status') in('your_move','over'):g=h
  else:g=call('/move',{'game':g['game'],'move':g['legal_moves'][0]})
