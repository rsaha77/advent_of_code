# 🎄 Advent of Code 2026 Solutions

My solutions for Advent of Code 2026 in Python. I solve fast first (results in messy code), then clean up before committing.

---

## 📝 Commit Message Style Used
- `<approach used> | <commit msg>` (if required)

---

## Solution Approaches by Day

### Day 1
- **Part 1:** Counter for freq count.
- **Part 2:** Top/bottom-N freq selection.

---

### Day 2
- **Part 1:** Modular distance on a cycle.
- **Part 2:** Reorder string to always go farthest. Order `rvbgyo` just zigzags back and forth, so we sort string with this key and go greedy!!

---

### Day 3
- **Part 1:** square detection in grid
- **Part 2:** rotate + square detection

---

### Day 4
- **Part 1:** Shortest repeating period of a string with wildcards.
- **Part 2:** same technique, one big string.

---

### Day 5
- **Part 1:** BFS over max 3 button presses
- **Part 2:** Same approach as p1 but no depth limit. We stop for chains when length of curr > 4.

---

### Day 6
- **Part 1:** BFS from a random corner to lay nodes on a grid, can find center from this grid.
- **Part 2:** Try 8 orientations (4 rotations × 2 flips), pin node 1, verify with 2 and 3. Then return coords for 2026.

---

### Day 7
- **Part 1:** DFS to fine SHOVEL's value
- **Part 2:** find X using lstsq

---

### Day 8
- **Part 1:** Backward index tracing, chase each position through reversed copies back to the seed.
- **Part 2:** Same technique, offset += 100 trillion.

---

### Day 9
- **Part 1:** Constraint propagation, we classify directions as must/can't/maybe, then eliminate invalid pipe shapes.
- **Part 2:** Backtracking with premature loop detection.. fill all tiles into one closed loop.

---

