inputs, *blocks = open(0).read().split("\n\n")

inputs =  list(map(int, inputs.split(":")[1].split()))

seeds = []

for i in range(0, len(inputs), 2):
  seeds.append((inputs[i], inputs[i] + inputs[i+1]))

for block in blocks:
  ranges = []
  for line in block.splitlines()[1:]:
    ranges.append(list(map(int, line.split())))
  new = []
  # for x in seeds:
  #   for a, b, c in ranges:
  #     if b <= x < b + c:
  #       new.append(x - b + a)
  #       break
  #   else:
  #     new.append(x)

  while len(seeds) > 0:
    s, e = seeds.pop()
    for a, b, c in ranges:
      overlapstart = max(s, b)
      overlapend = min(e, b+c)
      if overlapstart < overlapend:
        new.append((overlapstart - b + a, overlapend - b + a))
        if overlapstart > s:
          seeds.append((s, overlapstart))
        if e > overlapend:
          seeds.append((overlapend, e))
        break
    else:
      new.append((s,e))

  seeds = new
  
print(min(seeds)[0])