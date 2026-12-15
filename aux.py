def level(g,W,s,goal,probe):
 g[s]=0;f=[s];d=0;nxt=[];ap=nxt.append
 while f:
  if d==probe and len(f)>=5:return None
  if probe>0 and len(f)>=7 and d in(24,96,160,256,384,512,768,1024):return None
  d+=1
  for p in f:
   n=p-W
   if g[n]:g[n]=0;ap(n)
   n=p+W
   if g[n]:g[n]=0;ap(n)
   n=p-1
   if g[n]:g[n]=0;ap(n)
   n=p+1
   if g[n]:g[n]=0;ap(n)
  if not g[goal]:return d
  f,nxt=nxt,f;nxt.clear();ap=nxt.append
 return-1
def scan(g,W,seed,other,budget):
 g=bytearray(g);b0=budget;st=[seed];find=g.find;rfind=g.rfind;pop=st.pop;ap=st.append;covered=0;ext=True
 while st:
  p=pop()
  if not g[p]:continue
  if not budget:
   if ext and covered>W*8:budget=b0//2;ext=False
   else:return None
  budget-=1;lo=rfind(0,0,p)+1;hi=find(0,p);covered+=hi-lo
  if lo<=other<hi:return None
  g[lo:hi]=bytes(hi-lo)
  a,b=lo-W,hi-W
  while(i:=find(1,a,b))>=0:ap(i);a=find(0,i)+1
  a,b=lo+W,hi+W
  while(i:=find(1,a,b))>=0:ap(i);a=find(0,i)+1
 return-1
