with open("2.txt", "r") as f:
  inp = "r" + "".join(f.read().split())

waypoints = "roygbvroygbv"
colors = ["r", "o", "y", "g", "b", "v"]
patterns = {}

for c1 in colors:
  start = waypoints.index(c1) 
  for c2 in colors:
    if c1 == c2:
      patterns[(c1, c2)] = 6
      continue
    count = 0
    while True:
      count += 1
      if waypoints[start + count] == c2:
        patterns[(c1, c2)] = count
        break

print("Part 1:", sum(patterns[c1, c2] for c1, c2 in zip(inp, inp[1:])))


colors_count = {}
curr = inp[0]
dist = 0

for c in inp[1:]:
  colors_count[c] = colors_count.get(c, 0) + 1

for _ in range(len(inp)-1):
  best_color, best_dist = "", 0
  for c in colors:
    if c in colors_count and (colors_count[c] > 0) and (patterns[(curr, c)] > best_dist):
      best_color = c
      best_dist = patterns[(curr, c)]
  dist += best_dist
  curr = best_color
  colors_count[best_color] -= 1

print("Part 2:", dist)
