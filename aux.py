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
