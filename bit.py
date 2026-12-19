T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
def solve_gen(data,lo,R,C,sr,sc,gr,gc,h0,density,cells,load):
 W=C+1;hi=lo+R*W;W2=W|1
 if W2==W:
  g=bytearray(W+R*W+W);g[W:W+R*W]=data[lo:hi].translate(T01)
 else:
  g=bytearray(data[lo:hi].replace(b'\n',b'\n\n').translate(T01));g[:0]=bytes(W2);g+=bytes(W2)
 s=(sr+1)*W2+sc;goal=(gr+1)*W2+gc
 if density<9:
  low=density<0.25
  if cells>=10000:
   if density<0.43:
    ans=load('scan.py')['scan'](g,W2,goal,s,600 if density<0.08 else min(160,max(24,W2)) if low else 24)
    if ans is not None:return ans
   if C>=8*R and h0>=128:
    g,W2=load('trans.py')['trans'](g,W2,R,C);s=(sc+1)*W2+sr;goal=(gc+1)*W2+gr
  if not low and cells>16384:
   if density<0.43:
    ans=load('aux.py')['level'](bytearray(g),W2,s,goal,12 if density>=0.30 or cells<=65536 else 48)
    if ans is not None:return ans
   if goal>s and cells>=90000 and density<0.43:
    ans=load('aux.py')['level'](bytearray(g),W2,goal,s,48)
    if ans is not None:return ans
  if goal>s:s,goal=goal,s
  ans=load('bit2.py')['bitset'](g,W2,s,goal,(2000 if low else 2500)+h0,h0,density)
  if ans is not None:return ans
 return load('aux.py')['level'](g,W2,s,goal,-1)
