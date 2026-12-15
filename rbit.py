def bits(g):
 x=y=0
 for j in range(8):
  x+=int.from_bytes(g[2*j::16],'little')<<j
  y+=int.from_bytes(g[1+2*j::16],'little')<<j
 return x,y
def rbit(north,west,s,goal,w,h0):
 k=w//2;L,Rm=bits(west);U,D=bits(north);D>>=k
 F=H=1<<(s//2);odd=goal&1;gbit=1<<(goal//2);prev=None
 for d in range(2-(s&1),1602,2):
  if d>1:H=(F&L)>>1|F&Rm|(F&U)>>(k+1)|(F&D)<<k
  F=(H<<1)&L|H&Rm|(H<<(k+1))&U|(H>>k)&D
  if 2*d>=h0 and(H if odd else F)&gbit:return 2*(d-odd)
  if not d&30:
   if F==prev:return-1
   prev=F
 return None
