T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
def pack(g,par):
 f=int.from_bytes
 return f(g[par::16],'little')+(f(g[par+2::16],'little')<<1)+(f(g[par+4::16],'little')<<2)+(f(g[par+6::16],'little')<<3)+(f(g[par+8::16],'little')<<4)+(f(g[par+10::16],'little')<<5)+(f(g[par+12::16],'little')<<6)+(f(g[par+14::16],'little')<<7)
def bitset(g,W,s,goal,cap,h0,density):
 B=16 if density>=0.43 else 12
 live=pack(g,s&1);A1=pack(g,1-(s&1));odd=h0&1
 k=int(h0*0.6)if density>=0.20 else 0;k-=k%(2*B);T=1<<(goal//2)
 if k>=2*B:
  if (goal&1)==(s&1):live_r,inter=live,A1
  else:live_r,inter=A1,live
  a=W//2+(goal&1);c=W-a;delta=1<<(goal//2);live_r^=delta;d=0
  while d<k:
   off=(delta&-delta).bit_length()-1-B*W
   if off>0:livec=live_r>>off;A1c=inter>>off;Fc=delta>>off
   else:off=0;livec=live_r;A1c=inter;Fc=delta
   for j in range(B):
    U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
    if not Fc:break
   d+=2*B;delta=Fc<<off if off else Fc
   if not delta:return-1
   live_r^=delta
  else:T=delta
 else:k=0
 a=W//2+(s&1);c=W-a;delta=1<<(s//2);live^=delta;d=0;lim=cap-k;need=h0-k
 while d<=lim:
  off=(delta&-delta).bit_length()-1-B*W
  if off>0:livec=live>>off;A1c=A1>>off;Fc=delta>>off;Tc=T>>off if d+2*B>=need else 0
  else:off=0;livec=live;A1c=A1;Fc=delta;Tc=T
  dd=d
  for j in range(B):
   dd+=2;U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
   if dd>=need and(H if odd else Fc)&Tc:return dd-odd+k
   if not Fc:return-1
  d+=2*B;delta=Fc<<off if off else Fc
  live^=delta
def solve_gen(data,lo,R,C,sr,sc,gr,gc,h0,density,cells,load):
 W=C+1;hi=lo+R*W;W2=W|1
 if W2==W:
  g=bytearray(W+R*W+W);g[W:W+R*W]=data[lo:hi].translate(T01)
 else:
  g=bytearray(data[lo:hi].replace(b'\n',b'\n\n').translate(T01));g[:0]=bytes(W2);g+=bytes(W2)
 s=(sr+1)*W2+sc;goal=(gr+1)*W2+gc
 if density<9:
  low=density<0.25
  if cells>=10000:
   if density<0.43:
    ans=load('aux.py')['scan'](g,W2,goal,s,600 if density<0.08 else 160 if low else 24)
    if ans is not None:return ans
   if C>=8*R and h0>=128:
    g,W2=load('trans.py')['trans'](g,W2,R,C);s=(sc+1)*W2+sr;goal=(gc+1)*W2+gr
  if not low and cells>16384:
   if density<0.43:
    ans=load('aux.py')['level'](bytearray(g),W2,s,goal,12 if density>=0.30 or cells<=65536 else 48)
    if ans is not None:return ans
   if goal>s and cells>=90000 and density<0.43:
    ans=load('aux.py')['level'](bytearray(g),W2,goal,s,48)
    if ans is not None:return ans
  if goal>s:s,goal=goal,s
  ans=bitset(g,W2,s,goal,(2000 if low else 2500)+h0,h0,density)
  if ans is not None:return ans
 return load('aux.py')['level'](g,W2,s,goal,-1)
