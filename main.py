import os
# Exact grid shortest path: offset parse, certificates, sampled dispatch,
# greedy / scanline / checkerboard bitset / interval projection / room BFS.
# Board 0/1 (1=unseen open), zero pad rows, LF separator is the right wall.
T01 = bytes.maketrans(b'.SG#\n', b'\x01\x01\x01\x00\x00')
T1A = bytes.maketrans(b'\x00\x01', b'01')

def level_bfs(g, W, s, goal, probe=-1):
  # probe=48: None at layer 48 if frontier wide (caller runs bitset BFS).
  g[s] = 0; frontier = [s]; d = 0
  while frontier:
    if d == probe and len(frontier) >= 6: return None
    d += 1; nxt = []; ap = nxt.append
    for p in frontier:
      n = p - W
      if g[n]: g[n] = 0; ap(n)
      n = p + W
      if g[n]: g[n] = 0; ap(n)
      n = p - 1
      if g[n]: g[n] = 0; ap(n)
      n = p + 1
      if g[n]: g[n] = 0; ap(n)
    if not g[goal]: return d
    frontier = nxt
  return -1

def scanline(g, W, seed, other, budget):
  # Run-based component exhaustion on a scratch board (zero padding
  # invariant): exhausting seed component proves -1, else None.
  g = bytearray(g); stack = [seed]
  while stack:
    p = stack.pop()
    if not g[p]: continue
    if not budget: return None
    budget -= 1
    lo = g.rfind(0, 0, p) + 1; hi = g.find(0, p)
    if lo <= other < hi: return None
    g[lo:hi] = bytes(hi - lo)
    for off in (-W, W):
      a, b = lo + off, hi + off
      while (i := g.find(1, a, b)) >= 0:
        stack.append(i)
        a = g.find(0, i) + 1
  return -1

def room_bfs(data, lo, R, C, sr, sc, gr, gc, h0):
  # Lattice maze (pillars pre-verified walls): north/west passage planes
  # and room plane extracted in C; south/east are shifted plane reads.
  # Edge excess over a tree (braided) switches to a compressed room
  # bitset (cumulative reachability, capped, falls back to room BFS).
  W = C + 1; r0 = sr & 1; c0 = sc & 1
  rw = (W - c0) // 2; w = rw + 1
  g = bytes(W) + data[lo:lo + R * W]
  rows = range((r0 + 1) * W + c0, (R + 1) * W, 2 * W)
  def plane(k):
    return b'#'.join(g[p + k:p + k + 2 * rw:2]
                     for p in rows).translate(T01) + bytes(w + 1)
  north = plane(-W); west = plane(-1); seen = bytearray(plane(0))
  s = sr // 2 * w + sc // 2; goal = gr // 2 * w + gc // 2
  rooms = seen.count(1)
  if h0 >= 80 and north.count(1) + west.count(1) > rooms + rooms // 64:
    N = int(north.translate(T1A)[::-1], 2)
    E = int(west.translate(T1A)[::-1], 2) >> 1
    D = N >> w
    Rm = int(bytes(seen).translate(T1A)[::-1], 2)
    E &= Rm & (Rm >> 1); D &= Rm & (Rm >> w)
    F = 1 << s; gbit = 1 << goal
    for d in range(1, 769):
      X = E & (F | F >> 1); Y = D & (F | F >> w)
      B = X | X << 1 | Y | Y << w
      if 2 * d >= h0 and B & gbit: return 2 * d
      if B == F: return -1
      F = B
  seen[s] = 0; frontier = [s]; d = 0
  while frontier:
    d += 1; nxt = []; ap = nxt.append
    for p in frontier:
      if north[p]:
        n = p - w
        if seen[n]: seen[n] = 0; ap(n)
      n = p + w
      if north[n] and seen[n]: seen[n] = 0; ap(n)
      if west[p]:
        n = p - 1
        if seen[n]: seen[n] = 0; ap(n)
      n = p + 1
      if west[n] and seen[n]: seen[n] = 0; ap(n)
    if not seen[goal]: return 2 * d
    frontier = nxt
  return -1

def greedy(g, W, s, goal, sr, sc, gr, gc, h0):
  # Monotone DFS: reaching G proves answer == h0. rr/cc = remaining axes;
  # backtrack step recovered from stack difference (no moves list).
  g = bytearray(g); stack = [s]
  dr = W if gr > sr else -W; dc = 1 if gc > sc else -1
  rr = abs(gr - sr); cc = abs(gc - sc); budget = 6 * h0 + 100
  while stack:
    p = stack[-1]
    if p == goal: return h0
    budget -= 1
    if budget < 0: return None
    if rr >= cc and g[n := p + dr]: rr -= 1
    elif cc and g[n := p + dc]: cc -= 1
    elif rr and g[n := p + dr]: rr -= 1
    else:
      stack.pop()
      if stack:
        if p - stack[-1] == dr: rr += 1
        else: cc += 1
      continue
    g[n] = 0; stack.append(n)
  return None

