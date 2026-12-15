T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
OFFC={}
LEAF=bytes(1 if m&16 and(m&15).bit_count()>=2 else 0 for m in range(32))*8
TAB=[bytes(sum(1<<i for b2,i in pairs if m&b2)if m&16 and m&rev else 0 for m in range(32))+bytes(224)for rev,pairs in((2,((1,0),(4,1),(8,2))),(1,((2,7),(4,5),(8,6))),(8,((1,1),(2,5),(4,3))),(4,((1,2),(2,6),(8,4))))]
def room(data,lo,R,C,sr,sc,gr,gc,h0,load):
 W=C+1;r0=sr&1;c0=sc&1;rw=(W-c0)//2;w=(rw+1)|1;sep=b'#'*(w-rw)
 g=bytes(W)+data[lo:lo+R*W];rows=range((r0+1)*W+c0,(R+1)*W,2*W)
 def plane(k):return sep.join(g[p+k:p+k+2*rw:2]for p in rows).translate(T01)+bytes(w+1)
 north=plane(-W);west=plane(-1);seen=plane(0)
 s=sr//2*w+sc//2;goal=gr//2*w+gc//2
 Ni=int.from_bytes(north,'little');Wi=int.from_bytes(west,'little');Si=int.from_bytes(seen,'little')
 if h0>=80:
  rooms=Si.bit_count()
  if rooms==rw*len(rows)and Ni.bit_count()+Wi.bit_count()>rooms+rooms//64 and not any(west[::w])and not any(north[:w]):
   ans=load('rbit.py')['rbit'](north,west,s,goal,w,h0)
   if ans is not None:return ans
 dests=[-w,-(w+1)//2,-(w-1)//2,-1,1,(w-1)//2,(w+1)//2,w]
 N=len(north)
 state=(Ni|Ni>>(8*w-1)|Wi<<2|Wi>>5|Si<<4).to_bytes(N,'little')
 P=goal&1;state_c=state[1-P::2];seen_c=bytearray(state[P::2].translate(LEAF));seen_c[goal//2]=1;seen_c+=bytes(w+2)
 M2=0
 for table,o1 in zip(TAB,(-w,w,-1,1)):
  dl=P+(o1-1)//2
  if dl>0:shifted=state_c[dl:]+bytes(dl)
  elif dl<0:shifted=bytes(-dl)+state_c[:dl]
  else:shifted=state_c
  M2|=int.from_bytes(shifted.translate(table),'little')
 M2=M2.to_bytes(len(seen_c),'little');seen_c=list(seen_c)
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
 nxt=[];seen=seen_c;m2=M2;off=OFF2
 while f:
  d+=2
  for p in f:
   for o in off[m2[p]]:
    n=p+o
    if seen[n]:seen[n]=0;nxt.append(n)
  if not seen[gi]:return 2*d
  f,nxt=nxt,f;nxt.clear()
 return-1
