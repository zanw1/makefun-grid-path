OFFC={}
LEAF=bytes(1 if m&16 and(m&15).bit_count()>=2 else 0 for m in range(32))*8
TAB=[bytes(sum(1<<i for b2,i in pairs if m&b2)if m&16 and m&rev else 0 for m in range(32))+bytes(224)for rev,pairs in((2,((1,0),(4,1),(8,2))),(1,((2,7),(4,5),(8,6))),(8,((1,1),(2,5),(4,3))),(4,((1,2),(2,6),(8,4))))]
def off2(w):
 OFF2=OFFC.get(w)
 if OFF2 is None:
  dests=[-w,-(w+1)//2,-(w-1)//2,-1,1,(w-1)//2,(w+1)//2,w]
  OFF2=[()]
  for m in range(1,256):
   lsb=m&-m;OFF2.append(OFF2[m^lsb]+(dests[lsb.bit_length()-1],))
  OFFC[w]=OFF2
 return OFF2
def sub_bfs(Ni,Wi,Si,north,w,s,goal,tree=0):
 P=goal&1;gi=goal//2
 state=(Ni|Ni>>(8*w-1)|Wi<<2|Wi>>5|Si<<4).to_bytes(len(north),'little')
 state_c=state[1-P::2];seen_c=bytearray(state[P::2].translate(LEAF));seen_c[gi]=1
 seen_c+=bytes(w+2);M2=0;pad=bytes(w);sc=pad+state_c+pad;n=len(state_c)
 for table,o1 in zip(TAB,(-w,w,-1,1)):
  dl=w+P+(o1-1)//2
  M2|=int.from_bytes(sc[dl:dl+n].translate(table),'little')
 M2=M2.to_bytes(len(seen_c),'little');seen_c=list(seen_c)
 if(s&1)==P:
  seen_c[s//2]=0;f=[s//2];d=0
 else:
  f=[];d=1
  for b,o in((1,-w),(2,w),(4,-1),(8,1)):
   if state[s]&b:
    n=s+o
    if n==goal:return 2
    if seen_c[n//2]:seen_c[n//2]=0;f.append(n//2)
 seen=seen_c;m2=M2;off=off2(w)
 if tree:
  stack=[(p,d) for p in f]
  while stack:
   p,d=stack.pop()
   while True:
    if p==gi:return 2*d
    d+=2;nxt=-1
    for o in off[m2[p]]:
     n=p+o
     if seen[n]:
      seen[n]=0
      if nxt<0:nxt=n
      else:stack.append((n,d))
    if nxt<0:break
    p=nxt
  return-1
 nxt=[];ap=nxt.append;aq=f.append
 while f:
  d+=2
  for p in f:
   for o in off[m2[p]]:
    n=p+o
    if seen[n]:seen[n]=0;ap(n)
  if not seen[gi]:return 2*d
  f,nxt=nxt,f;nxt.clear();ap,aq=aq,ap
 return-1
