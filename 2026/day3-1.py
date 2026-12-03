lines = []
with open("day3.txt") as f:
  lines = f.read().splitlines()

h = len(lines)
w = len(lines[0])
count = 0
for y in range(h):
  for x in range(w):
    if lines[y][x] == "#":
      for i in range(1, min(w - x, h - y)):
        if (lines[y][x + i] == "#" and
            lines[y + i][x] == "#" and
            lines[y + i][x + i] == "#"):
          count += 1
print(count)