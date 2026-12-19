def bits(g):
 f=int.from_bytes
 x=f(g[0::16],'little')+(f(g[2::16],'little')<<1)+(f(g[4::16],'little')<<2)+(f(g[6::16],'little')<<3)+(f(g[8::16],'little')<<4)+(f(g[10::16],'little')<<5)+(f(g[12::16],'little')<<6)+(f(g[14::16],'little')<<7)
 y=f(g[1::16],'little')+(f(g[3::16],'little')<<1)+(f(g[5::16],'little')<<2)+(f(g[7::16],'little')<<3)+(f(g[9::16],'little')<<4)+(f(g[11::16],'little')<<5)+(f(g[13::16],'little')<<6)+(f(g[15::16],'little')<<7)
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
