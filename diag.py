def diag(data,lo,R,C,sr,sc,gr,gc):
 W=C+1;fs,fg=sr-sc,gr-gc
 if fs!=fg:
  lo_t,hi_t=(fs,fg) if fs<fg else (fg,fs);mid=(fs+fg)//2
  for t in (mid-2,mid-1,mid,mid+1,mid+2,0):
   if lo_t<t<hi_t:
    r0=max(0,t);r1=min(R-1,t+C-1);cnt=r1-r0+1;st=lo+r0*W+r0-t
    if cnt>0 and data[st:st+cnt*(W+1):W+1]==b'#'*cnt:return-1
 fs,fg=sr+sc,gr+gc
 if fs!=fg:
  lo_t,hi_t=(fs,fg) if fs<fg else (fg,fs);mid=(fs+fg)//2
  for t in (mid-2,mid-1,mid,mid+1,mid+2,R-1):
   if lo_t<t<hi_t:
    r0=max(0,t-C+1);r1=min(R-1,t);cnt=r1-r0+1;st=lo+r0*W+t-r0
    if cnt>0 and data[st:st+cnt*(W-1):W-1]==b'#'*cnt:return-1
