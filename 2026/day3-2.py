lines = []
with open("day3.txt") as f:
  lines = f.read().splitlines()

h = len(lines)
w = len(lines[0])
trees = [[j == "#" for j in line] for line in lines]
count = 0
for y in range(h):
  for x in range(w):
    if trees[y][x]:
      """
      (x,           y)
      (x + dx,      y + dy)
      (x + dx - dy, y + dy + dx)
      (x - dy,      y + dx)
      """
      for dx in range(1, min(w - x, h - y)):
        dy = 0
        while y + dy + dx < h and x - dy >= 0:
          if (trees[y + dy][x + dx] and
              trees[y + dy + dx][x + dx - dy] and
              trees[y + dx][x - dy]):
            count += 1
          dy += 1
print(count)