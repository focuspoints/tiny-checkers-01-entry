import http.client as H,json as Y,os,random as R,urllib.parse as U
O=os.getenv;E,G,N,W,P=O("MAKEFUN_ENV_URL",""),R.Random(O("MAKEFUN_TRIAL_SEED","0")),range(32),int.bit_count,0x666600
Q=[chr(97+(i&3)*2+(i>>2&1))+str((i>>2)+1)for i in N]
S,J=[[[[],[],[]]for _ in N]for _ in(0,1)]
for i in N:
 r,f=i>>2,(i&3)*2+(i>>2&1)
 for a in-1,1:
  for b in-1,1:
   if 8>r+a>-1<f+b<8:
    n=(r+a)*4+(f+b>>1);x=1<<n;S[i][a<0]+=[(n,x)]
    if 8>r+2*a>-1<f+2*b<8:q=(r+2*a)*4+(f+2*b>>1);J[i][a<0]+=[(x,q,1<<q)]
 S[i][2]=S[i][0]+S[i][1];J[i][2]=J[i][0]+J[i][1]
M,D,L=(1<<32)-1,0x707070,0x81818181;A,I,B=D<<5,D<<5|14,D|7<<28
mv=lambda e,s:(e>>4|(e&A)>>5|(e&B)>>3)if s>0 else(e<<4|(e&D)<<5|(e&I)<<3)
def jp(e,o,s):
 if s>0:t=(e>>4)&o;return(t&A)>>5|(t&B)>>3|(((e&A)>>5)&o)>>4|(((e&B)>>3)&o)>>4
 t=(e<<4)&o;return(t&D)<<5|(t&I)<<3|(((e&D)<<5)&o)<<4|(((e&I)<<3)&o)<<4
def cj(m,o,k,s):e=~(m|o)&M;z=m&k;return jp(e,o,s)&m|(jp(e,o,-s)&z if z else 0)
def gm(m,o,k,s,j):
 u,c,r,x,a=[],m|o,15<<28 if s>0 else 15,s<0,j or m
 while a:
  b=a&-a;i=b.bit_length()-1;a^=b;y=k&b;t=2 if y else x
  if j:
   v=[]
   def df(p,q,eo,ec,h):
    z=0
    for g,d,l in J[p][t]:
     if eo&g and not ec&l:
      z=1
      if not y and l&r:v.append((d,l,q|g,1,h+(d,)))
      else:df(d,q|g,eo^g,ec^g,h+(d,))
    if not z:v.append((p,1<<p,q,0,h))
   df(i,0,o,c^b,(i,))
   for d,z,q,n,h in v:u+=[((m^b)|z,o^q,(k&~q&~b)|(z if y|n else 0),i<<5|d,W(q)+W(q&k)*2,n,h)]
  else:
   for d,z in S[i][t]:
    if not c&z:n=not y and(z&r)>0;u+=[((m^b)|z,o,(k&~b)|(z if y|n else 0),i<<5|d,0,n,(i,d))]
 return u
def ev(m,o,k,s):
 p,q=(m,o)if s>0 else(o,m);a,b,c,d=p&~k,p&k,q&~k,q&k;na,nb,nc,nd=map(W,(a,b,c,d))
 t=(na-nc)*100+(nb-nd)*142;e=~(p|q)&M;u,w=mv(e,1),mv(e,-1);h=lambda x,y:W(a&x)-W(c&y);f=255<<16
 v=t+6*h(65280,f)+16*h(f,65280)+34*h(15<<24,240)+10*h(P,P)
 if b|d:v+=12*(W(b&P)-W(d&P))-8*(W(b&L)-W(d&L))
 v+=(15*W(a&6)+7*W(a&9))*(nc>0)-(15*W(c&6<<28)+7*W(c&9<<28))*(na>0)
 return(v+3*(W(u&p)+W(w&b)-W(w&q)-W(u&d))+(t*(24-na-nb-nc-nd)>>5))*s
class Z(Exception):pass
T,C={},[0,0]
def sr(m,o,k,s,c,d,a,b,l):
 C[0]+=1
 if C[0]>=C[1]:raise Z()
 if c>39:return 0
 y=(m,o,k,s);tm=0
 if c<32 and(e:=T.get(y)):
  ed,ef,v,tm=e
  if ed>=d and l and abs(v)<9e3 and(ef<1 or ef<2 and v>=b or ef>1 and v<=a):return v
 j=cj(m,o,k,s)
 if not j:
  e=~(m|o)&M;z=m&k
  if not(mv(e,s)&m or z and mv(e,-s)&z):return l-1e4
  if d<1:return ev(m,o,k,s)
  if d<3 and l and abs(b)<9e3 and(sv:=ev(m,o,k,s))-80*d>=b:return sv
 ms=gm(m,o,k,s,j);ms.sort(key=lambda u:(-u[4],u[3]!=tm,-u[5]))
 O,V,X,nd,nc=a,-2e4,0,d-(d>0 or not j),(c+1)*(not j)
 for i,(x,w,z,q,_,cr,_)in enumerate(ms):
  r=i>2<d and not(j or cr)
  v=-sr(w,x,z,-s,nc,nd-r,-b if i<1 else-a-1,-a,l+1)
  if i and(a<v<b or r and v>a):v=-sr(w,x,z,-s,nc,nd,-b,-a,l+1)
  if v>V:V,X=v,q
  if v>a:
   a=v
   if a>=b:break
 if c<32 and abs(V)<9e3:len(T)>2e5 and T.clear();T[y]=(d,(V>=b)+(V<=O)*2,V,X)
 return V
def pk(r0,l):
 if len(l)<2:return l[0]
 a,b,c=r0.split();p=q=k=0
 for i in N:x=a[i];p|=(x in"bB")<<i;q|=(x in"wW")<<i;k|=(x in"BW")<<i
 s,c=(b=="b")*2-1,int(c);m,o=(p,q)if s>0 else(q,p);j=cj(m,o,k,s);nc=(c+1)*(not j)
 ms=[(*u[:3],s0,G.random())for u in gm(m,o,k,s,j)if(s0:="".join(Q[x]for x in u[6]))in l]or[(0,0,0,l[0],0)]
 n=W(m|o);C[:]=[0,(16000 if n<5 else min(42000,44400-800*n))>>(c>19)];bm=ms[0][3]
 for d in N[1:]:
  try:
   ms.sort(key=lambda u:(u[3]!=bm,-u[4]));a=-2e4;cb=bm
   for i,(x,w,z,q,_)in enumerate(ms):
    v=-sr(w,x,z,-s,nc,d-1,-2e4 if i<1 else-a-1,-a,1)
    if i and v>a:v=-sr(w,x,z,-s,nc,d-1,-2e4,-a,1)
    if v>a:a=v;cb=q
   bm=cb
   if abs(a)>9e3:break
  except Z:break
 return bm
u=U.urlsplit(E);K=[0]
def po(p,b):
 for _ in 0,1,2:
  try:
   K[0]=K[0]or H.HTTPConnection(u.hostname,u.port or 80)
   K[0].request("POST",u.path+p,Y.dumps(b),{"content-type":"application/json"})
   if(r:=K[0].getresponse()).status<400:return Y.loads(r.read())
  except:pass
  K[0]=0
 return{"status":"d"}
while E and(g:=po("/game",{}))["status"][0]!="d":
 T.clear()
 while g["status"][0]=="y":
  l=g["legal_moves"]
  try:m=pk(g["position"],l)
  except:m=l[0]
  g=po("/move",{"game":g["game"],"move":m})
