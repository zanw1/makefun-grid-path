T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
def pack(g,par):
 x=0
 for j in range(8):x+=int.from_bytes(g[par+2*j::16],'little')<<j
 return x
def bitset(g,W,s,goal,cap,h0,density):
 B=12 if W<=280 else 16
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
  for j in range(1,B+1):
   dd=d+2*j;U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
   if dd>=need and(H if odd else Fc)&Tc:return dd-odd+k
   if not Fc:return-1
  d+=2*B;delta=Fc<<off if off else Fc
  live^=delta
def solve_gen(data,lo,R,C,sr,sc,gr,gc,h0,density,cells,load):
 W=C+1;hi=lo+R*W
 if 0.2<=density<9:
  row_ok=sr!=gr and b'#'not in data[lo+sr*W:lo+sr*W+C].strip(b'#')
  col_ok=sc!=gc and b'#'not in data[lo+sc:hi:W].strip(b'#')
  if row_ok or col_ok:
   iproj=load('proj.py')['iproj']
   if row_ok:
    ans=iproj(lambda r:data[lo+r*W:lo+r*W+C],sr,sc,gr,gc)
    if ans is not None:return ans
   if col_ok:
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
   ans=load('aux.py')['scan'](g,W2,goal,s,600 if density<0.08 else 160 if low else 24)
   if ans is not None:return ans
  if not low and cells>16384:
   ans=load('aux.py')['level'](bytearray(g),W2,s,goal,48)
   if ans is not None:return ans
  ans=bitset(g,W2,s,goal,(2000 if low else 2500)+h0,h0,density)
  if ans is not None:return ans
 return load('aux.py')['level'](g,W2,s,goal,-1)
