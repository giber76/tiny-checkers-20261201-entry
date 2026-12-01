import json,os,sys,urllib.request as q
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 r=q.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with q.urlopen(r) as x:return json.load(x)
N=[]
for s in range(32):
 r,c=s//4,(s%4)*2+(s//4)%2;N+=[tuple((r+a)*4+(c+b)//2 if 0<=r+a<8 and 0<=c+b<8 else-1 for a,b in((-1,-1),(-1,1),(1,-1),(1,1)))]
PM=tuple(ord(c)-45 for c in ',515---,.22/144037748;;7<@@=---,')
PK=tuple(ord(c)-46 for c in '(.1+.41+.4714:7117:4174.+14.+1.(')
def D(s,f,o,c,p,m,k,d):
 v=0
 for x in(range(4)if k else(2-2*d,3-2*d)):
  a=N[s][x];b=N[a][x]if a>=0 else-1
  if a<0 or b<0 or not(o>>a)&1 or(c>>b)&1:continue
  v=1;n=p|(1<<a);w=(c&~(1<<s)&~(1<<a))|(1<<b)
  if not k and b//4==7*(1-d):m.append(f|(b<<5)|(n<<10)|(n.bit_count()<<42))
  else:D(b,f,o&~(1<<a),w,n,m,k,d)
 if p and not v:m.append(f|(s<<5)|(p<<10)|(p.bit_count()<<42))
def C(wm,wk,bm,bk,d,m):
 o=(bm|bk)if d==0 else(wm|wk);c=wm|wk|bm|bk;u=(wm|wk)if d==0 else(bm|bk);h=(wk if d==0 else bk);b=u
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l;D(s,s,o,c,0,m,(h>>s)&1,d)
 return c,u,h
def G(wm,wk,bm,bk,d):
 m=[];o,u,h=C(wm,wk,bm,bk,d,m)
 if m:return m
 b=u
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l
  for x in(range(4)if(h>>s)&1 else(2-2*d,3-2*d)):
   t=N[s][x]
   if t>=0 and not(o>>t)&1:m.append(s|(t<<5))
 return m
def A(wm,wk,bm,bk,d,mv):
 f=mv&31;t=(mv>>5)&31;c=(mv>>10)&0xffffffff
 m,k,o,p=(wm,wk,bm,bk)if d==0 else(bm,bk,wm,wk)
 m&=~(1<<f);o&=~c;p&=~c;q=(k>>f)&1;k&=~(1<<f);m|=1<<t
 if q:k|=1<<t
 elif t//4==7*(1-d):m&=~(1<<t);k|=1<<t
 return(m,k,o,p)if d==0 else(o,p,m,k)
def V(wm,wk,bm,bk,d):
 a=0;p=0
 for b,v,t,s in((wm,100,PM,1),(wk,130,PK,1),(bm,100,PM,-1),(bk,130,PK,-1)):
  while b:
   l=b&-b;x=l.bit_length()-1;b^=l;a+=s*v;p+=s*t[x if s>0 else 31-x]
 n=(wm|wk|bm|bk).bit_count();z=a+p+a*(24-n)//96
 return z if d==0 else-z
class S:
 n=0;c=30000;t={};a=0;k={};h={}
 def Q(s,wm,wk,bm,bk,d,a,b):
  v=V(wm,wk,bm,bk,d)
  if v>=b:return b
  if v>a:a=v
  s.n+=1
  if s.n>s.c:s.a=1;return a
  m=[];C(wm,wk,bm,bk,d,m)
  for mv in m:
   x,y,z,w=A(wm,wk,bm,bk,d,mv);r=-s.Q(x,y,z,w,1-d,-b,-a)
   if s.a:return a
   if r>=b:return b
   if r>a:a=r
  return a
 def R(s,wm,wk,bm,bk,d,e,a,b,y):
  s.n+=1
  if s.n>s.c:s.a=1;return 0
  if e<=0:return s.Q(wm,wk,bm,bk,d,a,b)
  k=wm|(wk<<32)|(bm<<64)|(bk<<96)|(d<<128);t=s.t.get(k)
  if t and t[0]>=e and(t[2]==0 or(t[2]==1 and t[1]>=b)or(t[2]==2 and t[1]<=a)):return t[1]
  m=G(wm,wk,bm,bk,d)
  if not m:return-100000+y
  z=s.k.get(y,());m.sort(key=lambda u:(-(u>>42),-(u in z),-s.h.get(u&1023,0)));o=-10**9;w=a
  for mv in m:
   x,y2,z2,w2=A(wm,wk,bm,bk,d,mv);r=-s.R(x,y2,z2,w2,1-d,e-1,-b,-w,y+1)
   if s.a:return 0
   if r>o:o=r
   if r>w:w=r
   if w>=b:
    if mv>>10==0:s.k[y]=[mv]+s.k.get(y,[])[:1];s.h[mv&1023]=s.h.get(mv&1023,0)+e*e
    break
  f=2 if o<=a else(1 if o>=b else 0)
  if len(s.t)<400000:s.t[k]=(e,o,f)
  return o
 def B(s,wm,wk,bm,bk,d):
  s.n=0;s.a=0;m=G(wm,wk,bm,bk,d)
  if not m:return None
  if len(m)==1:return m[0]
  z=m[0]
  for e in range(1,15):
   s.a=0;u=z;v=-10**9;w=-10**9;m.sort(key=lambda u:-(u>>42))
   for mv in m:
    x,y,z2,w2=A(wm,wk,bm,bk,d,mv);r=-s.R(x,y,z2,w2,1-d,e-1,-10**9,-w,1)
    if s.a:break
    if r>v:v=r;u=mv
    if r>w:w=r
   if s.a:break
   z=u
   if s.n>s.c:break
  return z
def M(mv,legal):
 if mv is None:return legal[0]
 f=mv&31;t=(mv>>5)&31;c=(mv>>10)&0xffffffff
 for s in legal:
  p=[(int(b)-1)*4+(ord(a)-97)//2 for a,b in zip(s[::2],s[1::2])]
  if p[0]==f and p[-1]==t:
   v=0
   for x,y in zip(p,p[1:]):
    if abs(x//4-y//4)==2:v|=1<<((x+y)//2+((x//4)%2)*((x%4+y%4)%2))
   if v==c:return s
 return legal[0]
def Y(p):
 a,b,_=p.split();z=[0,0,0,0]
 for i,ch in enumerate(a):
  j="bBwW".find(ch)
  if j>=0:z[j]|=1<<i
 return(*z,0 if b=='b' else 1)
if __name__=="__main__":
 e=S();n=0
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   wm,wk,bm,bk,d=Y(g["position"]);e.c=30000-10000*(n>499)-8000*(n>799)
   m=e.B(wm,wk,bm,bk,d);n+=1
   g=P("/move",{"game":g["game"],"move":M(m,g["legal_moves"])})
# no clock, no rng
