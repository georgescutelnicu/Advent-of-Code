with open("3.txt", "r") as f:
  grid = [list(row) for row in f.read().split()]

def still_in_grid(r, c):
  return 0 <= r < len(grid) and 0 <= c < len(grid[0])

squares = 0

for r in range(len(grid)):
  for c in range(len(grid[0])):
    if grid[r][c] == "#":
      step = 1
      while True:
        _r, _c = r + step, c + step
        if not still_in_grid(_r, _c):
          break
        if grid[_r][_c] == "#" and grid[r][_c] == "#" and grid[_r][c] == "#":
          squares += 1
        step += 1

print("Part 1:", squares)


trees = []
squares_part2 = set()

for r in range(len(grid)):
  for c in range(len(grid[0])):
    if grid[r][c] == "#":
      trees.append((r, c))

for r1, c1 in trees:
  for r2, c2 in trees:
    if (r1, c1) == (r2, c2):
      continue
    dr = r2 - r1
    dc = c2 - c1
    r3, c3 = r1 + dc, c1 - dr
    r4, c4 = r2 + dc, c2 - dr
    if (still_in_grid(r3, c3) and still_in_grid(r4, c4) 
      and grid[r3][c3] == "#" and grid[r4][c4] == "#"):
        squares_part2.add(tuple(sorted([(r1, c1), (r2, c2), (r3, c3), (r4, c4)])))
  
print("Part 2:", len(squares_part2))
