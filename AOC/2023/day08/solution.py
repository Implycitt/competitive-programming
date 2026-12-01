from math import gcd
data = open(0).read().split('\n')
steps, data = data[0], data[2:]

maps = {}
p1 = 0

for node in data:
  position, paths = node.split(" = ")
  paths = list(paths[1:-1].split(", "))
  maps[position] = paths

# currentposition = 'AAA'
currentpositions = []

for node in maps.keys():
  if node[-1] == 'A':
    currentpositions.append(node)

liststeps = []
  
for position in currentpositions:
  currentposition = position
  istrue = True
  stepping = 0
  
  while istrue:
    for step in steps:
    
      # if currentposition == 'ZZZ':
      #   break
      
      if currentposition[-1] == 'Z':
        istrue = False
        continue
        
      if step == "R":
        currentposition = maps[currentposition][1]
        # p1 += 1
        stepping += 1
        
      else:
        currentposition = maps[currentposition][0]
        # p1 += 1
        stepping += 1

  liststeps.append(stepping)

lcm = 1
for i in liststeps:
  lcm = lcm*i//gcd(lcm, i) 

# print(p1)
print(lcm)