def greedy(data,lo,R,C,s,goal,sr,sc,gr,gc,density):
 W=C+1
 if density<0.05 and R*C>=10000:
  fs,fg=sr-sc,gr-gc
  if fs!=fg:
   lo_t,hi_t=(fs,fg) if fs<fg else (fg,fs);mid=(fs+fg)//2
   for t in (mid-2,mid-1,mid,mid+1,mid+2,0):
    if lo_t<t<hi_t:
     r0=max(0,t);r1=min(R-1,t+C-1);cnt=r1-r0+1;st=lo+r0*W+r0-t
     if cnt>0 and data[st:st+cnt*(W+1):W+1]==b'#'*cnt:return-1
  fs,fg=sr+sc,gr+gc
  if fs!=fg:
   lo_t,hi_t=(fs,fg) if fs<fg else (fg,fs);mid=(fs+fg)//2
   for t in (mid-2,mid-1,mid,mid+1,mid+2,R-1):
    if lo_t<t<hi_t:
     r0=max(0,t-C+1);r1=min(R-1,t);cnt=r1-r0+1;st=lo+r0*W+t-r0
     if cnt>0 and data[st:st+cnt*(W-1):W-1]==b'#'*cnt:return-1
 for r,c,orr,oc in((sr,sc,gr,gc),(gr,gc,sr,sc)):
  row=data[lo+r*W:lo+r*W+C];left=row.rfind(35,0,c);right=row.find(35,c)
  if right<0:right=C
  col=data[lo+c:lo+R*W:W];top=col.rfind(35,0,r);bot=col.find(35,r)
  if bot<0:bot=R
  if top<orr<bot and left<oc<right:continue
  if top>=0 and data[lo+top*W+left+1:lo+top*W+right].strip(b'#'):continue
  if bot<R and data[lo+bot*W+left+1:lo+bot*W+right].strip(b'#'):continue
  if left>=0 and data[lo+(top+1)*W+left:lo+bot*W+left:W].strip(b'#'):continue
  if right<C and data[lo+(top+1)*W+right:lo+bot*W+right:W].strip(b'#'):continue
  return-1
 if max(R,C)>4*min(R,C)and density>=0.16:return None
 h0=abs(sr-gr)+abs(sc-gc)
 g=bytearray(data[lo:lo+W*(max(sr,gr)+1)]);st=[s];ap=st.append;pop=st.pop
 dr=W if gr>sr else-W;dc=1 if gc>sc else-1
 rr=abs(gr-sr);cc=abs(gc-sc);budget=int(h0*min(2.5,0.3+25*density))+50
 p=s
 while True:
  if p==goal:return h0
  if rr>=cc:
   n=p+dr
   if rr and g[n]!=35:rr-=1;g[n]=35;ap(n);p=n;continue
   n=p+dc
   if cc and g[n]!=35:cc-=1;g[n]=35;ap(n);p=n;continue
  else:
   n=p+dc
   if cc and g[n]!=35:cc-=1;g[n]=35;ap(n);p=n;continue
   n=p+dr
   if rr and g[n]!=35:rr-=1;g[n]=35;ap(n);p=n;continue
  budget-=1
  if budget<0:return None
  pop()
  if not st:return None
  q=st[-1]
  if p-q==dr:rr+=1
  else:cc+=1
  p=q
