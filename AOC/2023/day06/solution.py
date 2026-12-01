data = open("in.txt").readlines()

p1 = 1
p2 = 0

time = []
dist = []
listoftimes = []

for num, i in enumerate(data):
  data = i.split()
  if (num == 1):
    dist.append(data)
  else:
    time.append(data)

[time] = time
del time[0]
[dist] = dist
del dist[0]

# time = int(''.join(time)) # concat for part 2
# dist = int(''.join(dist))

for num, element in enumerate(time):
   part1 = 0
   for i in range(int(element)):
      distance = (int(element) - i) * i
      if distance > int(dist[num]):
         part1 += 1
   p1 *= part1


# for i in range(time):
#     distance = (time - i) * i 
#     if (distance > dist):
#         p2+=1

print(p1)

# print(str(p2))
