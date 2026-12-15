import os
DIR=__file__[:-7]
CACHE={}
def load(name):
 h=CACHE.get(name)
 if h is None:
  h={};exec(open(DIR+name).read(),h);CACHE[name]=h
 return h
def solve_one(data,lo,R,C):
 W=C+1;hi=lo+R*W;s=data.find(83,lo,hi)-lo;goal=data.find(71,lo,hi)-lo
 sr,sc=divmod(s,W);gr,gc=divmod(goal,W);h0=abs(sr-gr)+abs(sc-gc)
 if h0==1:return 1
 if data.find(35,lo,hi)<0:return h0
 cells=R*C;density=9
 if cells>=512:
  samp=data[lo:hi:41 if W%37==0 else 37];density=samp.count(35)/max(1,len(samp)-samp.count(10))
 if 0.2<=density<9:
  row_ok=sr!=gr and b'#'not in data[lo+sr*W:lo+sr*W+C].strip(b'#')
  col_ok=sc!=gc and b'#'not in data[lo+sc:hi:W].strip(b'#')
  if row_ok or col_ok:
   iproj=load('proj.py')['iproj']
   if row_ok:
    ans=iproj(lambda r:data[lo+r*W:lo+r*W+C],sr,sc,gr,gc)
    if ans is not None:return ans
   if col_ok:
    ans=iproj(lambda c:data[lo+c:hi:W],sc,sr,gc,gr)
    if ans is not None:return ans
 for r,c in((sr,sc),(gr,gc)):
  p=lo+r*W+c
  if(r==0 or data[p-W]==35)and(r==R-1 or data[p+W]==35)and(c==0 or data[p-1]==35)and(c==C-1 or data[p+1]==35):return-1
 if (0.30 if cells>=10000 else 0.35)<=density<9:
  for rr,rc in(((sr&1,sc&1),(sr&1,(sc&1)^1),((sr&1)^1,sc&1),((sr&1)^1,(sc&1)^1))if cells>=10000 else((sr&1,sc&1),)if(sr&1)==(gr&1)and(sc&1)==(gc&1)else()):
   pc=rc^1;lattice=True;ref=b'#'*((C-pc+1)//2)
   for r in range(rr^1,R,2):
    seg=data[lo+r*W+pc:lo+r*W+C:2]
    if seg!=ref and seg.replace(b'S',b'#').replace(b'G',b'#')!=ref:lattice=False;break
   if lattice:
    ans=load('room.py')['room'](data,lo,R,C,sr,sc,gr,gc,h0,load,rr,rc)
    if ans is not None:return ans
 if density<0.25 and h0>=20:
  ans=load('greedy.py')['greedy'](data,lo,R,C,s,goal,sr,sc,gr,gc,density)
  if ans is not None:return ans
 return load('bit.py')['solve_gen'](data,lo,R,C,sr,sc,gr,gc,h0,density,cells,load)
def main():
 in_dir=os.environ.get('MAKEFUN_INPUT_DIR','/input');out_dir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 name=os.listdir(in_dir)[0];data=open(os.path.join(in_dir,name),'rb').read()
 i=data.find(10);t=int(data[:i]);i+=1;out=[]
 for _ in range(t):
  j=data.find(10,i);sp=data.find(32,i,j);R=int(data[i:sp]);C=int(data[sp+1:j]);lo=j+1
  out.append(str(solve_one(data,lo,R,C)));i=lo+R*(C+1)
 open(os.path.join(out_dir,name[:-3]+'.out'if name.endswith('.in')else name+'.out'),'w').write('\n'.join(out)+'\n')
main()
