with open("9.txt", "r") as f:
  grid = [list(row) for row in f.read().splitlines()]

def still_in_grid(r, c):
  return 0 <= r < len(grid) and 0 <= c < len(grid[0])

directions = {
    "Up": (-1, 0),
    "Down": (1, 0),
    "Left": (0, -1),
    "Right": (0, 1),
}

reversed_directions = {
    "Up": "Down",
    "Down": "Up",
    "Left": "Right",
    "Right": "Left",
}

tiles = {
    "|": {"Up", "Down"},
    "-": {"Left", "Right"},
    "F": {"Down", "Right"},
    "7": {"Down", "Left"},
    "L": {"Up", "Right"},
    "J": {"Up", "Left"},
}

times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

microseconds = 0

while True:
  has_changed = False
  for r in range(len(grid)):
    for c in range(len(grid[0])):
      if grid[r][c] == ".":
        blocked_path = set()
        must_connect = set()
        possible_tiles = []
        for d, (dr, dc) in directions.items():
          _r, _c = r + dr, c + dc
          if not still_in_grid(_r, _c) or grid[_r][_c] == "#":
            blocked_path.add(d)
          elif grid[_r][_c] == ".":
            continue
          else:
            if reversed_directions[d] in tiles[grid[_r][_c]]:
              must_connect.add(d)
            else:
              blocked_path.add(d)
        for tile, (d1, d2) in tiles.items():
          if d1 in blocked_path or d2 in blocked_path:
            continue
          is_good = True
          for d in must_connect:
            if d != d1 and d != d2:
              break   
          else:
            possible_tiles.append(tile)
        if len(possible_tiles) == 1:
          grid[r][c] = possible_tiles[0]
          has_changed = True
  if not has_changed:
    break

for r in range(len(grid)):
  for c in range(len(grid[0])):
    if grid[r][c] in times:
      microseconds += times[grid[r][c]] * (1 + r + 1000 * c)

print("Part 1:", microseconds)
