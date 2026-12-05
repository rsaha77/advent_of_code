import sys
from collections import deque
from pathlib import Path

def read_lines(fn="in.txt"):
  f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(fn)
  return [ln.strip() for ln in f.read_text().splitlines() if ln.strip()]

def press(curr, b):
  b = b.strip('[]')
  if b.isdigit():
    nxt = curr * 10 + int(b)
  elif b[0] == '*':
    nxt = curr * int(b[1:])
  elif b[0] == '/':
    nxt = curr // int(b[1:])
  elif '->' in b:
    a, r = b.split('->')
    nxt = int(str(curr).replace(a, r))
  elif b == 'oct':
    nxt = int(oct(curr)[2:])
  elif b == 'bksp':
    nxt = curr // 10
  else:
    return curr
  return nxt if len(str(nxt)) <= 4 else 0

def solve(buttons, max_presses=None):
  seen = {0}
  q = deque([(0, 0)])  # (value, presses)
  while q:
    curr, depth = q.popleft()
    if max_presses and depth >= max_presses:
      continue
    for b in buttons:
      nxt = press(curr, b)
      if nxt not in seen:
        seen.add(nxt)
        q.append((nxt, depth + 1))
  return sum(seen)

buttons = read_lines()[0].split()
print("p1:", solve(buttons, max_presses=3))
print("p2:", solve(buttons))