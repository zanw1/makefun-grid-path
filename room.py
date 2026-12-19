T01=bytes.maketrans(b'.SG#\n',b'\x01\x01\x01\x00\x00')
SLC={};SEENC={}
def try_room(data,lo,R,C,sr,sc,gr,gc,h0,load,cells):
 W=C+1;g=None
 for rr,rc in(((sr&1,sc&1),(sr&1,(sc&1)^1),((sr&1)^1,sc&1),((sr&1)^1,(sc&1)^1))if cells>=10000 else((sr&1,sc&1),)if(sr&1)==(gr&1)and(sc&1)==(gc&1)else()):
  if rr^1<R and b'.'in data[lo+(rr^1)*W+(rc^1):lo+(rr^1)*W+C:2]:continue
  if g is None:g=bytes(W)+data[lo:lo+R*W]
  key=(W,R,rr,rc);sl=SLC.get(key)
  if sl is None:
   rw=(W-rc)//2;rows=range((rr+1)*W+rc,(R+1)*W,2*W);pc=rc^1;cnt=(C-pc+1)//2
   sl=tuple(tuple(slice(p+k,p+k+2*rw,2)for p in rows)for k in(-W,-1,0))+(tuple(slice((r+1)*W+pc,(r+1)*W+pc+2*cnt,2)for r in range(rr^1,R,2)),)
   SLC[key]=sl
  if b'.'not in b''.join(map(g.__getitem__,sl[3])):
   ans=room(data,lo,R,C,sr,sc,gr,gc,h0,load,rr,rc,g,sl)
   if ans is not None:return ans
def room(data,lo,R,C,sr,sc,gr,gc,h0,load,rr,rc,g,sl):
 W=C+1;rw=(W-rc)//2;w=(rw+1)|1;sep=b'#'*(w-rw)
 north=sep.join(map(g.__getitem__,sl[0])).translate(T01)+bytes(w+1)
 west=sep.join(map(g.__getitem__,sl[1])).translate(T01)+bytes(w+1)
 sraw=sep.join(map(g.__getitem__,sl[2]));nrows=len(sl[0])
 wr0=rr==0;wr1=rr+2*(nrows-1)>=R-1;wc0=rc==0;wc1=rc+2*(rw-1)>=C-1
 ent=SEENC.get((rw,w,nrows,wr0,wr1,wc0,wc1))
 if ent is None:
  ba=bytearray(((b'.'*rw+b'#'*(w-rw))*nrows)[:nrows*w-(w-rw)])
  if wr0:ba[:rw]=b'#'*rw
  if wr1:ba[(nrows-1)*w:(nrows-1)*w+rw]=b'#'*rw
  if wc0:ba[0:nrows*w:w]=b'#'*nrows
  if wc1:ba[rw-1:nrows*w:w]=b'#'*nrows
  exp=bytes(ba);pat=exp.translate(T01)+bytes(w+1)
  ent=(exp,pat,int.from_bytes(pat,'little'));SEENC[(rw,w,nrows,wr0,wr1,wc0,wc1)]=ent
 exp,pat,Si=ent
 patidx=()
 if (sr&1)==rr and(sc&1)==rc or(gr&1)==rr and(gc&1)==rc:
  ba=bytearray(exp);patidx=[]
  if (sr&1)==rr and(sc&1)==rc:
   i=(sr-rr)//2*w+(sc-rc)//2;ba[i]=83
   if exp[i]==35:patidx.append(i)
  if (gr&1)==rr and(gc&1)==rc:
   i=(gr-rr)//2*w+(gc-rc)//2;ba[i]=71
   if exp[i]==35:patidx.append(i)
  match=ba==sraw
 else:match=exp==sraw
 if match:
  seen=pat
  if patidx:
   pb=bytearray(pat)
   for i in patidx:pb[i]=1;Si|=1<<(8*i)
   seen=bytes(pb)
 else:
  seen=sraw.translate(T01)+bytes(w+1);Si=int.from_bytes(seen,'little')
 Ni=int.from_bytes(north,'little');Wi=int.from_bytes(west,'little')
 if (sr&1)==rr and(sc&1)==rc and(gr&1)==rr and(gc&1)==rc:
  s=sr//2*w+sc//2;goal=gr//2*w+gc//2
  if h0>=80:
   rooms=Si.bit_count()
   if rooms==rw*nrows and not any(west[::w])and not any(north[:w]):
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
