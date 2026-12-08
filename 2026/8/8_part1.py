with open("8.txt", "r") as f:
  inp = f.read().split()

seed, start, size = inp[1], int(inp[4]), int(inp[-1])
step = 1

while len(seed) < (start + size):
  seed += seed[step-1:step+step-1][::-1]
  step += 1

print("Part 1:", seed[start-1:start+size-1])
