def greedy(data,lo,W,s,goal,sr,sc,gr,gc,h0):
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
