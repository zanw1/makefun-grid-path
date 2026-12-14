import os
DIR=__file__[:-7]
CACHE={}
def load(name):
 h=CACHE.get(name)
 if h is None:
  h={};exec(open(DIR+name).read(),h);CACHE[name]=h
 return h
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
def solve_one(data,lo,R,C):
 W=C+1;hi=lo+R*W;s=data.find(83,lo,hi)-lo;goal=data.find(71,lo,hi)-lo
 sr,sc=divmod(s,W);gr,gc=divmod(goal,W);h0=abs(sr-gr)+abs(sc-gc)
 if h0==1:return 1
 if data.find(35,lo,hi)<0:return h0
 cells=R*C;density=9
 if cells>=512:
  samp=data[lo:hi:37];density=samp.count(35)/max(1,len(samp)-samp.count(10))
 if 0.35<=density<9 and(sr&1)==(gr&1)and(sc&1)==(gc&1):
  pc=(sc&1)^1;lattice=True;ref=b'#'*((C-pc+1)//2)
  for r in range((sr&1)^1,R,2):
   if data[lo+r*W+pc:lo+r*W+C:2]!=ref:lattice=False;break
  if lattice:return load('room.py')['room'](data,lo,R,C,sr,sc,gr,gc,h0)
 for r,c in((sr,sc),(gr,gc)):
  p=lo+r*W+c
  if(r==0 or data[p-W]==35)and(r==R-1 or data[p+W]==35)and(c==0 or data[p-1]==35)and(c==C-1 or data[p+1]==35):return-1
 if density<0.25 and h0>=20 and(max(R,C)<=4*min(R,C) or density<0.16):
  ans=greedy(data,lo,W,s,goal,sr,sc,gr,gc,h0)
  if ans is not None:return ans
 return load('bit.py')['solve_gen'](data,lo,R,C,sr,sc,gr,gc,h0,density,cells)
def main():
 in_dir=os.environ.get('MAKEFUN_INPUT_DIR','/input');out_dir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 name=os.listdir(in_dir)[0];data=open(os.path.join(in_dir,name),'rb').read()
 i=data.find(10);t=int(data[:i]);i+=1;out=[]
 for _ in range(t):
  j=data.find(10,i);sp=data.find(32,i,j);R=int(data[i:sp]);C=int(data[sp+1:j]);lo=j+1
  out.append(str(solve_one(data,lo,R,C)));i=lo+R*(C+1)
 open(os.path.join(out_dir,name[:-3]+'.out'if name.endswith('.in')else name+'.out'),'w').write('\n'.join(out)+'\n')
main()
