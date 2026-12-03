import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
S=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=1-d//2*2;b=d%2*2-1;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
J=[S[S[i]*4+i%4]if S[i]>=0 else-1 for i in range(128)]
P=[ord(c)-48 for c in"/848000/155247736::7;>>:?@@@000/"]
Q=[ord(c)-48 for c in"*03-063-06936<9339<63960-360-30*"]
C=(0xF0000000,15);TT={};KL=[0]*256;HI=[0]*2048;MV=[[]for _ in range(128)];CP=[[]for _ in range(128)];ST=[0,0]
def gj(a,q,k,f,l,o,t,T,c,M,D):
 n=0
 for d in range(f,l+1):
  y=J[q*4+d]
  if y<0 or o>>y&1:continue
  z=S[q*4+d]
  if not t>>z&1:continue
  n=1;v=T|1<<z
  if not k and c>>y&1:M.append(a|y<<5|1024);D.append(v)
  else:gj(a,y,k,f,l,o&~(1<<z),t&~(1<<z),v,c,M,D)
 if not n and T:M.append(a|q<<5);D.append(T)
def gn(B,W,K,s,p):
 M=MV[p];D=CP[p];del M[:];del D[:];v=B if s==0 else W;t=W if s==0 else B;o=B|W;c=C[s];f=0 if s==0 else 2;m=v
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1;gj(q,q,k,0 if k else f,3 if k else f+1,o&~b,t,0,c,M,D)
 if M:return len(M)
 m=v
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  for d in range(0 if k else f,4 if k else f+2):
   y=S[q*4+d]
   if y>=0 and not o>>y&1:M.append(q|y<<5|1024*(not k and c>>y&1));D.append(0)
 return len(M)
def ev(B,W,K,s):
 a=0;p=0;m=B
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  if K&b:a+=130;p+=Q[q]
  else:a+=100;p+=P[q]
 m=W
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  if K&b:a-=130;p-=Q[31-q]
  else:a-=100;p-=P[31-q]
 v=a+p+int(a*(24-(B|W).bit_count())/96)
 return v if s==0 else -v
def mk(B,W,K,s,m,c):
 f=m&31;t=m>>5&31;k=K>>f&1;n=K&~c
 if s==0:B=B&~(1<<f)|1<<t;W=W&~c
 else:W=W&~(1<<f)|1<<t;B=B&~c
 if k:n=n&~(1<<f)|1<<t
 elif m&1024:n|=1<<t
 return B,W,n
def od(p,n,tm,tc,s,K):
 M=MV[p];D=CP[p];Y=[]
 for i in range(n):
  m=M[i];c=D[i]
  if m==tm and c==tc:v=600
  elif c:v=500+c.bit_count()*4+(c&K).bit_count()
  elif m&1024:v=400
  elif m==KL[p*2]:v=300
  elif m==KL[p*2+1]:v=299
  else:v=min(HI[s*1024+(m&1023)],298)
  Y.append((v,m,c))
 return sorted(Y,reverse=True)
def sc(B,W,K,s,q,g,d,a,b,p):
 ST[0]+=1
 if ST[0]>=8000:ST[1]=1;return 0
 if q>=40:return 0
 n=gn(B,W,K,s,p)
 if n==0:return -100000+p
 if g>=400:return 0
 if p>=100 or d<=0 and not CP[p][0]:return ev(B,W,K,s)
 if d<0:d=0
 y=B|W<<32|K<<64|s<<96|q<<97;e=TT.get(y);tm=-1;tc=0
 if e:
  tm=e[3];tc=e[4]
  if e[1]>=d:
   v=e[0]
   if v>99900:v-=p
   elif v<-99900:v+=p
   if e[2]==1 or e[2]==2 and v>=b or e[2]==3 and v<=a:return v
 a0=a;w=-100001;bm=0;bc=0
 for _,m,c in od(p,n,tm,tc,s,K):
  X,Y,N=mk(B,W,K,s,m,c);v=-sc(X,Y,N,s^1,0 if c else q+1,g+1,d-1,-b,-a,p+1)
  if ST[1]:return 0
  if v>w:w=v;bm=m;bc=c
  if v>a:a=v
  if a>=b:
   if c==0 and not m&1024:KL[p*2+1]=KL[p*2];KL[p*2]=m;HI[s*1024+(m&1023)]+=d*d+1
   break
 TT[y]=(w+p if w>99900 else w-p if w<-99900 else w,d,3 if w<=a0 else 2 if w>=b else 1,bm,bc)
 return w
def rt(B,W,K,s,q,g,L):
 R=[]
 for x in L:
  h=[(int(x[i+1])-1)*4+((ord(x[i])-97)>>1)for i in range(0,len(x),2)];f=h[0];t=h[-1];c=0
  for a,b in zip(h,h[1:]):
   if abs(b-a)>6:c|=1<<((a+b+(a>>2&1)*2-1)//2)
  R.append((f|t<<5|1024*(not K>>f&1 and(s==0 and t>=28 or s==1 and t<4)),c,x))
 if len(R)==1:return R[0][2]
 ST[0]=0;ST[1]=0;O=R[:];b=O[0];D=0
 while D<30:
  D+=1;A=-100001;V=[]
  for m,c,x in O:
   X,Y,N=mk(B,W,K,s,m,c);v=-sc(X,Y,N,s^1,0 if c else q+1,g+1,D-1,-100001,-A,1)
   if ST[1]:break
   V.append((v,m,c,x))
   if v>A:A=v
  if ST[1]:break
  V.sort(reverse=True);O=[(m,c,x)for v,m,c,x in V];b=O[0]
  if V[0][0]>=99900:break
 return b[2]
def ps(o):
 t,y,q=o.split();B=W=K=0
 for i,c in enumerate(t):
  if c==".":continue
  if c in"bB":B|=1<<i
  else:W|=1<<i
  if c.isupper():K|=1<<i
 return B,W,K,0 if y=="b" else 1,int(q)
def po(a,b):
 r=u.Request(E+a,json.dumps(b).encode(),{"content-type":"application/json"})
 try:
  with u.urlopen(r)as z:return json.load(z)
 except:sys.exit(a)
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,s,q=ps(g["position"]);g=po("/move",{"game":g["game"],"move":rt(B,W,K,s,q,g["plies"],g["legal_moves"])})
