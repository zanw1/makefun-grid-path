import os
# Exact grid shortest path. Light entry: parse, certificates, greedy,
# dispatch. Heavy solvers in sibling heavy.py, loaded only on demand
# so open/greedy batches never pay their compile cost.
T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
H=None
def heavy():
 global H
 if H is None:
  H={}
  exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'heavy.py')).read(),H)
 return H
def greedy(data,lo,W,s,goal,sr,sc,gr,gc,h0):
 g=bytearray(data[lo:lo+W*(max(sr,gr)+1)]);st=[s]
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
   st.pop()
   if st:
    if p-st[-1]==dr:rr+=1
    else:cc+=1
   continue
  g[n]=35;st.append(n)
 return None
def solve_one(data,lo,R,C):
 W=C+1;hi=lo+R*W;s=data.find(83,lo,hi)-lo;goal=data.find(71,lo,hi)-lo
 sr,sc=divmod(s,W);gr,gc=divmod(goal,W);h0=abs(sr-gr)+abs(sc-gc)
 if h0==1:return 1
 if data.find(35,lo,hi)<0:return h0
 cells=R*C;density=9
 if cells>=512:
  samp=data[lo:hi:37];density=samp.count(35)/max(1,len(samp)-samp.count(10))
 if 0.35<=density<9 and(sr&1)==(gr&1)and(sc&1)==(gc&1):
  pc=(sc&1)^1;lattice=True
  for r in range((sr&1)^1,R,2):
   seg=data[lo+r*W+pc:lo+r*W+C:2]
   if seg.count(35)!=len(seg):lattice=False;break
  if lattice:return heavy()['room'](data,lo,R,C,sr,sc,gr,gc,h0)
 if 0.20<=density<9:
  iproj=heavy()['iproj']
  ans=iproj(lambda r:data[lo+r*W:lo+r*W+C],sr,sc,gr,gc)
  if ans is not None:return ans
  ans=iproj(lambda c:data[lo+c:hi:W],sc,sr,gc,gr)
  if ans is not None:return ans
 for r,c in((sr,sc),(gr,gc)):
  p=lo+r*W+c
  if(r==0 or data[p-W]==35)and(r==R-1 or data[p+W]==35)and(c==0 or data[p-1]==35)and(c==C-1 or data[p+1]==35):return-1
 if density<0.25 and h0>=20:
  ans=greedy(data,lo,W,s,goal,sr,sc,gr,gc,h0)
  if ans is not None:return ans
 g=bytearray(W+R*W+W);g[W:W+R*W]=data[lo:hi].translate(T01);s+=W;goal+=W
 H=heavy()
 def run(cap):
  if W%2:return H['bitset'](g,W,s,goal,cap,h0)
  W2=C+2;g2=bytearray(b'\x00'*W2+data[lo:hi].replace(b'\n',b'\n\n').translate(T01)+b'\x00'*W2)
  return H['bitset'](g2,W2,(sr+1)*W2+sc,(gr+1)*W2+gc,cap,h0)
 if density<9:
  low=density<0.25
  if cells>=10000:
   ans=H['scan'](g,W,goal,s,1500 if low else 60)
   if ans is not None:return ans
  if not low and cells>16384:
   ans=H['level'](bytearray(g),W,s,goal,48)
   if ans is not None:return ans
  ans=run((2000 if low else 2500)+h0)
  if ans is not None:return ans
 return H['level'](g,W,s,goal)
def main():
 in_dir=os.environ.get('MAKEFUN_INPUT_DIR','/input');out_dir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 name=os.listdir(in_dir)[0];data=open(os.path.join(in_dir,name),'rb').read()
 i=data.find(10);t=int(data[:i]);i+=1;out=[]
 for _ in range(t):
  j=data.find(10,i);sp=data.find(32,i,j);R=int(data[i:sp]);C=int(data[sp+1:j]);lo=j+1
  out.append(str(solve_one(data,lo,R,C)));i=lo+R*(C+1)
 open(os.path.join(out_dir,name[:-3]+'.out'if name.endswith('.in')else name+'.out'),'w').write('\n'.join(out)+'\n')
main()
