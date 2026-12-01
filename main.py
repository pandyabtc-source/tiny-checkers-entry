import json,os,sys,urllib.request as U,urllib.error as E
F="abcdefgh"
D=[(-1,-1),(1,-1),(-1,1),(1,1)]
def nb(i,d):
 r,k=divmod(i,4);f=k*2+(r&1);a,b=D[d];f+=a;r+=b
 return r*4+(f>>1)if 0<=f<8 and 0<=r<8 else -1
N=[[nb(i,d)for d in range(4)]for i in range(32)]
R=[(),(2,3),(0,1,2,3),(0,1),(0,1,2,3)]
J=[None]+[[[(N[i][d],N[N[i][d]][d])for d in R[p]if N[i][d]>=0 and N[N[i][d]][d]>=0]for i in range(32)]for p in(1,2,3,4)]
S=[None]+[[[N[i][d]for d in R[p]if N[i][d]>=0]for i in range(32)]for p in(1,2,3,4)]
V=[0,100,300,100,300]
FO=[[0,0,0,1,1],[0,1,1,0,0]]
def mir(i):
 r,k=divmod(i,4);f=k*2+(r&1);r=7-r
 return r*4+((f-(r&1))>>1)
def pm(i):
 r,k=divmod(i,4);f=k*2+(r&1)
 return(0,0,3,7,13,22,36,0)[r]+(0,2,5,7,7,5,2,0)[f]+(6 if r==0 else 0)
def pk(i):
 r,k=divmod(i,4);f=k*2+(r&1)
 return(0,3,6,9,9,6,3,0)[f]+(0,3,6,9,9,6,3,0)[r]
FV=[[0]*32 for _ in range(5)]
for i in range(32):
 FV[1][i]=100+pm(i);FV[2][i]=300+pk(i);FV[3][i]=-100-pm(mir(i));FV[4][i]=-300-pk(mir(i))
def jm(B,i,p,fo,pa,ca,cv,o):
 for m,l in J[p][i]:
  q=B[m]
  if fo[q]and not B[l]:
   B[m]=0;B[i]=0;B[l]=p;pa.append(l);ca.append(m);cv+=V[q]
   if p==1 and l>27 or p==3 and l<4:o.append((cv*8+len(ca)+150,tuple(pa),tuple(ca)))
   else:
    n=len(o);jm(B,l,p,fo,pa,ca,cv,o)
    if len(o)==n:o.append((cv*8+len(ca),tuple(pa),tuple(ca)))
   pa.pop();ca.pop();B[i]=p;B[m]=q;B[l]=0
def gen(B,s):
 fo=FO[s];ow=(1,2)if s==0 else(3,4);mn=[(i,B[i])for i in range(32)if B[i]in ow];o=[]
 for i,p in mn:jm(B,i,p,fo,[i],[],0,o)
 if o:return o
 r=[];sg=1 if s==0 else-1
 for i,p in mn:
  bs=FV[p][i]
  for j in S[p][i]:
   if not B[j]:
    q=p;b=0
    if p==1 and j>27:q=2;b=150
    elif p==3 and j<4:q=4;b=150
    r.append(((FV[q][j]-bs)*sg+b,(i,j),()))
 return r
def ap(B,pa,ca):
 p=B[pa[0]];a,z=pa[0],pa[-1];tk=[(c,B[c])for c in ca]
 for c in ca:B[c]=0
 B[a]=0;cw=0;q=p
 if p==1 and z>27:q=2;cw=1
 elif p==3 and z<4:q=4;cw=1
 B[z]=q;d=FV[q][z]-FV[p][a]
 for x,y in tk:d-=FV[y][x]
 return tk,cw,d
def un(B,pa,tk,cw):
 p=B[pa[-1]];B[pa[-1]]=0
 if cw:p=1 if p==2 else 3
 B[pa[0]]=p
 for x,y in tk:B[x]=y
M=100000;I=10**9;nd=0;BG=12000;MD=10;TT={}
class X(Exception):pass
def ab(B,s,sc,dp,a,b,nc,pl):
 global nd;nd+=1
 if nd>BG:raise X
 if nc>=40:return 0
 k=None
 if dp>=3:
  k=(bytes(B),s,nc,dp);h=TT.get(k)
  if h is not None:return h
 ms=gen(B,s)
 if not ms:return-M+pl
 if dp<=0 and not ms[0][2]:return sc if s==0 else-sc
 if dp<0:dp=0
 bs=-I;a0=a;ms.sort(key=lambda m:-m[0])
 for _,pa,ca in ms:
  tk,cw,d=ap(B,pa,ca)
  v=-ab(B,1-s,sc+d,dp-1,-b,-a,0 if ca else nc+1,pl+1)
  un(B,pa,tk,cw)
  if v>bs:bs=v
  if v>a:a=v
  if a>=b:break
 if k is not None and a0<bs<b:TT[k]=bs
 return bs
def choose(B,s,nc):
 global nd
 B=B[:];ms=gen(B,s)
 if len(ms)==1:return ms[0][1]
 sc=sum(FV[p][i]for i,p in enumerate(B)if p)
 so=[(0,m)for m in ms];bp=ms[0][1]
 for dp in range(1,MD+1):
  nd=0
  try:
   cu=[];a=-I
   for _,mv in so:
    _,pa,ca=mv;tk,cw,d=ap(B,pa,ca)
    v=-ab(B,1-s,sc+d,dp-1,-I,-a,0 if ca else nc+1,1)
    un(B,pa,tk,cw);cu.append((v,mv))
    if v>a:a=v
   cu.sort(key=lambda t:-t[0]);so=cu;bp=cu[0][1][1]
  except X:break
 return bp
def nm(i):
 r,k=divmod(i,4);return F[k*2+(r&1)]+str(r+1)
EU=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def post(p,b):
 q=U.Request(EU+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q)as r:return json.load(r)
 except E.HTTPError as e:sys.exit("http "+str(e.code))
MP={".":0,"b":1,"B":2,"w":3,"W":4}
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();B=[MP[c]for c in t[0]];s=0 if t[1]=="b"else 1;nc=int(t[2])if len(t)>2 else 0
  mv="".join(nm(i)for i in choose(B,s,nc))
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
print("done",file=sys.stderr)
