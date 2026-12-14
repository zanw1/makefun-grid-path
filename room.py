T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
OFFC={}
def bits(g):
 x=y=0
 for j in range(8):
  x+=int.from_bytes(g[2*j::16],'little')<<j
  y+=int.from_bytes(g[1+2*j::16],'little')<<j
 return x,y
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
 dests=[-2*w,-w-1,-w+1,-2,2,w-1,w+1,2*w];didx={x:i for i,x in enumerate(dests)}
 N=len(mask);state=(int.from_bytes(mask,'little')+16*int.from_bytes(bytes(seen),'little')).to_bytes(N,'little')
 M2=0
 for b1,o1 in((1,-w),(2,w),(4,-1),(8,1)):
  rev=(0,2,1,0,8,0,0,0,4)[b1]
  table=bytes(sum(1<<didx[o1+o2]for b2,o2 in((1,-w),(2,w),(4,-1),(8,1))if m&b2 and o1+o2)if m&16 and m&rev else 0 for m in range(32))+bytes(224)
  if o1>0:shifted=state[o1:]+bytes(o1)
  else:shifted=bytes(-o1)+state[:o1]
  M2|=int.from_bytes(shifted.translate(table),'little')
 M2=M2.to_bytes(N,'little')
 OFF2=OFFC.get(w)
 if OFF2 is None:
  OFF2=[()]
  for m in range(1,256):
   lsb=m&-m;OFF2.append(OFF2[m^lsb]+(dests[lsb.bit_length()-1],))
  OFFC[w]=OFF2
 if(s&1)==(goal&1):
  seen[s]=0;f=[s];d=0
 else:
  f=[];d=1
  for b,o in((1,-w),(2,w),(4,-1),(8,1)):
   if mask[s]&b:
    n=s+o
    if n==goal:return 2
    if seen[n]:seen[n]=0;f.append(n)
 while f:
  d+=2;nxt=[];ap=nxt.append
  for p in f:
   for o in OFF2[M2[p]]:
    n=p+o
    if seen[n]:
     if n==goal:return 2*d
     seen[n]=0;ap(n)
  f=nxt
 return-1
