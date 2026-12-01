import http.client as H,json as J,os
U=os.environ["MAKEFUN_ENV_URL"]
a,b=U[7:].split(":")
c=H.HTTPConnection(a,int(b))
S=[-1]*128;Y=S[:]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=1-d//2*2;b=-1+d%2*2
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:Y[q*4+d]=x*4+(y>>1)
M=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
G=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
B=W=K=0;D=0;Q=0;N=[0];T={};Z=[];HS={};L=14000
def p(a,b):
 c.request("POST",a,J.dumps(b))
 r=c.getresponse();d=r.read()
 if r.status>=400:raise Exception
 return J.loads(d)
def j(s,q,g,a,b,o,t,k,v,w):
 n=0
 for d in range(a,b+1):
  l=Y[q*4+d]
  if l<0 or o>>l&1:continue
  m=S[q*4+d]
  if not t>>m&1:continue
  n=1;x=k|1<<m
  if not g and l>>2==7-7*D:v.append(s|l<<5|1024);w.append(x)
  else:j(s,l,g,a,b,o&~(1<<m),t&~(1<<m),x,v,w)
 if not n and k:v.append(s|q<<5);w.append(k)
def gn():
 u=B if D==0 else W;t=B^W^u;o=u|t;v=[];w=[];x=u
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;g=K>>q&1;a=0 if g or D==0 else 2;b=3 if g or D==1 else 1
  j(q,q,g,a,b,o^l,t,0,v,w)
 if v:return v,w
 u=B if D==0 else W;o=B|W;x=u
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;g=K>>q&1;a=0 if g or D==0 else 2;b=3 if g or D==1 else 1
  for d in range(a,b+1):
   t=S[q*4+d]
   if t>=0 and not o>>t&1:v.append(q|t<<5|(1024 if not g and t>>2==7-7*D else 0));w.append(0)
 return v,w
def mk(v,w):
 global B,W,K,D,Q
 f=v&31;t=v>>5&31;e=v>>10&1;g=K>>f&1
 if D==0:B^=1<<f|1<<t;W&=~w
 else:W^=1<<f|1<<t;B&=~w
 k=w&K;K&=~w
 if g:K^=1<<f|1<<t
 if e:K|=1<<t
 Z.append((v,w,k,Q));Q=0 if w else Q+1;D^=1
def un():
 global B,W,K,D,Q
 v,w,k,q=Z.pop();D^=1;f=v&31;t=v>>5&31;e=v>>10&1
 if D==0:B^=1<<f|1<<t;W|=w
 else:W^=1<<f|1<<t;B|=w
 K|=k;g=K>>t&1 and not e
 if g:K^=1<<f|1<<t
 if e:K&=~(1<<t)
 Q=q
def ev():
 s=mt=n=0
 for z,g in((B,1),(W,-1)):
  while z:
   l=z&-z;q=l.bit_length()-1;z^=l;n+=1
   t=q if g>0 else 31-q
   if K>>q&1:s+=g*(175+G[t]);mt+=g*175
   else:s+=g*(100+M[t]);mt+=g*100
 return s+mt*(24-n)//96
def od(v,w,b,p):
 return sorted(range(len(v)),key=lambda i:(v[i]!=b,-w[i].bit_count(),-(v[i]>>10&1),-HS.get(v[i],0)))
def qs(a,b,pl):
 N[0]+=1
 if N[0]>L:raise StopIteration
 v,w=gn()
 if not v:return -99999+pl
 s=ev() if D==0 else -ev()
 if not w[0]:return s
 if s>=b:return s
 if s>a:a=s
 for i in range(len(v)):
  mk(v[i],w[i]);s=-qs(-b,-a,pl+1);un()
  if s>a:
   a=s
   if a>=b:break
 return a
def sr(d,a,b,pl):
 N[0]+=1
 if N[0]>L:raise StopIteration
 if Q>=40:return 0
 if d<=0:return qs(a,b,pl)
 h=B|W<<32|K<<64|D<<96;e=T.get(h);m=0
 if e:
  m=e[3]
  if e[0]>=d and(e[2]==1 or(e[2]==2 and e[1]>=b)or(e[2]==3 and e[1]<=a)):return e[1]
 v,w=gn()
 if not v:return -99999+pl
 bs=-100000;bm=0;al=a
 for z,i in enumerate(od(v,w,m,pl)):
  mk(v[i],w[i])
  if z==0:s=-sr(d-1,-b,-al,pl+1)
  else:
   s=-sr(d-1,-al-1,-al,pl+1)
   if al<s<b:s=-sr(d-1,-b,-al,pl+1)
  un()
  if s>bs:bs=s;bm=v[i]
  if bs>al:al=bs
  if al>=b:HS[v[i]]=HS.get(v[i],0)+d*d;break
 if len(T)>300000:T.clear()
 T[h]=(d,bs,2 if bs>=b else 3 if bs<=a else 1,bm)
 return bs
def pp(o):
 global B,W,K,D,Q
 B=W=K=0
 for i,ch in enumerate(o[:32]):
  z=1<<i
  if ch in'bB':B|=z
  elif ch in'wW':W|=z
  if ch.isupper():K|=z
 D=o[33]!='b';Q=int(o[35:])
def ch(g):
 pp(g["position"]);l=g["legal_moves"];m={}
 for v in l:
  q=[(int(v[i+1])-1)*4+(ord(v[i])-97>>1) for i in range(0,len(v),2)];k=0
  for a,b in zip(q,q[1:]):
   if abs((a>>2)-(b>>2))==2:
    r=((a>>2)+(b>>2))//2;f=((a&3)*2+(a>>2&1)+(b&3)*2+(b>>2&1))//2;k|=1<<r*4+(f>>1)
  m[q[0]|q[-1]<<5|k<<10]=v
 v,w=gn()
 if len(v)==1:return m[v[0]&1023|w[0]<<10]
 N[0]=0;bs=v[0];bc=w[0]
 for d in range(12):
  try:
   bb=-100000
   for i in od(v,w,bs,0):
    mk(v[i],w[i]);s=-sr(d,-99999,99999,1);un()
    if s>bb:bb=s;bs=v[i];bc=w[i]
  except StopIteration:break
 return m[bs&1023|bc<<10]
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=p("/move",{"game":g["game"],"move":ch(g)})
  except Exception:g=p("/move",{"game":g["game"],"move":g["legal_moves"][0]})
