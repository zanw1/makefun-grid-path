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
def iproj_row(data,lo,W,C,r0,x0,r1,x1):
 if r0==r1:return None
 step=1 if r1>r0 else -1;x=x0;total=0;pf=pl=-1;r=r0
 while True:
  a=lo+r*W;b=a+C
  first=data.find(46,a,b);last=data.rfind(46,a,b)
  if r==r0:
   if first<0 or a+x0<first:first=a+x0
   if last<a+x0:last=a+x0
  elif r==r1:
   if first<0 or a+x1<first:first=a+x1
   if last<a+x1:last=a+x1
  if last<0:return -1
  if data.find(35,first,last)>=0:return None
  first-=a;last-=a
  if r!=r0:
   if last<pf or first>pl:return -1
   y=first if x<first else(last if x>last else x);total+=abs(y-x)+1;x=y
  pf,pl=first,last
  if r==r1:return total+abs(x1-x)
  r+=step
