import sys
from pathlib import Path

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]


"""
example: seed = ab (N=2), find char_at(pos=6).

k=0 (a)b
k=1 ab-(a)
k=2 ab-a-(a)b
k=3 ab-a-ab-b(a)a

so a is at pos 6 when k=3, pos 3 when k=2, pos=2 when k = 1 and pos=0 when k=0(orig string)
"""

def char_at(seed, pos):
  N = len(seed)
  while pos >= N:
    p = pos - N
    K = int((2 * p) ** 0.5)
    while N + K * (K + 1) // 2 <= pos:
      K += 1
    prev_len = N + (K - 1) * K // 2
    j = pos - prev_len
    pos = 2 * K - 2 - j
  return seed[pos]

def solve(seed, start, length):
  return ''.join(char_at(seed, start - 1 + i) for i in range(length))

lines = read_lines()
vals = [l.split(':')[1].strip() for l in lines]
seed = vals[0]
start, length = int(vals[1]), int(vals[2])

print("p1:", solve(seed, start, length))
print("p2:", solve(seed, start + 100_000_000_000_000, length))
