lines = []
with open("day2.txt") as f:
  lines = f.read().splitlines()

colors = "roygbv"
color_map = {}
for i in range(len(colors)):
  color_map[colors[i]] = i


path = [color_map[i] for i in lines[0]]

counts = [0] * 6
for p in path: counts[p] += 1
total = counts[0] * 6
last = 0
for i in range(5, 0, -1):
  if counts[i]:
    total += (i - last + 6) % 6
    total += (counts[i] - 1) * 6
    last = i
print(total)