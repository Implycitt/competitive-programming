m = {}
t = 0

for index, x in enumerate(open(0)):
  if index not in m:
    m[index] = 1
  x = x.split(":")[1].strip()
  a, b = [list(map(int, k.split())) for k in x.split(" | ")]
  j = sum(q in a for q in b)
  # if j > 0:
  #   t += 2 ** (j-1)

  for n in range(index + 1, index + j + 1):
    m[n] = m.get(n, 1) + m[index]

# print(t)

print(sum(m.values()))