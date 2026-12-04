import sys
from pathlib import Path

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]

def min_period(s):
  n = len(s)
  for p in range(1, n + 1):
    if all(len({s[i] for i in range(r, n, p) if s[i] != '?'}) <= 1 for r in range(p)):
      return p
  return n

lines = read_lines()
print("p1:", sum(min_period(l) for l in lines))
print("p2:", min_period(''.join(lines)))
