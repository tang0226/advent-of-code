inst = ""
with open("day5.txt") as f:
  inst = f.readline().strip()

inst = inst[1 : -1].split("] [")
print(inst)
nums = set()
for i1 in inst:
  for i2 in inst:
    for i3 in inst:
      n = 0
      for i in [i1, i2, i3]:
        if i[0] == "*":
          n *= int(i[1:])
        elif i[0] == "/":
          n //= int(i[1:])
        elif i[1:3] == "->":
          n = int(str(n).replace(i[0], i[3]))
        elif i == "oct":
          n = int(oct(n)[2:])
        elif i == "bksp":
          n //= 10
        else:
          n = n * 10 + int(i)
      nums.add(n)
print(sum(nums))