inst = ""
with open("day5.txt") as f:
  inst = f.readline().strip()

inst = inst[1 : -1].split("] [")
print(inst)
nums = set()
curr_nums = set([0])
next_nums = set()
last_sum = 0
while True:
  next_nums.clear()
  for n in curr_nums:
    for i in inst:
      next = n
      if i[0] == "*":
        next *= int(i[1])
      elif i[0] == "/":
        next //= int(i[1])
      elif i[1:3] == "->":
        next = int(str(n).replace(i[0], i[3]))
      elif i == "oct":
        next = int(oct(n)[2:])
      elif i == "bksp":
        next //= 10
      else:
        next = n * 10 + int(i)
      if next < 10000:
        next_nums.add(next)
  for n in next_nums:
    nums.add(n)
  if sum(nums) == last_sum:
    break
  curr_nums = next_nums.copy()
  last_sum = sum(nums)
print(sum(nums))