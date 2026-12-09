import sys
from pathlib import Path
from collections import deque
from time import time
t0 = time()

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]

PIPES = {
  '|': ( True,  True, False, False),
  '-': (False, False,  True,  True),
  'F': (False,  True, False,  True),
  '7': (False,  True,  True, False),
  'L': ( True, False, False,  True),
  'J': ( True, False,  True, False),
}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
DIRS = [(-1,0),(1,0),(0,-1),(0,1)]

def valid_shapes(G, R, C, r, c):
  must, cant = set(), set()
  for d, (dr, dc) in enumerate(DIRS):
    nr, nc = r + dr, c + dc
    opp = d ^ 1
    if not (0 <= nr < R and 0 <= nc < C):
      cant.add(d)
      continue
    ch = G[nr][nc]
    if ch == '#':
      cant.add(d)
      continue
    if ch == '.':
      continue
    if PIPES[ch][opp]:
      must.add(d)
    else:
      cant.add(d)
  result = set()
  for shape, conn in PIPES.items():
    dirs = {d for d in range(4) if conn[d]}
    if must <= dirs and not (cant & dirs):
      result.add(shape)
  return result

def propagate_all(G, R, C):
  q = deque()
  for r in range(R):
    for c in range(C):
      if G[r][c] == '.':
        q.append((r, c))
  while q:
    r, c = q.popleft()
    if G[r][c] != '.':
      continue
    shapes = valid_shapes(G, R, C, r, c)
    if len(shapes) == 0:
      return False
    if len(shapes) == 1:
      G[r][c] = shapes.pop()
      for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and G[nr][nc] == '.':
          q.append((nr, nc))
  return True

def propagate_from(G, R, C, seeds):
  resolved = []
  q = deque()
  for r, c in seeds:
    for dr, dc in DIRS:
      nr, nc = r + dr, c + dc
      if 0 <= nr < R and 0 <= nc < C and G[nr][nc] == '.':
        q.append((nr, nc))
  while q:
    r, c = q.popleft()
    if G[r][c] != '.':
      continue
    shapes = valid_shapes(G, R, C, r, c)
    if len(shapes) == 0:
      return None
    if len(shapes) == 1:
      G[r][c] = shapes.pop()
      resolved.append((r, c))
      for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and G[nr][nc] == '.':
          q.append((nr, nc))
  return resolved

def trace_from(G, R, C, sr, sc):
  if G[sr][sc] not in PIPES:
    return False
  r, c, pr, pc = sr, sc, -1, -1
  while True:
    conn = PIPES[G[r][c]]
    moved = False
    for d, (dr, dc) in enumerate(DIRS):
      if not conn[d]:
        continue
      nr, nc = r + dr, c + dc
      if nr == pr and nc == pc:
        continue
      if not (0 <= nr < R and 0 <= nc < C):
        continue
      if G[nr][nc] not in PIPES:
        continue
      opp = d ^ 1
      if not PIPES[G[nr][nc]][opp]:
        continue
      pr, pc = r, c
      r, c = nr, nc
      moved = True
      break
    if not moved:
      return False
    if r == sr and c == sc:
      return True

def has_premature_loop(G, R, C, cells, dots_left):
  if dots_left == 0:
    return False
  checked = set()
  for r, c in cells:
    if (r, c) in checked or G[r][c] not in PIPES:
      continue
    checked.add((r, c))
    conn = PIPES[G[r][c]]
    deg = 0
    for d, (dr, dc) in enumerate(DIRS):
      if not conn[d]:
        continue
      nr, nc = r + dr, c + dc
      if 0 <= nr < R and 0 <= nc < C and G[nr][nc] in PIPES:
        opp = d ^ 1
        if PIPES[G[nr][nc]][opp]:
          deg += 1
    if deg == 2 and trace_from(G, R, C, r, c):
      return True
  return False

def is_single_loop(G, R, C):
  sr, sc, cnt = -1, -1, 0
  for r in range(R):
    for c in range(C):
      if G[r][c] in PIPES:
        cnt += 1
        if sr == -1:
          sr, sc = r, c
  if cnt == 0:
    return False
  r, c, pr, pc = sr, sc, -1, -1
  visited = 0
  while True:
    visited += 1
    conn = PIPES[G[r][c]]
    moved = False
    for d, (dr, dc) in enumerate(DIRS):
      if not conn[d]:
        continue
      nr, nc = r + dr, c + dc
      if nr == pr and nc == pc:
        continue
      if not (0 <= nr < R and 0 <= nc < C):
        return False
      if G[nr][nc] not in PIPES:
        return False
      opp = d ^ 1
      if not PIPES[G[nr][nc]][opp]:
        return False
      pr, pc = r, c
      r, c = nr, nc
      moved = True
      break
    if not moved:
      return False
    if r == sr and c == sc:
      break
  return visited == cnt

def solve(G, R, C, dots_left):
  best, br, bc = 7, -1, -1
  for r in range(R):
    for c in range(C):
      if G[r][c] == '.':
        n = len(valid_shapes(G, R, C, r, c))
        if n == 0:
          return False
        if n < best:
          best, br, bc = n, r, c
  if br == -1:
    return is_single_loop(G, R, C)
  for shape in valid_shapes(G, R, C, br, bc):
    backup = [row[:] for row in G]
    G[br][bc] = shape
    nd = dots_left - 1
    if has_premature_loop(G, R, C, [(br, bc)], nd):
      for i in range(R):
        G[i] = backup[i]
      continue
    res = propagate_from(G, R, C, [(br, bc)])
    if res is None:
      for i in range(R):
        G[i] = backup[i]
      continue
    nd -= len(res)
    if has_premature_loop(G, R, C, res, nd):
      for i in range(R):
        G[i] = backup[i]
      continue
    if solve(G, R, C, nd):
      return True
    for i in range(R):
      G[i] = backup[i]
  return False

def score(G, R, C):
  return sum(COST[G[r][c]] * (1 + r + 1000 * c)
    for r in range(R) for c in range(C) if G[r][c] in COST)

lines = read_lines()
G = [list(l) for l in lines]
R, C = len(G), len(G[0])

G1 = [row[:] for row in G]
propagate_all(G1, R, C)
print("p1:", score(G1, R, C))

G2 = [row[:] for row in G]
propagate_all(G2, R, C)
dots = sum(1 for r in range(R) for c in range(C) if G2[r][c] == '.')
solve(G2, R, C, dots)
print("p2:", score(G2, R, C))

print(f"time: {time()-t0:.3f}s")
