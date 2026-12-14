import os
# Exact grid shortest path: offset parse, certificates, sampled dispatch,
# greedy / checkerboard bitset / interval projection / lattice / level BFS.
# Board 0/1 (1=unseen open), zero pad rows, LF separator is the right wall.
T01 = bytes.maketrans(b'.SG#\n', b'\x01\x01\x01\x00\x00')
T1A = bytes.maketrans(b'\x00\x01', b'01')

def level_bfs(g, W, s, goal, probe=False):
  # probe: None at layer 48 if frontier wide (caller runs bitset BFS).
  g[s] = 0; frontier = [s]; d = 0
  while frontier:
    if probe and d >= 48:
      if len(frontier) >= 6: return None
      probe = False
    if len(frontier) == 1:
      p = frontier[0]
      while True:
        cnt = 0; last = -1
        n = p - W
        if g[n]: cnt += 1; last = n
        n = p + W
        if g[n]: cnt += 1; last = n
        n = p - 1
        if g[n]: cnt += 1; last = n
        n = p + 1
        if g[n]: cnt += 1; last = n
        if cnt == 0: return -1
        if cnt > 1: frontier = [p]; break
        if last == goal: return d + 1
        g[last] = 0; d += 1; p = last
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

def twostep_bfs(g, W, s, goal):
  # Lattice maze: rooms share S parity, pillars all walls (pre-verified).
  g[s] = 0; frontier = [s]; d = 0; W2 = 2 * W
  while frontier:
    if len(frontier) == 1:
      p = frontier[0]
      while True:
        cnt = 0; last = -1
        if g[p - W] and g[p - W2]: cnt += 1; last = p - W2
        if g[p + W] and g[p + W2]: cnt += 1; last = p + W2
        if g[p - 1] and g[p - 2]: cnt += 1; last = p - 2
        if g[p + 1] and g[p + 2]: cnt += 1; last = p + 2
        if cnt == 0: return -1
        if cnt > 1: frontier = [p]; break
        if last == goal: return 2 * (d + 1)
        g[last] = 0; d += 1; p = last
    d += 1; nxt = []; ap = nxt.append
    for p in frontier:
      if g[p - W]:
        n = p - W2
        if g[n]: g[n] = 0; ap(n)
      if g[p + W]:
        n = p + W2
        if g[n]: g[n] = 0; ap(n)
      if g[p - 1]:
        n = p - 2
        if g[n]: g[n] = 0; ap(n)
      if g[p + 1]:
        n = p + 2
        if g[n]: g[n] = 0; ap(n)
    if not g[goal]: return 2 * d
    frontier = nxt
  return -1

def greedy(g, W, s, goal, sr, sc, gr, gc, h0):
  # Monotone DFS: reaching G proves answer == h0. rr/cc = remaining axes.
  g = bytearray(g); g[s] = 0; stack = [s]; moves = []
  dr = W if gr > sr else -W; dc = 1 if gc > sc else -1
  rr = abs(gr - sr); cc = abs(gc - sc); cap = 6 * h0 + 100; steps = 0
  while stack:
    p = stack[-1]
    if p == goal: return h0
    steps += 1
    if steps > cap: return None
    first, second = (dr, dc) if rr >= cc else (dc, dr)
    moved = False
    for step in (first, second):
      if step == dr:
        if rr == 0: continue
      elif cc == 0: continue
      n = p + step
      if g[n]:
        g[n] = 0; stack.append(n); moves.append(step)
        if step == dr: rr -= 1
        else: cc -= 1
        moved = True; break
    if not moved:
      stack.pop()
      if moves:
        if moves.pop() == dr: rr += 1
        else: cc += 1
  return None

