lines = list(line.split("   ") for line in open("2024/input1.txt").read().split("\n"))
l1 = list(int(i[0]) for i in lines)
l2 = list(int(i[1]) for i in lines)
l1.sort()
l2.sort()
import math
print(sum(abs(l1[i] - l2[i]) for i in range(len(l1))))
