import os,json,urllib.request
N=[chr(97+(s%4)*2+(s//4)%2)+str(s//4+1) for s in range(32)]
R=[s//4 for s in range(32)]
F=[(s%4)*2+(s//4)%2 for s in range(32)]
J={1:[],2:[],3:[],4:[]};T={1:[],2:[],3:[],4:[]}
for s in range(32):
 r=R[s];f=F[s];a,b,c,d,e,h=[],[],[],[],[],[]
 for g,(u,v) in enumerate(((3,4),(4,5),(-5,-4),(-4,-3))):
  m=s+(u if r%2==0 else v)
  if 0<=m<32 and abs(F[m]-f)==1:
   l=m+(v if r%2==0 else u)
   if 0<=l<32 and abs(F[l]-F[m])==1:(a if g<2 else b).append((l,m));c.append((l,m))
   (d if g<2 else e).append(m);h.append(m)
 J[1].append(a);J[3].append(b);J[2].append(c);J[4].append(c)
 T[1].append(d);T[3].append(e);T[2].append(h);T[4].append(h)
E=[0]*160
for s in range(32):
 r=R[s];f=F[s];E[32+s]=100+8*r+5*(r==0);E[96+s]=-(100+8*(7-r)+5*(r==7));k=7-abs(2*r-7)+min(4,7-abs(2*f-7));E[64+s]=175+k;E[128+s]=-175-k
I=10**6;B=10000;C=0;H={};K=[[None,None] for _ in range(64)];Y={}
def f(b,s,p,t,c,o):
 y=False
 for l,m in J[p][s]:
  z=b[m]
  if z and (z<=2)!=(p<=2) and b[l]==0:
   y=True;b[s]=0;b[m]=0;b[l]=p
   if(p==1 and l>=28)or(p==3 and l<4):o.append((tuple(t)+(l,),tuple(c)+(m,)))
   else:f(b,l,p,t+[l],c+[m],o)
   b[s]=p;b[m]=z;b[l]=0
 if not y and len(t)>1:o.append((tuple(t),tuple(c)))
def g(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p<=2)==(s==0):
   for l,m in J[p][i]:
    z=b[m]
    if z and (z<=2)!=(p<=2) and b[l]==0:f(b,i,p,[i],[],o);break
 return o
def G(b,s):
 c=g(b,s)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p and (p<=2)==(s==0):
   for l in T[p][i]:
    if b[l]==0:o.append(((i,l),()))
 return o
def d(b,m):
 t,c=m;p=b[t[0]];b[t[0]]=0;k=[b[x] for x in c]
 for x in c:b[x]=0
 b[t[-1]]=p;w=(p==1 and t[-1]>=28)or(p==3 and t[-1]<4)
 if w:b[t[-1]]=p+1
 return p,k
def u(b,m,i):
 t,c=m;p,k=i;b[t[-1]]=0
 for x,z in zip(c,k):b[x]=z
 b[t[0]]=p
def V(b):
 s=0;a=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;s+=E[p*32+i];a+=[0,100,175,-100,-175][p]
   if p%2:
    for t in T[p][i]:
     if b[t]==0:s+=4-2*p
 if a:s+=a*(24-n)//32
 return s
class X(Exception):pass
def Q(b,s,a,z,y):
 global C
 C+=1
 if C>B:raise X()
 w=V(b) if s==0 else -V(b)
 if w>=z:return z
 if w>a:a=w
 if y>12:return a
 for m in g(b,s):
  i=d(b,m)
  try:w=-Q(b,1-s,-z,-a,y+1)
  finally:u(b,m,i)
  if w>=z:return z
  if w>a:a=w
 return a
def S(b,s,D,a,z,y):
 global C
 C+=1
 if C>B:raise X()
 L=G(b,s)
 if not L:return -100000+y
 if D<=0:return Q(b,s,a,z,y)
 k=(bytes(b),s,D);t=H.get(k);r=None
 if t is not None:
  w,l,r=t
  if l==0:return w
  if l==1 and w>=z:return w
  if l==-1 and w<=a:return w
 def o(m):
  k=0
  if m[0]==r:k-=1000000
  if m[1]:k-=100000+75*(b[m[1][0]] in(2,4))
  elif m[0] in K[y]:k-=1000
  return k-Y.get((s<<10)|(m[0][0]<<5)|m[0][-1],0)
 if len(L)>1:L.sort(key=o)
 w=-I;n=L[0];A=a
 for m in L:
  i=d(b,m)
  try:e=-S(b,1-s,D-1,-z,-a,y+1)
  finally:u(b,m,i)
  if e>w:w=e;n=m
  if e>a:a=e
  if a>=z:
   if not m[1]:
    if m[0]!=K[y][0]:K[y][1]=K[y][0];K[y][0]=m[0]
    h=(s<<10)|(m[0][0]<<5)|m[0][-1];Y[h]=Y.get(h,0)+D*D
   break
 H[k]=(w,1 if w>=z else -1 if w<=A else 0,n[0]);return w
def Z(b,s):
 global C,H
 L=G(b,s)
 if len(L)==1:return L[0]
 w=L[0];H={};K[:]=[[None,None] for _ in range(64)];Y.clear();O={}
 for D in range(1,14):
  C=0;L.sort(key=lambda m:-O.get(m,0))
  try:
   a=-I;e=None
   for m in L:
    i=d(b,m)
    try:v=-S(b,1-s,D-1,-I,-a,1)
    finally:u(b,m,i)
    O[m]=v
    if v>a:a=v;e=m
   w=e
  except X:break
 return w
def P(o):
 t=o.split(' ');b=[0]*32
 for i,c in enumerate(t[0]):b[i]='.bBwW'.find(c)
 return b,0 if t[1]=='b' else 1
U=os.environ['MAKEFUN_ENV_URL']
def p(t,o):
 r=urllib.request.Request(U+t,json.dumps(o).encode(),{'Content-Type':'application/json'})
 with urllib.request.urlopen(r) as x:return json.load(x)
def m():
 g=p('/game',{})
 while g['status']!='done':
  if g['status']=='your_move':
   b,s=P(g['position']);v=Z(b,s);w=''.join(N[s] for s in v[0])
   if w not in g['legal_moves']:w=g['legal_moves'][0]
   try:g=p('/move',{'game':g['game'],'move':w})
   except:g=p('/move',{'game':g['game'],'move':g['legal_moves'][0]})
  else:g=p('/game',{})
m()
