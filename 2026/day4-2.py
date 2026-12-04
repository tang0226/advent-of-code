barcodes = []
with open("day4.txt") as f:
  barcodes = f.read().splitlines()

barcode = "".join(barcodes)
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
    print(i)
    break
if not found: print(len(barcode))
