import os,json,urllib.request as u
EP=os.environ['MAKEFUN_ENV_URL']
KV=250
RC=[(r,2*c+(r&1))for r in range(8)for c in range(4)]
def _s(a,b):return 4*a+(b-(a&1))//2
NB=[[(_s(r+d,f+e),d)for d in(-1,1)for e in(-1,1)if 0<=r+d<8 and 0<=f+e<8]for r,f in RC]
JP=[[(_s(r+d,f+e),_s(r+2*d,f+2*e),d)for d in(-1,1)for e in(-1,1)if 0<=r+2*d<8 and 0<=f+2*e<8]for r,f in RC]
MD=[[-1]*32 for _ in range(32)]
for _i,_js in enumerate(JP):
 for _t,_l,_d in _js:MD[_i][_l]=_t
FL=[_s(7-r,7-f)for r,f in RC]
PP=[4*r+(3 if 2<=f<=5 else 0)+(6 if r==0 else 0)for r,f in RC]
QP=[6 if 2<=r<=5 and 2<=f<=5 else 2 if 1<=r<=6 and 1<=f<=6 else 0 for r,f in RC]
PC={'.':0,'b':1,'B':2,'w':3,'W':4}
sq=lambda i:chr(97+2*(i%4)+(i//4&1))+str(i//4+1)
def rq(p,d):
 q=u.Request(EP+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 try:
  with u.urlopen(q,timeout=9) as r:return json.load(r)
 except Exception:return {}
def ev(b):
 n=sum(1 for p in b if p);k=140+(24-n)*9
 s=m=0
 for i,p in enumerate(b):
  if not p:continue
  t=PP[i] if p==1 else QP[i] if p==2 else PP[FL[i]] if p==3 else QP[FL[i]]
  v=100 if p&1 else k
  if p<3:s+=v+t;m+=v
  else:s-=v+t;m-=v
 return s+m*(24-n)//100
def wv(b,m,t):
 v=9999 if m==t else 0
 for a,z in zip(m,m[1:]):
  o=MD[a][z]
  if o>=0:v+=100 if b[o]&1 else KV
 p=b[m[0]];l=m[-1]
 pr=p&1 and l//4==(7 if p<3 else 0)
 if pr:v+=40
 elif MD[m[0]][m[1]]<0:
  if p==1:v+=PP[l]-PP[m[0]]
  elif p==3:v+=PP[FL[l]]-PP[FL[m[0]]]
  elif p==2:v+=QP[l]-QP[m[0]]
  else:v+=QP[FL[l]]-QP[FL[m[0]]]
 return v
def ap(b,m):
 p=b[m[0]];b[m[0]]=0
 for k in range(len(m)-1):
  o=MD[m[k]][m[k+1]]
  if o>=0:b[o]=0
 l=m[-1]
 if p&1 and l//4==(7 if p<3 else 0):p+=1
 b[l]=p
def cp(b,s,i,q,o):
 p=b[i]
 for v,l,d in JP[i]:
  if p&1 and d!=s:continue
  w=b[v]
  if w and (w<3)!=(s>0) and not b[l]:
   b[i]=0;b[v]=0;b[l]=p
   if p&1 and l//4==(7 if s>0 else 0):o.append(q+[l])
   else:
    n=len(o);cp(b,s,l,q+[l],o)
    if len(o)==n:o.append(q+[l])
   b[i]=p;b[v]=w;b[l]=0
def gn(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s>0):cp(b,s,i,[i],o)
 if o:return o,1
 for i,p in enumerate(b):
  if p and (p<3)==(s>0):
   for t,d in NB[i]:
    if b[t]:continue
    if p&1 and d!=s:continue
    o.append([i,t])
 return o,0
class TO(Exception):pass
ND=0;CAP=10000;TT={}
def sr(b,s,d,p,a,e,q):
 global ND;ND+=1
 if ND>CAP:raise TO
 k=(bytes(b),s,q);w=TT.get(k)
 if w and w[0]>=d:
  f=w[2];v0=w[1]
  if f==0 or f==1 and v0>=e or f==2 and v0<=a:return v0
 mv,c=gn(b,s)
 if not mv:return -9999+p
 if d<=0 and not c:return s*ev(b)
 if len(mv)>1:mv.sort(key=lambda m:-wv(b,m,w[3] if w else None))
 o=a;v=-10**9;bm=mv[0]
 for j,m in enumerate(mv):
  z=b[:];ap(z,m)
  qc=0 if MD[m[0]][m[1]]>=0 else q+1
  if qc>39:sc=0
  elif j==0:sc=-sr(z,-s,d-1,p+1,-e,-a,qc)
  else:
   sc=-sr(z,-s,d-1,p+1,-a-1,-a,qc)
   if a<sc<e:sc=-sr(z,-s,d-1,p+1,-e,-a,qc)
  if sc>v:v=sc;bm=m
  if v>a:a=v
  if a>=e:break
 if len(TT)>200000:TT.clear()
 if abs(v)<9000:TT[k]=(d,v,0 if v>o and v<e else 1 if v>=e else 2,bm)
 return v
def rt(b,s,mv,q):
 if len(mv)==1:return mv[0]
 global ND;ND=0
 g=mv[0]
 for d in range(2,11):
  try:
   mv.sort(key=lambda m:-wv(b,m,g))
   v=-10**9;h=g
   for j,m in enumerate(mv):
    z=b[:];ap(z,m)
    qc=0 if MD[m[0]][m[1]]>=0 else q+1
    if qc>39:sc=0
    elif j==0:sc=-sr(z,-s,d-1,1,-10**9,10**9,qc)
    else:
     sc=-sr(z,-s,d-1,1,-v-1,-v,qc)
     if v<sc:sc=-sr(z,-s,d-1,1,-10**9,10**9,qc)
    if sc>v:v=sc;h=m
   g=h
  except TO:break
 return g
def mn():
 st=rq('/game',{});bad=set();gid=0
 while st.get('status')!='done':
  if st.get('status')!='your_move':st=rq('/game',{});continue
  if st['game']!=gid:gid=st['game'];bad=set()
  t=st['position'];b=[PC[x] for x in t[:32]];s=1 if t[33]=='b' else -1;q0=int(t[35:]or'0')
  L=[m for m in st.get('legal_moves')or[] if m not in bad]
  if not L:rq('/resign',{'game':gid});st=rq('/game',{});continue
  mv,c=gn(b,s)
  ch=''.join(map(sq,mv[0])) if len(mv)==1 else ''.join(map(sq,rt(b,s,mv,q0)))
  if ch not in L:ch=L[0]
  r=rq('/move',{'game':gid,'move':ch})
  if r:st=r
  else:bad.add(ch);st=rq('/game',{})
if __name__=='__main__':mn()
