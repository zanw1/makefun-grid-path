T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
OFFC={}
LEAF=bytes(1 if m&16 and(m&15).bit_count()>=2 else 0 for m in range(256))
TAB=[bytes(sum(1<<i for b2,i in pairs if m&b2)if m&16 and m&rev else 0 for m in range(32))+bytes(224)for rev,pairs in((2,((1,0),(4,1),(8,2))),(1,((2,7),(4,5),(8,6))),(8,((1,1),(2,5),(4,3))),(4,((1,2),(2,6),(8,4))))]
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
 s=sr//2*w+sc//2;goal=gr//2*w+gc//2
 if h0>=80:
  rooms=seen.count(1)
  if rooms==rw*len(rows)and north.count(1)+west.count(1)>rooms+rooms//64 and not any(west[::w])and not any(north[:w]):
   k=w//2;L,Rm=bits(west);U,D=bits(north);D>>=k
   F=H=1<<(s//2);odd=goal&1;gbit=1<<(goal//2);prev=None
   for d in range(2-(s&1),1602,2):
    if d>1:H=(F&L)>>1|F&Rm|(F&U)>>(k+1)|(F&D)<<k
    F=(H<<1)&L|H&Rm|(H<<(k+1))&U|(H>>k)&D
    if 2*d>=h0 and(H if odd else F)&gbit:return 2*(d-odd)
    if not d&30:
     if F==prev:return-1
     prev=F
 dests=[-w,-(w+1)//2,-(w-1)//2,-1,1,(w-1)//2,(w+1)//2,w]
 N=len(north);Ni=int.from_bytes(north,'little');Wi=int.from_bytes(west,'little')
 state=(Ni|Ni>>(8*w-1)|Wi<<2|Wi>>5|int.from_bytes(seen,'little')<<4).to_bytes(N,'little')
 P=goal&1;state_c=state[1-P::2];seen_c=bytearray(state[P::2].translate(LEAF));seen_c[goal//2]=1;seen_c+=bytes(w+2)
 M2=0
 for table,o1 in zip(TAB,(-w,w,-1,1)):
  dl=P+(o1-1)//2
  if dl>0:shifted=state_c[dl:]+bytes(dl)
  elif dl<0:shifted=bytes(-dl)+state_c[:dl]
  else:shifted=state_c
  M2|=int.from_bytes(shifted.translate(table),'little')
 M2=M2.to_bytes(len(seen_c),'little')
 OFF2=OFFC.get(w)
 if OFF2 is None:
  OFF2=[()]
  for m in range(1,256):
   lsb=m&-m;OFF2.append(OFF2[m^lsb]+(dests[lsb.bit_length()-1],))
  OFFC[w]=OFF2
 gi=goal//2
 if(s&1)==P:
  seen_c[s//2]=0;f=[s//2];d=0
 else:
  f=[];d=1
  for b,o in((1,-w),(2,w),(4,-1),(8,1)):
   if state[s]&b:
    n=s+o
    if n==goal:return 2
    if seen_c[n//2]:seen_c[n//2]=0;f.append(n//2)
 nxt=[]
 while f:
  d+=2;ap=nxt.append
  for p in f:
   for o in OFF2[M2[p]]:
    n=p+o
    if seen_c[n]:
     if n==gi:return 2*d
     seen_c[n]=0;ap(n)
  f,nxt=nxt,f;nxt.clear()
 return-1
