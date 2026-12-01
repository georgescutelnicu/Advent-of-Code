with open("1.txt", "r") as f:
  inp = [int(x) for x in f.read().split()]

most_common = 1
least_common = 1
freq = {}

for n in inp:
  freq[n] = freq.get(n, 0) + 1

freq = sorted(freq.items(), key=lambda x: (x[1], x[0]), reverse=True)

for i in range(3):
  most_common *= freq[i][0]
  least_common *= freq[-(i+1)][0]

print(most_common)
print(least_common)
