T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
def try_room(data,lo,R,C,sr,sc,gr,gc,h0,load,cells):
 W=C+1
 for rr,rc in(((sr&1,sc&1),(sr&1,(sc&1)^1),((sr&1)^1,sc&1),((sr&1)^1,(sc&1)^1))if cells>=10000 else((sr&1,sc&1),)if(sr&1)==(gr&1)and(sc&1)==(gc&1)else()):
  pc=rc^1;lattice=True
  for r in range(rr^1,R,2):
   if b'.'in data[lo+r*W+pc:lo+r*W+C:2]:lattice=False;break
  if lattice:
   ans=room(data,lo,R,C,sr,sc,gr,gc,h0,load,rr,rc)
   if ans is not None:return ans
def room(data,lo,R,C,sr,sc,gr,gc,h0,load,rr,rc):
 W=C+1;r0=rr;c0=rc;rw=(W-c0)//2;w=(rw+1)|1;sep=b'#'*(w-rw)
 g=bytes(W)+data[lo:lo+R*W];rows=range((r0+1)*W+c0,(R+1)*W,2*W)
 def plane(k):return sep.join(g[p+k:p+k+2*rw:2]for p in rows).translate(T01)+bytes(w+1)
 north=plane(-W);west=plane(-1);seen=plane(0)
 Ni=int.from_bytes(north,'little');Wi=int.from_bytes(west,'little');Si=int.from_bytes(seen,'little')
 if (sr&1)==rr and(sc&1)==rc and(gr&1)==rr and(gc&1)==rc:
  s=sr//2*w+sc//2;goal=gr//2*w+gc//2
  if h0>=80:
   rooms=Si.bit_count()
   if rooms==rw*len(rows)and not any(west[::w])and not any(north[:w]):
    doors=Ni.bit_count()+Wi.bit_count()
    if doors==rooms-1:
     return load('room3.py')['sub_bfs'](Ni,Wi,Si,north,w,s,goal,1)
    if doors>rooms+rooms//64:
     ans=load('rbit.py')['rbit'](north,west,s,goal,w,h0)
     if ans is not None:return ans
   else:
    Nm=Ni&Si&(Si<<(8*w));Wm=Wi&Si&(Si<<8)
    if Nm.bit_count()+Wm.bit_count()>rooms+rooms//64:
     ans=load('rbit.py')['rbit'](Nm.to_bytes(len(north),'little'),Wm.to_bytes(len(west),'little'),s,goal,w,h0)
     if ans is not None:return ans
  return load('room3.py')['sub_bfs'](Ni,Wi,Si,north,w,s,goal)
 return load('room2.py')['gen'](data,lo,R,C,sr,sc,gr,gc,rr,rc,w,north,west,seen,Ni,Wi,Si,load)
