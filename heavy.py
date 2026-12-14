# Heavy solvers loaded lazily by main.py: lattice room search,
# block-cropped checkerboard bitset, scanline, level BFS, iproj.
T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
T1A=bytes.maketrans(b'\x00\x01',b'01')
def bits(g,s=0):
 k=1+((len(g)-1-s)&1)
 return int(g[-k::-2].translate(T1A),2),int(g[k-3::-2].translate(T1A),2)
def level(g,W,s,goal,probe=-1):
 g[s]=0;f=[s];d=0
 while f:
  if d==probe and len(f)>=6:return None
  d+=1;nxt=[];ap=nxt.append
  for p in f:
   n=p-W
   if g[n]:g[n]=0;ap(n)
   n=p+W
   if g[n]:g[n]=0;ap(n)
   n=p-1
   if g[n]:g[n]=0;ap(n)
   n=p+1
   if g[n]:g[n]=0;ap(n)
  if not g[goal]:return d
  f=nxt
 return -1
def scan(g,W,seed,other,budget):
 g=bytearray(g);st=[seed]
 while st:
  p=st.pop()
  if not g[p]:continue
  if not budget:return None
  budget-=1;lo=g.rfind(0,0,p)+1;hi=g.find(0,p)
  if lo<=other<hi:return None
  g[lo:hi]=bytes(hi-lo)
  for off in(-W,W):
   a,b=lo+off,hi+off
   while(i:=g.find(1,a,b))>=0:st.append(i);a=g.find(0,i)+1
 return -1
def room(data,lo,R,C,sr,sc,gr,gc,h0):
 W=C+1;r0=sr&1;c0=sc&1;rw=(W-c0)//2;w=(rw+1)|1;sep=b'#'*(w-rw)
 g=bytes(W)+data[lo:lo+R*W];rows=range((r0+1)*W+c0,(R+1)*W,2*W)
 def plane(k):return sep.join(g[p+k:p+k+2*rw:2]for p in rows).translate(T01)+bytes(w+1)
 north=plane(-W);west=plane(-1);seen=bytearray(plane(0))
 s=sr//2*w+sc//2;goal=gr//2*w+gc//2;rooms=seen.count(1)
 if h0>=80 and rooms==rw*len(rows)and north.count(1)+west.count(1)>rooms+rooms//64 and not any(west[::w])and not any(north[:w]):
  k=w//2;L,Rm=bits(west);U,D=bits(north);D>>=k
  F=H=1<<(s//2);odd=goal&1;gbit=1<<(goal//2);prev=None
  for d in range(2-(s&1),1602,2):
   if d>1:H=(F&L)>>1|F&Rm|(F&U)>>(k+1)|(F&D)<<k
   F=(H<<1)&L|H&Rm|(H<<(k+1))&U|(H>>k)&D
   if 2*d>=h0 and(H if odd else F)&gbit:return 2*(d-odd)
   if not d&30:
    if F==prev:return-1
    prev=F
 south=north[w:]+bytes(w);east=west[1:]+b'\x00'
 mask=(int.from_bytes(north,'little')+2*int.from_bytes(south,'little')+4*int.from_bytes(west,'little')+8*int.from_bytes(east,'little')).to_bytes(len(north),'little')
 OFFS=[tuple(o for b,o in((1,-w),(2,w),(4,-1),(8,1))if m&b)for m in range(16)]
 seen[s]=0;f=[s];d=0
 while f:
  d+=1;nxt=[];ap=nxt.append
  for p in f:
   for o in OFFS[mask[p]]:
    n=p+o
    if seen[n]:seen[n]=0;ap(n)
  if not seen[goal]:return 2*d
  f=nxt
 return-1
def bitset(g,W,s,goal,cap,h0):
 k=1+((len(g)-1-s)&1);live=int(g[-k::-2].translate(T1A),2);A1=int(g[k-3::-2].translate(T1A),2)
 a=W//2+(s&1);c=W-a;delta=1<<(s//2);live&=~delta;gidx=goal//2;odd=h0&1;d=0
 while d<=cap:
  off=(delta&-delta).bit_length()-1-16*W
  if off>0:livec=live>>off;A1c=A1>>off;Fc=delta>>off;gbit=1<<(gidx-off)if gidx>=off else 0
  else:off=0;livec=live;A1c=A1;Fc=delta;gbit=1<<gidx
  for j in range(1,17):
   dd=d+2*j;U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
   if dd>=h0 and(H if odd else Fc)&gbit:return dd-odd
  d+=32;delta=Fc<<off if off else Fc
  if not delta:return-1
  live&=~delta
def iproj(get,r0,x0,r1,x1):
 if r0==r1:return None
 step=1 if r1>r0 else-1;x=x0;total=0;pf=pl=-1;r=r0
 while True:
  line=get(r)
  if r==r0 or r==r1:line=line.replace(b'S',b'.').replace(b'G',b'.')
  first=line.find(46);last=line.rfind(46)
  if last<0:return-1
  if line.find(35,first,last)>=0:return None
  if r!=r0:
   if last<pf or first>pl:return-1
   y=first if x<first else(last if x>last else x);total+=abs(y-x)+1;x=y
  pf,pl=first,last
  if r==r1:return total+abs(x1-x)
  r+=step
