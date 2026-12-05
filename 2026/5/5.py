import sys

sys.setrecursionlimit(20000)

with open("5.txt", "r") as f:
  buttons = [btn.replace("[", "").replace("]", "") for btn in f.read().split()]

def press_btn(val, btn):
  if btn == "oct":
    return int(format(val, "o"))
  if btn == "bksp":
    return 0 if len(str(val)) == 1 else int(str(val)[:-1])
  if btn.startswith("*"):
    return val * int(btn[1:])
  if btn.startswith("/"):
    return val // int(btn[1:])
  if "->" in btn:
    a, b = btn.split("->")
    return int(str(val).replace(a, b))
  return int(btn if val == 0 else str(val) + btn)

numbers = set()

for b1 in buttons:
  v1 = press_btn(0, b1)
  numbers.add(v1)
  for b2 in buttons:
    v2 = press_btn(v1, b2)
    numbers.add(v2)
    for b3 in buttons:
      v3 = press_btn(v2, b3)
      numbers.add(v3)

print("Part 1:", sum(numbers))


numbers = set()

def helper(val):
  if val in numbers:
    return
  numbers.add(val)
  for b in buttons:
    nxt = press_btn(val, b)
    if nxt <= 9999:
      helper(nxt)

helper(0)
print("Part 2:", sum(numbers))
