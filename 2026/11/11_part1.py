with open("11.txt", "r") as f:
  inp = f.read().splitlines()

location_id = 2026
program = []

for line in inp:
  if "if" in line:
    left, right = line.split("if")
    _, cond, num = right.split()
    condition = {"cond": cond, "num": int(num)}
  else:
    left = line
    condition = None
  left_parts = left.split()
  if "+" in left_parts:
    program.append({"op": "add", "num": int(left_parts[4]), "cond": condition})
  else:
    program.append({"op": "sub", "num": int(left_parts[2]), "cond": condition})

for line in program:
  op, num, cond = line["op"], line["num"], line["cond"]
  if cond is not None:
    cmp, cmp_num = cond["cond"], cond["num"]
    passed = (location_id < cmp_num) if cmp == "<" else (location_id > cmp_num)
    if not passed:
      continue

  if op == "add":
    location_id += num
  else:
    location_id = num - location_id
    
print("Part 1:", location_id)
