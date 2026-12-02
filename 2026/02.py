import sys
from pathlib import Path
from itertools import pairwise

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]

CYCLE = "roygbv"
POS = {c: i for i, c in enumerate(CYCLE)}


def dist(src, tgt):
  return (POS[tgt] - POS[src]) % 6 or 6


def get_p1(prog):
  return sum(dist(a, b) for a, b in pairwise('r' + prog))


def get_p2(prog):
  order = "rvbgyo"
  return get_p1(''.join(sorted(prog, key=order.index)))


prog = read_lines()[0]
print("p1:", get_p1(prog))
print("p2:", get_p2(prog))
