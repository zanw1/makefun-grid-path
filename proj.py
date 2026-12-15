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
