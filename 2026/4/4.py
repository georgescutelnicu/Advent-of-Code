with open("4.txt", "r") as f:
  barcodes = f.read().split()

def min_instructions(barcode):
  k = 0
  while True:
    d = {}
    k += 1
    for i, c in enumerate(barcode):
      if c == "?":
        continue
      if i % k in d and d[i % k] != c:
        break
      d[i % k] = c
    else:
      return k

part1 = sum(min_instructions(b) for b in barcodes)
part2 = min_instructions("".join(barcodes))

print("Part 1:", part1)
print("Part 2:", part2)
