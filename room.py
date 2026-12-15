T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
OFFC={}
LEAF=bytes(1 if m&16 and(m&15).bit_count()>=2 else 0 for m in range(32))*8
TAB=[bytes(sum(1<<i for b2,i in pairs if m&b2)if m&16 and m&rev else 0 for m in range(32))+bytes(224)for rev,pairs in((2,((1,0),(4,1),(8,2))),(1,((2,7),(4,5),(8,6))),(8,((1,1),(2,5),(4,3))),(4,((1,2),(2,6),(8,4))))]
def room(data,lo,R,C,sr,sc,gr,gc,h0,load,rr,rc):
 W=C+1;r0=rr;c0=rc;rw=(W-c0)//2;w=(rw+1)|1;sep=b'#'*(w-rw)
 g=bytes(W)+data[lo:lo+R*W];rows=range((r0+1)*W+c0,(R+1)*W,2*W)
 def plane(k):return sep.join(g[p+k:p+k+2*rw:2]for p in rows).translate(T01)+bytes(w+1)
 north=plane(-W);west=plane(-1);seen=plane(0)
 Ni=int.from_bytes(north,'little');Wi=int.from_bytes(west,'little');Si=int.from_bytes(seen,'little')
 dests=[-w,-(w+1)//2,-(w-1)//2,-1,1,(w-1)//2,(w+1)//2,w]
 OFF2=OFFC.get(w)
 if OFF2 is None:
  OFF2=[()]
  for m in range(1,256):
   lsb=m&-m;OFF2.append(OFF2[m^lsb]+(dests[lsb.bit_length()-1],))
  OFFC[w]=OFF2
 def subset(P,force):
  state=(Ni|Ni>>(8*w-1)|Wi<<2|Wi>>5|Si<<4).to_bytes(len(north),'little')
  state_c=state[1-P::2];seen_c=bytearray(state[P::2].translate(LEAF))
  for p in force:seen_c[p]=1
  seen_c+=bytes(w+2);M2=0
  for table,o1 in zip(TAB,(-w,w,-1,1)):
   dl=P+(o1-1)//2
   if dl>0:shifted=state_c[dl:]+bytes(dl)
   elif dl<0:shifted=bytes(-dl)+state_c[:dl]
   else:shifted=state_c
   M2|=int.from_bytes(shifted.translate(table),'little')
  return state,M2.to_bytes(len(seen_c),'little'),list(seen_c)
 if (sr&1)==rr and(sc&1)==rc and(gr&1)==rr and(gc&1)==rc:
  s=sr//2*w+sc//2;goal=gr//2*w+gc//2
  if h0>=80:
   rooms=Si.bit_count()
   if rooms==rw*len(rows)and Ni.bit_count()+Wi.bit_count()>rooms+rooms//64 and not any(west[::w])and not any(north[:w]):
    ans=load('rbit.py')['rbit'](north,west,s,goal,w,h0)
    if ans is not None:return ans
  state,M2,seen_c=subset(goal&1,[goal//2]);gi=goal//2;P=goal&1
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
 def endpoint(r,c):
  if(r&1)==rr and(c&1)==rc:return[(r//2*w+c//2,0)]
  if(r&1)==rr:return[(r//2*w+(c+d)//2,1)for d in(-1,1)if 0<=c+d<C]
  if(c&1)==rc:return[((r+d)//2*w+c//2,1)for d in(-1,1)if 0<=r+d<R]
  out=[]
  for dr in(-1,1):
   for dc in(-1,1):
    nr,nc=r+dr,c+dc
    if 0<=nr<R and 0<=nc<C and(data[lo+(r+dr)*W+c]!=35 or data[lo+r*W+c+dc]!=35):out.append((nr//2*w+nc//2,2))
  return out
 for r,c,or_,oc in((sr,sc,gr,gc),(gr,gc,sr,sc)):
  if(r&1)!=rr and(c&1)!=rc:
   for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
    nr,nc=r+2*dr,c+2*dc
    if 0<=nr<R and 0<=nc<C and data[lo+(r+dr)*W+c+dc]!=35 and data[lo+nr*W+nc]!=35:
     if nr==or_ and nc==oc:return 2
     return None
 src=[(i,o)for i,o in endpoint(sr,sc)if seen[i]]
 tgt=[(i,o)for i,o in endpoint(gr,gc)if seen[i]]
 if not src or not tgt:return None
 def nbrs(idx):
  out=[]
  if north[idx]and seen[idx-w]:out.append(idx-w)
  if north[idx+w]and seen[idx+w]:out.append(idx+w)
  if west[idx]and seen[idx-1]:out.append(idx-1)
  if west[idx+1]and seen[idx+1]:out.append(idx+1)
  return out
 P=src[0][0]&1;force=[];tgt_sub={};tgt_adj={};best=None;tgt_dict=dict(tgt)
 for idx,off in tgt:
  if(idx&1)==P:tgt_sub[idx//2]=off;force.append(idx//2)
  else:
   for nb in nbrs(idx):
    force.append(nb//2)
    if nb//2 not in tgt_adj or off<tgt_adj[nb//2]:tgt_adj[nb//2]=off
 init=[]
 for idx,off in src:
  if idx in tgt_dict:
   cand=off+tgt_dict[idx]
   if best is None or cand<best:best=cand
  if(idx&1)==P:force.append(idx//2);init.append((off,idx//2))
  else:
   for nb in nbrs(idx):
    force.append(nb//2);init.append((off+2,nb//2))
    if nb in tgt_dict:
     cand=off+2+tgt_dict[nb]
     if best is None or cand<best:best=cand
 state,M2,seen_c=subset(P,force)
 q=[];dq=[]
 for d,p in sorted(init):
  if seen_c[p]:seen_c[p]=0;q.append(p);dq.append(d)
 i=0;off2=OFF2
 while i<len(q):
  p=q[i];d=dq[i];i+=1
  if best is not None and d>=best:break
  toff=tgt_sub.get(p)
  if toff is not None and(best is None or d+toff<best):best=d+toff
  aoff=tgt_adj.get(p)
  if aoff is not None and(best is None or d+2+aoff<best):best=d+2+aoff
  nd=d+4
  for o in off2[M2[p]]:
   n=p+o
   if seen_c[n]:seen_c[n]=0;q.append(n);dq.append(nd)
 return best if best is not None else-1