def bitset_bfs(g, W, s, goal, cap):
  # Half-width checkerboard bitset BFS (W odd, bit j of A[b] = cell 2j+b).
  # F = reachable in exactly d steps; same-colour F monotone, a repeat
  # proves unreachable (checked every 8 same-colour layers).
  m = W // 2
  A = [int(g[0::2][::-1].translate(T1A), 2),
       int(g[1::2][::-1].translate(T1A), 2)]
  b = s & 1; F = 1 << (s // 2)
  gb = goal & 1; gbit = 1 << (goal // 2); d = 0
  prev = None; same = 0
  while True:
    if b == gb and F & gbit: return d
    if d > cap: return None
    if b == (s & 1):
      same += 1
      if same % 8 == 0:
        if F == prev: return -1
        prev = F
    U = F | (F << (m + b))
    F = (U | (U >> (m + 1 - b))) & A[1 - b]
    b ^= 1; d += 1
    if not F: return -1

def iproj(get, r0, x0, r1, x1):
  # Exact if every line r0..r1 has one open interval (clamp crossing).
  # Returns answer, -1 (disjoint/walled line), or None (not intervals).
  if r0 == r1: return None
  step = 1 if r1 > r0 else -1; x = x0; total = 0
  pf = pl = -1; r = r0
  while True:
    line = get(r)
    first = line.find(46); last = line.rfind(46)
    if r == r0 or r == r1:
      for ch in (83, 71):
        i = line.find(ch)
        if i >= 0:
          if first < 0 or i < first: first = i
          if i > last: last = i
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
  a, b = (sc, gc) if sc < gc else (gc, sc)
  a2, b2 = (sr, gr) if sr < gr else (gr, sr)
  if data.find(35, lo + sr * W + a, lo + sr * W + b + 1) < 0 and \
     data[lo + gc:hi:W].find(35, a2, b2 + 1) < 0: return h0
  if data[lo + sc:hi:W].find(35, a2, b2 + 1) < 0 and \
     data.find(35, lo + gr * W + a, lo + gr * W + b + 1) < 0: return h0
  cells = R * C; density = None
  if cells >= 2000:
    samp = data[lo:hi:37]
    d1 = samp.count(35) / max(1, len(samp) - samp.count(10))
    samp = data[lo + 19:hi:43]
    d2 = samp.count(35) / max(1, len(samp) - samp.count(10))
    if 0.18 < d1 < 0.38 or (d1 < 0.25) != (d2 < 0.25) or \
       (d1 < 0.38) != (d2 < 0.38):
      # exact walls via ASCII popcount ('.'/S/G=4, '#'=3, LF=2)
      density = (4 * cells + 2 * R -
                 int.from_bytes(data[lo:hi], 'little').bit_count()) / cells
    else:
      density = d1
    if density >= 0.20:
      ans = iproj(lambda r: data[lo + r * W:lo + r * W + C], sr, sc, gr, gc)
      if ans is not None: return ans
      ans = iproj(lambda c: data[lo + c:hi:W], sc, sr, gc, gr)
      if ans is not None: return ans
  g = bytearray(W + R * W + W)
  g[W:W + R * W] = data[lo:hi].translate(T01)
  s += W; goal += W
  if not (g[s - W] or g[s + W] or g[s - 1] or g[s + 1]) or \
     not (g[goal - W] or g[goal + W] or g[goal - 1] or g[goal + 1]):
    return -1
  def run_bitset(cap):
    if W % 2 == 1:
      return bitset_bfs(g, W, s, goal, cap)
    W2 = C + 2
    g2 = bytearray(b'\x00' * W2 +
                   data[lo:hi].replace(b'\n', b'\n\n').translate(T01) +
                   b'\x00' * W2)
    return bitset_bfs(g2, W2, (sr + 1) * W2 + sc,
                      (gr + 1) * W2 + gc, cap)
  if density is not None and density < 0.25:
    if h0 >= 20:
      ans = greedy(g, W, s, goal, sr, sc, gr, gc, h0)
      if ans is not None: return ans
    ans = run_bitset(2000 + h0)
    if ans is not None: return ans
    return level_bfs(g, W, s, goal)
  if density is not None and density >= 0.35 and \
     (sr & 1) == (gr & 1) and (sc & 1) == (gc & 1):
    pc = (sc & 1) ^ 1; lattice = True
    for r in range((sr & 1) ^ 1, R, 2):
      seg = data[lo + r * W + pc:lo + r * W + C:2]
      if seg.count(35) != len(seg): lattice = False; break
    if lattice: return twostep_bfs(g, W, s, goal)
  if density is not None:
    ans = level_bfs(bytearray(g), W, s, goal, probe=True)
    if ans is not None: return ans
    ans = run_bitset(2500 + h0)
    if ans is not None: return ans
  return level_bfs(g, W, s, goal)

def main():
  in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
  out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
  name = os.listdir(in_dir)[0]
  with open(os.path.join(in_dir, name), 'rb') as fh: data = fh.read()
  i = data.find(10); t = int(data[:i]); i += 1; out = []
  for _ in range(t):
    j = data.find(10, i); sp = data.find(32, i, j)
    R = int(data[i:sp]); C = int(data[sp + 1:j]); lo = j + 1
    out.append(str(solve_one(data, lo, R, C)))
    i = lo + R * (C + 1)
  out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
  with open(os.path.join(out_dir, out_name), 'w') as fh:
    fh.write('\n'.join(out) + '\n')

main()
