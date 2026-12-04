from collections import defaultdict
import math

data = open("in.txt").read().splitlines()

def part1():
  datahash = defaultdict(int)
  for i in data:
    datahash[i] += 1
  firstthree = [int(x) for x in (dict(sorted(datahash.items(), key=lambda item: item[1], reverse=True)[:3]))]
  print(math.prod(firstthree))

def part2():
  datahash = defaultdict(int)
  for i in data:
    datahash[i] += 1
  firstthree = [int(x) for x in (dict(sorted(datahash.items(), key=lambda item: item[1] )[:3]))]
  print(math.prod(firstthree))

if __name__ == "__main__":
  part1()
  part2()