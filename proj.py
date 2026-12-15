def iproj(get,r0,x0,r1,x1):
 if r0==r1:return None
 step=1 if r1>r0 else-1;x=x0;total=0;pf=pl=-1;r=r0
 while True:
  line=get(r)
  if r==r0 or r==r1:line=line.replace(b'S',b'.').replace(b'G',b'.')
  first=line.find(46);last=line.rfind(46)
  if last<0:return-1
  if line.find(35,first,last)>=0:return None
  if r!=r0:
   if last<pf or first>pl:return-1
   y=first if x<first else(last if x>last else x);total+=abs(y-x)+1;x=y
  pf,pl=first,last
  if r==r1:return total+abs(x1-x)
  r+=step
def proj_try(data,lo,R,C,sr,sc,gr,gc):
 W=C+1;hi=lo+R*W
 if R>2 and C>2 and sr in(0,R-1)and data[lo+sr*W:lo+sr*W+C].count(35)<=2 and data[lo+(sr+1 if sr==0 else sr-1)*W:lo+(sr+1 if sr==0 else sr-1)*W+C].count(35)>=C*9//10:
  return iproj(lambda r:data[lo+r*W:lo+r*W+C],sr,sc,gr,gc)
 if R>2 and C>2 and sc in(0,C-1)and data[lo+sc:hi:W].count(35)<=2 and data[lo+(sc+1 if sc==0 else sc-1):hi:W].count(35)>=R*9//10:
  return iproj(lambda c:data[lo+c:hi:W],sc,sr,gc,gr)
 return None
