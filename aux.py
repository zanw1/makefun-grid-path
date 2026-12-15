def level(g,W,s,goal,probe):
 g[s]=0;f=[s];d=0;nxt=[]
 while f:
  if d==probe and len(f)>=5:return None
  if probe>0 and len(f)>=7 and d in(24,96,160,256,384,512,768,1024):return None
  d+=1
  for p in f:
   n=p-W
   if g[n]:g[n]=0;nxt.append(n)
   n=p+W
   if g[n]:g[n]=0;nxt.append(n)
   n=p-1
   if g[n]:g[n]=0;nxt.append(n)
   n=p+1
   if g[n]:g[n]=0;nxt.append(n)
  if not g[goal]:return d
  f,nxt=nxt,f;nxt.clear()
 return-1
def scan(g,W,seed,other,budget):
 g=bytearray(g);st=[seed];find=g.find;rfind=g.rfind;pop=st.pop;ap=st.append;covered=0;ext=True
 while st:
  p=pop()
  if not g[p]:continue
  if not budget:
   if ext and covered>W*8:budget=48;ext=False
   else:return None
  budget-=1;lo=rfind(0,0,p)+1;hi=find(0,p);covered+=hi-lo
  if lo<=other<hi:return None
  g[lo:hi]=bytes(hi-lo)
  a,b=lo-W,hi-W
  while(i:=find(1,a,b))>=0:ap(i);a=find(0,i)+1
  a,b=lo+W,hi+W
  while(i:=find(1,a,b))>=0:ap(i);a=find(0,i)+1
 return-1
