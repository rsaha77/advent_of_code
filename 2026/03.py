import sys
from pathlib import Path

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]

def ins(r, c, R, C):
  return 0 <= r < R and 0 <= c < C

G = read_lines()
R, C = len(G), len(G[0])
p1 = 0
for r in range(R):
  for c in range(C):
    if G[r][c] == '#':
      for sz in range(1, R):
        if ins(r+sz,c+sz,R,C):
          if G[r+sz][c] == '#' and G[r][c+sz] == '#' and G[r+sz][c+sz] == '#':
            p1 += 1

def rotate_and_check(r,c,p,q,R,C):
  r1, c1 = r, c
  r2, c2 = p, c
  r3, c3 = r, q
  r4, c4 = p, q
  while c1 < C:
    if ins(r1,c1,R,C) and ins(r2,c2,R,C) and ins(r3,c3,R,C) and ins(r4,c4,R,C):
      if G[r1][c1] == '#' and G[r2][c2] == '#' and G[r3][c3] == '#' and G[r4][c4] == '#':
        seen.add(tuple(sorted(((r1, c1), (r2, c2), (r3, c3), (r4, c4)))))
    c1 += 1
    c4 -= 1
    r2 -= 1
    r3 += 1

seen = set()
for r in range(R):
  for c in range(C):
      for sz in range(1, R):
        p = r+sz
        q = c+sz
        if ins(p,q,R,C):
          rotate_and_check(r,c,p,q,R,C)

print("p1:", p1)
print("p2:", len(seen))
