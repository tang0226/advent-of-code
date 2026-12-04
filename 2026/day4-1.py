barcodes = []
with open("day4.txt") as f:
  barcodes = f.read().splitlines()

total = 0
for barcode in barcodes:
  found = False
  for i in range(1, len(barcode)):
    valid = True
    for m in range(i):
      c = ""
      for j in range(m, len(barcode), i):
        if c == "":
          if barcode[j] != "?": c = barcode[j]
        elif barcode[j] != c and barcode[j] != "?":
          valid = False
          break
      if not valid: break
    if valid:
      found = True
      total += i
      break
  if not found: total += len(barcode)

print(total)