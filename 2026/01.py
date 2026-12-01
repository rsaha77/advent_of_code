import sys
from collections import Counter
from pathlib import Path
from math import prod

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]

lines = read_lines()
freq = Counter(map(int,lines))
print("p1:", prod(dict(freq.most_common(3))))
print("p2:", prod(dict(freq.most_common()[-3:])))
