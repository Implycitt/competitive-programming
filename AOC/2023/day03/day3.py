data = open("in.txt").read().splitlines()

# pset = set()
p2total = 0

for r, row in enumerate(data):
  for i, item in enumerate(row):
    # if item.isdigit() or item == ".":
    #   continue

    if item != "*":
      continue

    pset = set()

    for cr in [r-1, r, r+1]:
      for cc in[i - 1, i, i+1]:
        if cr < 0 or cr >= len(data) or cc < 0 or cc >= len(data[cr]) or not data[cr][cc].isdigit():
          continue
        while cc > 0 and data[cr][cc - 1].isdigit():
          cc -= 1
        pset.add((cr, cc))

    if len(pset) != 2:
      continue

    p1 = []

    for cr, cc in pset:
      s = ""
      while cc < len(data[cr]) and data[cr][cc].isdigit():
        s += data[cr][cc]
        cc += 1
      p1.append(int(s))

    p2total += p1[0] * p1[1]

print(p2total)