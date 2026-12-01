
total = 0

for i, x in enumerate(open("in.txt")):
  group = x.strip().split(": ")[1].split("; ")
  power = {"red": 0, 
           "green": 0, 
           "blue": 0}
  for g in group:
    colors = {"red": 0, 
              "green": 0, 
              "blue": 0}
    for element in g.split(", "):
      a, b = element.split()
      colors[b] = int(a)
    # if colors["red"] > 12 or colors["green"] > 13 or colors["blue"] > 14:
    #   break
    for k in power:
      power[k] = max(power[k], colors[k])
  # else:
  #   total += i + 1

  total += power["red"] * power["green"] * power["blue"]
  
print(total)