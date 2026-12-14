def pack(g,par):
 x=0
 for j in range(8):x+=int.from_bytes(g[par+2*j::16],'little')<<j
 return x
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
 return-1
def scan(g,W,seed,other,budget):
 g=bytearray(g);st=[seed];find=g.find;rfind=g.rfind;pop=st.pop;ap=st.append
 while st:
  p=pop()
  if not g[p]:continue
  if not budget:return None
  budget-=1;lo=rfind(0,0,p)+1;hi=find(0,p)
  if lo<=other<hi:return None
  g[lo:hi]=bytes(hi-lo)
  a,b=lo-W,hi-W
  while(i:=find(1,a,b))>=0:ap(i);a=find(0,i)+1
  a,b=lo+W,hi+W
  while(i:=find(1,a,b))>=0:ap(i);a=find(0,i)+1
 return-1
def bitset(g,W,s,goal,cap,h0):
 B=32 if W<=280 else 16
 live=pack(g,s&1);A1=pack(g,1-(s&1))
 a=W//2+(s&1);c=W-a;delta=1<<(s//2);live&=~delta;gidx=goal//2;odd=h0&1;d=0
 while d<=cap:
  off=(delta&-delta).bit_length()-1-B*W
  if off>0:livec=live>>off;A1c=A1>>off;Fc=delta>>off;gbit=1<<(gidx-off)if gidx>=off else 0
  else:off=0;livec=live;A1c=A1;Fc=delta;gbit=1<<gidx
  for j in range(1,B+1):
   dd=d+2*j;U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
   if dd>=h0 and(H if odd else Fc)&gbit:return dd-odd
  d+=2*B;delta=Fc<<off if off else Fc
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
