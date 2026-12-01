counts = [0] * 1000
with open('day1.txt') as fp:
  line = fp.readline().strip()
  while line:
    counts[int(line)] += 1
    line = fp.readline().strip()

c1 = (10000, -1)
c2 = (10000, -1)
c3 = (10000, -1)
for i in range(1000):
  if counts[i] == 0: continue
  if counts[i] < c1[0]:
    c3 = c2
    c2 = c1
    c1 = (counts[i], i)
  elif counts[i] < c2[0]:
    c3 = c2
    c2 = (counts[i], i)
  elif counts[i] < c3[0]:
    c3 = (counts[i], i)

print(c1[1] * c2[1] * c3[1])