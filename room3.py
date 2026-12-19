OFFC={}
LEAF=bytes(1 if m&16 and(m&15).bit_count()>=2 else 0 for m in range(32))*8
TAB=[bytes(sum(1<<i for b2,i in pairs if m&b2)if m&16 and m&rev else 0 for m in range(32))+bytes(224)for rev,pairs in((2,((1,0),(4,1),(8,2))),(1,((2,7),(4,5),(8,6))),(8,((1,1),(2,5),(4,3))),(4,((1,2),(2,6),(8,4))))]
def off2(w,sr=1,sc=1):
 OFF2=OFFC.get((w,sr,sc))
 if OFF2 is None:
  dests=[-w,-(w+1)//2,-(w-1)//2,-1,1,(w-1)//2,(w+1)//2,w]
  dirs=[(-2,0),(-1,-1),(-1,1),(0,-1),(0,1),(1,-1),(1,1),(2,0)]
  order=sorted(range(8),key=lambda b:(dirs[b][0]*sr+dirs[b][1]*sc,b),reverse=True)
  OFF2=[tuple(dests[b] for b in order if m>>b&1)for m in range(256)]
  OFFC[(w,sr,sc)]=OFF2
 return OFF2
def sub_bfs(Ni,Wi,Si,north,w,s,goal,tree=0):
 if goal<s:s,goal=goal,s
 P=goal&1;gi=goal//2
 state=(Ni|Ni>>(8*w-1)|Wi<<2|Wi>>5|Si<<4).to_bytes(len(north),'little')
 state_c=state[1-P::2];seen_c=bytearray(state[P::2].translate(LEAF));seen_c[gi]=1
 seen_c+=bytes(w+2);n=len(state_c)
 M2=int.from_bytes(state_c.translate(TAB[0]),'little')<<(8*((w+1)//2-P))
 M2|=int.from_bytes(state_c.translate(TAB[1]),'little')>>(8*(P+(w-1)//2))
 t=int.from_bytes(state_c.translate(TAB[2]),'little');M2|=t<<8 if P==0 else t
 t=int.from_bytes(state_c.translate(TAB[3]),'little');M2|=t>>8 if P else t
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
 seen=seen_c;m2=M2;off=off2(w,(goal//w>s//w)-(goal//w<s//w),(goal%w>s%w)-(goal%w<s%w))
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
 while f:
  d+=2;nxt=[]
  for p in f:
   for o in off[m2[p]]:
    n=p+o
    if seen[n]:seen[n]=0;nxt.append(n)
  if not seen[gi]:return 2*d
  f=nxt
 return-1
