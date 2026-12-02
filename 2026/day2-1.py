lines = []
with open("day2.txt") as f:
  lines = f.read().splitlines()

path = lines[0]

colors = "roygbv"
color_map = {}
for i in range(len(colors)):
  color_map[colors[i]] = i

i = 0
dist = 0
last = 0
for c in path:
  d = color_map[c] - last
  if d == 0: dist += 6
  else: dist += (d + 6) % 6
  last = color_map[c]
print(dist)