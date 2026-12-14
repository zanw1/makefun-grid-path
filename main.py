import os

# Hybrid exact grid shortest-path solver.
# Per grid, by wall density:
#   low density  -> greedy monotone DFS (proves answer == Manhattan distance
#                   when it reaches G; bounded waste when it fails), then
#                   whole-grid bigint bitset BFS (frontier dilation),
#                   with a level cap that falls back to plain BFS;
#   high density -> level-by-level BFS over one flat padded bytearray.
# Visited cells are marked by overwriting them with the wall byte.

TRANS = bytes(48 if i == 35 else 49 for i in range(256))  # '#'->'0', else '1'
TRANS01 = bytes(0 if i == 35 else 1 for i in range(256))  # '#'->0, else 1


def level_bfs(g, W, s, goal):
    # g is a 0/1 board (1 = unseen open, 0 = wall or visited).
    # A singleton frontier walks its corridor without per-level lists.
    g[s] = 0
    frontier = [s]
    d = 0
    while frontier:
        if len(frontier) == 1:
            p = frontier[0]
            while True:
                cnt = 0
                last = -1
                n = p - W
                if g[n]:
                    cnt += 1
                    last = n
                n = p + W
                if g[n]:
                    cnt += 1
                    last = n
                n = p - 1
                if g[n]:
                    cnt += 1
                    last = n
                n = p + 1
                if g[n]:
                    cnt += 1
                    last = n
                if cnt == 0:
                    return -1
                if cnt > 1:
                    frontier = [p]
                    break
                if last == goal:
                    return d + 1
                g[last] = 0
                d += 1
                p = last
        d += 1
        nxt = []
        ap = nxt.append
        for p in frontier:
            n = p - W
            if g[n]:
                if n == goal:
                    return d
                g[n] = 0
                ap(n)
            n = p + W
            if g[n]:
                if n == goal:
                    return d
                g[n] = 0
                ap(n)
            n = p - 1
            if g[n]:
                if n == goal:
                    return d
                g[n] = 0
                ap(n)
            n = p + 1
            if g[n]:
                if n == goal:
                    return d
                g[n] = 0
                ap(n)
        frontier = nxt
    return -1


def greedy_monotone(g, W, s, goal, sr, sc, gr, gc, h0):
    # DFS using only moves that shrink the Manhattan distance to G.
    # Reaching G proves the answer is h0. Returns h0 or None (fallback).
    # Works on a copy: visited marking must not destroy the caller's grid.
    g = bytearray(g)
    g[s] = 35
    stack = [s]
    dr = W if gr > sr else -W
    dc = 1 if gc > sc else -1
    cap = 6 * h0 + 100
    steps = 0
    while stack:
        p = stack[-1]
        if p == goal:
            return h0
        steps += 1
        if steps > cap:
            return None
        r, c = divmod(p, W)
        if abs(gr - r) >= abs(gc - c):
            order = (dr, dc)
        else:
            order = (dc, dr)
        moved = False
        for step in order:
            if step == dr and r == gr:
                continue
            if step == dc and c == gc:
                continue
            n = p + step
            if g[n] != 35:
                g[n] = 35
                stack.append(n)
                moved = True
                break
        if not moved:
            stack.pop()
    return None


def bitset_bfs(g, W, s, goal, level_cap):
    # Frontier dilation on one big integer: bit (n-1-i) is padded cell i,
    # so +/-1 and +/-W shifts are the four neighbours (border bits are 0
    # in avail, which also stops row wrap). Returns None past level_cap.
    n = len(g)
    avail = int(bytes(g).translate(TRANS), 2)
    frontier = 1 << (n - 1 - s)
    goal_bit = 1 << (n - 1 - goal)
    avail ^= frontier
    d = 0
    while frontier:
        d += 1
        if d > level_cap:
            return None
        frontier = ((frontier << 1) | (frontier >> 1)
                    | (frontier << W) | (frontier >> W)) & avail
        if frontier & goal_bit:
            return d
        avail ^= frontier
    return -1


def solve_case(R, C, rows):
    W = C + 2
    wall = b'#' * W
    g = bytearray(b''.join([wall] + [b'#' + r + b'#' for r in rows] + [wall]))
    s = g.find(83)
    goal = g.find(71)
    sr, sc = divmod(s, W)
    gr, gc = divmod(goal, W)
    h0 = abs(sr - gr) + abs(sc - gc)
    if h0 == 1:
        return 1
    # Sealed start or goal: no step out / in at all.
    if (g[s - W] == 35 and g[s + W] == 35 and g[s - 1] == 35 and g[s + 1] == 35) or \
       (g[goal - W] == 35 and g[goal + W] == 35 and g[goal - 1] == 35 and g[goal + 1] == 35):
        return -1
    cells = R * C
    if cells >= 2000:
        # Wall density of the unpadded grid (border bytes subtracted).
        density = (g.count(35) - 2 * W - 2 * R) / cells
        if density < 0.25:
            if h0 >= 20:
                ans = greedy_monotone(g, W, s, goal, sr, sc, gr, gc, h0)
                if ans is not None:
                    return ans
            ans = bitset_bfs(g, W, s, goal, 2000 + h0)
            if ans is not None:
                return ans
    return level_bfs(bytearray(bytes(g).translate(TRANS01)), W, s, goal)


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as fh:
        data = fh.read()
    tok = data.split()
    t = int(tok[0])
    i = 1
    out = []
    for _ in range(t):
        R = int(tok[i])
        C = int(tok[i + 1])
        i += 2
        rows = tok[i:i + R]
        i += R
        out.append(str(solve_case(R, C, rows)))
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open(os.path.join(out_dir, out_name), 'w') as fh:
        fh.write('\n'.join(out) + '\n')


main()
