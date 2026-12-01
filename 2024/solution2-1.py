lines = list(line for line in open("2024/input2.txt").read().split("\n"))

def get_sign(n):
  if n > 0:
    return 1
  if n < 0:
    return -1
  return 0

def is_safe(report):
  dir = get_sign(report[1] - report[0])
  if dir == 0:
    return False
  for i in range(len(report) - 1):
    diff = report[i + 1] - report[i]
    if abs(diff) > 3 or get_sign(diff) != dir:
      return False
  return True

print(sum(1 for report in lines if is_safe(list(int(i) for i in report.split(" ")))))