def bitset_bfs(g, W, s, goal, cap, h0):
  # Half-width checkerboard bitset BFS (W odd), paired layers with fixed
  # parity binding. Same-colour repeat proves unreachable.
  k = 1 + ((len(g) - 1 - s) & 1)
  A0 = int(g[-k::-2].translate(T1A), 2)
  A1 = int(g[k - 3::-2].translate(T1A), 2)
  a = W // 2 + (s & 1); c = W - a
  F = 1 << (s // 2); gbit = 1 << (goal // 2); odd = h0 & 1
  prev = None
  for d in range(2, cap + 3, 2):
    U = F | F << a
    H = (U | U >> c) & A1
    U = H | H << c
    F = (U | U >> a) & A0
    if d >= h0 and (H if odd else F) & gbit: return d - odd
    if not d & 14:
      if F == prev: return -1
      prev = F

def iproj(get, r0, x0, r1, x1):
  # Exact if every line r0..r1 has one open interval (clamp crossing).
  if r0 == r1: return None
  step = 1 if r1 > r0 else -1; x = x0; total = 0
  pf = pl = -1; r = r0
  while True:
    line = get(r)
    if r == r0 or r == r1:
      line = line.replace(b'S', b'.').replace(b'G', b'.')
    first = line.find(46); last = line.rfind(46)
    if last < 0: return -1
    if line.find(35, first, last) >= 0: return None
    if r != r0:
      if last < pf or first > pl: return -1
      y = first if x < first else (last if x > last else x)
      total += abs(y - x) + 1; x = y
    pf, pl = first, last
    if r == r1: return total + abs(x1 - x)
    r += step

def solve_one(data, lo, R, C):
  W = C + 1; hi = lo + R * W
  s = data.find(83, lo, hi) - lo; goal = data.find(71, lo, hi) - lo
  sr, sc = divmod(s, W); gr, gc = divmod(goal, W)
  h0 = abs(sr - gr) + abs(sc - gc)
  if h0 == 1: return 1
  if data.find(35, lo, hi) < 0: return h0
  cells = R * C; density = 9
  if cells >= 512:
    samp = data[lo:hi:37]
    density = samp.count(35) / max(1, len(samp) - samp.count(10))
    if density >= 0.20:
      ans = iproj(lambda r: data[lo + r * W:lo + r * W + C], sr, sc, gr, gc)
      if ans is not None: return ans
      ans = iproj(lambda c: data[lo + c:hi:W], sc, sr, gc, gr)
      if ans is not None: return ans
  if 0.35 <= density < 9 and (sr & 1) == (gr & 1) and (sc & 1) == (gc & 1):
    pc = (sc & 1) ^ 1; lattice = True
    for r in range((sr & 1) ^ 1, R, 2):
      seg = data[lo + r * W + pc:lo + r * W + C:2]
      if seg.count(35) != len(seg): lattice = False; break
    if lattice: return room_bfs(data, lo, R, C, sr, sc, gr, gc, h0)
  g = bytearray(W + R * W + W)
  g[W:W + R * W] = data[lo:hi].translate(T01)
  s += W; goal += W
  if not (g[s - W] or g[s + W] or g[s - 1] or g[s + 1]) or \
     not (g[goal - W] or g[goal + W] or g[goal - 1] or g[goal + 1]):
    return -1
  def run_bitset(cap):
    if W % 2 == 1:
      return bitset_bfs(g, W, s, goal, cap, h0)
    W2 = C + 2
    g2 = bytearray(b'\x00' * W2 +
                   data[lo:hi].replace(b'\n', b'\n\n').translate(T01) +
                   b'\x00' * W2)
    return bitset_bfs(g2, W2, (sr + 1) * W2 + sc,
                      (gr + 1) * W2 + gc, cap, h0)
  if density < 0.25:
    if h0 >= 20:
      ans = greedy(g, W, s, goal, sr, sc, gr, gc, h0)
      if ans is not None: return ans
    if cells >= 10000:
      ans = scanline(g, W, goal, s, 1500)
      if ans is not None: return ans
    ans = run_bitset(2000 + h0)
    if ans is not None: return ans
    return level_bfs(g, W, s, goal)
  if density < 9:
    if cells >= 10000:
      ans = scanline(g, W, goal, s, 60)
      if ans is not None: return ans
    ans = level_bfs(bytearray(g), W, s, goal, 48)
    if ans is not None: return ans
    ans = run_bitset(2500 + h0)
    if ans is not None: return ans
  return level_bfs(g, W, s, goal)

def main():
  in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
  out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
  name = os.listdir(in_dir)[0]
  data = open(os.path.join(in_dir, name), 'rb').read()
  i = data.find(10); t = int(data[:i]); i += 1; out = []
  for _ in range(t):
    j = data.find(10, i); sp = data.find(32, i, j)
    R = int(data[i:sp]); C = int(data[sp + 1:j]); lo = j + 1
    out.append(str(solve_one(data, lo, R, C)))
    i = lo + R * (C + 1)
  open(os.path.join(out_dir,
       name[:-3] + '.out' if name.endswith('.in') else name + '.out'),
       'w').write('\n'.join(out) + '\n')

main()
