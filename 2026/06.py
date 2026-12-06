import sys
from collections import defaultdict, deque
from pathlib import Path

HV_DIR = [(0,1),(0,-1),(1,0),(-1,0)]

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]

def ins(r, c, R, C):
  return 0 <= r < R and 0 <= c < C

def parse_graph(lines):
  adj = defaultdict(set)
  for ln in lines:
    a, rest = ln.split('-', 1)
    a = int(a)
    for b in map(int, rest.split(',')):
      adj[a].add(b)
      adj[b].add(a)
  return adj

def find_corners(adj):
  return [n for n in adj if len(adj[n]) == 2]

def assign_grid_coords(adj, side): #lay the nodes in grid structure
  s = find_corners(adj)[0]
  n1, n2 = sorted(adj[s])
  pos = {s: (0,0), n1: (0,1), n2: (1,0)}
  q = deque([s, n1, n2])
  while q:
    u = q.popleft()
    r, c = pos[u]
    for v in adj[u]:
      if v in pos:
        continue
      for dr, dc in HV_DIR:
        nr, nc = r+dr, c+dc
        if not ins(nr,nc,side,side):
          continue
        if any(pos[k] == (nr,nc) for k in pos):
          continue
        if all(abs(pos[w][0]-nr)+abs(pos[w][1]-nc)==1 for w in adj[v] if w in pos):
          # node v's neigbours must be at distance of 1 from v
          pos[v] = (nr, nc)
          q.append(v)
          break
  return pos

def grid_center(pos, side):
  rpos = {(r,c): n for n,(r,c) in pos.items()}
  return rpos[side//2, side//2]

def find_orientation(pos, targets):
  # try all 8 orientations.. 4rotations * 2flip, pin node 1, verify with 2,3
  for sx in (1,-1):
    for sy in (1,-1):
      for flip in (0,1):
        r1, c1 = pos[1]
        p = (c1, r1) if flip else (r1, c1)
        ox, oy = targets[1][0] - sx * p[0], targets[1][1] - sy * p[1]
        ok = True
        for n in (2,3):
          rn, cn = pos[n]
          p = (cn, rn) if flip else (rn, cn)
          if (sx * p[0] + ox, sy * p[1] + oy) != targets[n]:
            ok = False
            break
        if ok:
          return sx, sy, flip, ox, oy

def apply_transform(pos, node, sign_x, sign_y, flip, offset_x, offset_y):
  r, c = pos[node]
  if flip:
    r, c = c, r
  return sign_x * r + offset_x, sign_y * c + offset_y

adj = parse_graph(read_lines())
side = int(len(adj) ** 0.5)
pos = assign_grid_coords(adj, side)
print("p1:", grid_center(pos, side))

TARGET = {1:(47,30), 2:(29,59), 3:(56,35)}
sx, sy, flip, ox, oy = find_orientation(pos, TARGET)
x, y = apply_transform(pos, 2026, sx, sy, flip, ox, oy)
print("p2:", f"{x},{y}")
