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
  if d+2*B<need:
   for j in range(B):
    U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
    if not Fc:return-1
   d+=2*B;delta=Fc<<off if off else Fc;live^=delta;continue
  dd=d
  for j in range(B):
   dd+=2;U=Fc|Fc<<a;H=(U|U>>c)&A1c;U=H|H<<c;Fc=(U|U>>a)&livec
   if dd>=need and(H if odd else Fc)&Tc:return dd-odd+k
   if not Fc:return-1
  d+=2*B;delta=Fc<<off if off else Fc
  live^=delta
