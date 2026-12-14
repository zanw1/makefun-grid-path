T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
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
def bitset(g,W,s,goal,cap,h0,density=1):
 B=32 if W<=280 else 16
 live=pack(g,s&1);A1=pack(g,1-(s&1));odd=h0&1
 k=int(h0*0.6)if density>=0.20 else 0;k-=k%(2*B);T=1<<(goal//2)
 if k>=2*B:
  if (goal&1)==(s&1):live_r,inter=live,A1
  else:live_r,inter=A1,live
  orig_r=live_r;a=W//2+(goal&1);c=W-a;delta=1<<(goal//2);live_r&=~delta;d=0
  while d<k:
   off=(delta&-delta).bit_length()-1-B*W
   if off>0:livec=live_r>>off;A1c=inter>>off;Fc=delta>>off
   else:off=0;livec=live_r;A1c=inter;Fc=delta
   for j in range(B):
    U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
    if not Fc:break
   d+=2*B;delta=Fc<<off if off else Fc
   if not delta:
    visited=orig_r&~live_r
    if (goal&1)==(s&1):
     if not visited>>(s//2)&1:return-1
    elif not any(visited>>(p//2)&1 for p in(s-1,s+1,s-W,s+W)):return-1
    k=0;break
   live_r&=~delta
  else:T=delta
 else:k=0
 a=W//2+(s&1);c=W-a;delta=1<<(s//2);live&=~delta;d=0;lim=cap-k
 while d<=lim:
  off=(delta&-delta).bit_length()-1-B*W
  if off>0:livec=live>>off;A1c=A1>>off;Fc=delta>>off;Tc=T>>off
  else:off=0;livec=live;A1c=A1;Fc=delta;Tc=T
  for j in range(1,B+1):
   dd=d+2*j;U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
   if dd>=h0-k and(H if odd else Fc)&Tc:return dd-odd+k
   if not Fc:return-1
  d+=2*B;delta=Fc<<off if off else Fc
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
def solve_gen(data,lo,R,C,sr,sc,gr,gc,h0,density,cells):
 W=C+1;hi=lo+R*W
 if 0.20<=density<9:
  ans=iproj(lambda r:data[lo+r*W:lo+r*W+C],sr,sc,gr,gc)
  if ans is not None:return ans
  ans=iproj(lambda c:data[lo+c:hi:W],sc,sr,gc,gr)
  if ans is not None:return ans
 W2=W|1
 if W2==W:
  g=bytearray(W+R*W+W);g[W:W+R*W]=data[lo:hi].translate(T01);s=(sr+1)*W+sc;goal=(gr+1)*W+gc
 else:
  g=bytearray(b'\x00'*W2+data[lo:hi].replace(b'\n',b'\n\n').translate(T01)+b'\x00'*W2)
  s=(sr+1)*W2+sc;goal=(gr+1)*W2+gc
 if density<9:
  low=density<0.25
  if cells>=10000:
   ans=scan(g,W2,goal,s,1200 if density<0.08 else 320 if low else 60)
   if ans is not None:return ans
  if not low and cells>16384:
   ans=level(bytearray(g),W2,s,goal,48)
   if ans is not None:return ans
  ans=bitset(g,W2,s,goal,(2000 if low else 2500)+h0,h0,density)
  if ans is not None:return ans
 return level(g,W2,s,goal)
