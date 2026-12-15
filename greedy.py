def greedy(data,lo,R,C,s,goal,sr,sc,gr,gc,density):
 W=C+1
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
 rr=abs(gr-sr);cc=abs(gc-sc);budget=2*h0+h0//2+50
 while st:
  p=st[-1]
  if p==goal:return h0
  if rr>=cc and g[n:=p+dr]!=35:rr-=1
  elif cc and g[n:=p+dc]!=35:cc-=1
  elif rr and g[n:=p+dr]!=35:rr-=1
  else:
   budget-=1
   if budget<0:return None
   pop()
   if st:
    if p-st[-1]==dr:rr+=1
    else:cc+=1
   continue
  g[n]=35;ap(n)
 return None
