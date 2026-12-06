with open("6.txt", "r") as f:
  lights = f.read().split()

connections = {}

for light in lights:
  head, conn = light.split("-")
  head = int(head)
  conn = [int(c) for c in conn.split(",")]
  if head not in connections:
    connections[head] = set()
  for c in conn:
    if c not in connections:
      connections[c] = set()
    connections[head].add(c)
    connections[c].add(head)

while len(connections) != 1:
  outer_lights = []
  for head, conn in connections.items():
    if len(conn) < 4:
      outer_lights.append(head)
  for light in outer_lights:
    conn = set(connections[light])
    del connections[light]
    for c in conn:
      connections[c].remove(light)
         
print("Part 1:", list(connections)[0])
