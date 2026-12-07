import sys
import numpy as np
from collections import defaultdict
from pathlib import Path

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]

def parse(lines):
  rules = defaultdict(list)
  for ln in lines:
    name, rest = ln.split(' is ', 1)
    if rest.startswith('at '):
      x, y = map(int, rest[3:].split(','))
      rules[name].append(('at', x, y))
    elif rest.startswith('between '):
      a, b = rest[8:].split(' and ')
      rules[name].append(('between', a, b))
    else:
      off, dep = rest.split(' from ')
      dx, dy = map(int, off.split(','))
      rules[name].append(('offset', dx, dy, dep))
  return rules

def resolve(rules, target):
  pick = {}
  for name, defs in rules.items():
    for d in defs:
      if d[0] == 'at':
        pick[name] = d
        break
  changed = True
  while changed:
    changed = False
    for name, defs in rules.items():
      if name in pick:
        continue
      for d in defs:
        deps = [d[3]] if d[0] == 'offset' else [d[1], d[2]] if d[0] == 'between' else []
        if all(dep in pick for dep in deps):
          pick[name] = d
          changed = True
          break

  cache = {}
  def calc(name):
    if name in cache:
      return cache[name]
    r = pick[name]
    if r[0] == 'at':
      cache[name] = (r[1], r[2])
    elif r[0] == 'offset':
      px, py = calc(r[3])
      cache[name] = (px+r[1], py+r[2])
    else:
      (x1,y1), (x2,y2) = calc(r[1]), calc(r[2])
      cache[name] = ((x1+x2)//2, (y1+y2)//2)
    return cache[name]

  return calc(target)

def solve_system(rules, target):
  names = set(rules.keys())
  for defs in rules.values():
    for d in defs:
      if d[0] == 'offset':
        names.add(d[3])
      elif d[0] == 'between':
        names.update([d[1], d[2]])
  idx = {v: i for i, v in enumerate(sorted(names))}
  N, M = len(idx), sum(len(d) for d in rules.values())

  A = np.zeros((M, N))
  bx, by = np.zeros(M), np.zeros(M)
  row = 0
  for name, defs in rules.items():
    for d in defs:
      if d[0] == 'at':
        A[row, idx[name]] = 1
        bx[row] = d[1]
        by[row] = d[2]
      elif d[0] == 'offset':
        A[row, idx[name]] = 1
        A[row, idx[d[3]]] = -1
        bx[row] = d[1]
        by[row] = d[2]
      else:
        A[row, idx[name]] = 2
        A[row, idx[d[1]]] = -1
        A[row, idx[d[2]]] = -1
      row += 1

  sx = np.linalg.lstsq(A, bx, rcond=None)[0]
  sy = np.linalg.lstsq(A, by, rcond=None)[0]
  i = idx[target]
  return round(sx[i]), round(sy[i])

rules = parse(read_lines())
x, y = resolve(rules, 'SHOVEL')
print("p1:", f"{x},{y}")

x, y = solve_system(rules, 'X')
print("p2:", f"{x},{y}")
