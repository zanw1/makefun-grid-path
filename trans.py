def trans(g,W2,R,C):
 Wt=(R+1)|1;sep=bytes(Wt-R)
 return bytearray(bytes(Wt)+sep.join(g[W2+c:W2+R*W2:W2]for c in range(C))+sep+bytes(Wt)),Wt
