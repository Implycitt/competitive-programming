data = open("in.txt").read().splitlines()[0]

text = 'roygbv'
dist_map = [[6, 1, 2, 3, 4, 5],
            [5, 6, 1, 2, 3, 4],
            [4, 5, 6, 1, 2, 3],
            [3, 4, 5, 6, 1, 2],
            [2, 3, 4, 5, 6, 1],
            [1, 2, 3, 4, 5, 6]]
pos_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def part1():
  distance = 0
  curr = 'r'
  next_node = ''
  for instruction in data:
    next_node = instruction
    distance += dist_map[pos_map[curr]][pos_map[next_node]]
    curr = next_node
  print(distance)

def part2():
  rev_list = ['r', 'v', 'b', 'g', 'y', 'o']
  order = {char: index for index, char in enumerate(rev_list)}
  sort = sorted(data, key=lambda x: order[x])

  distance = 0
  curr = 'r'
  next_node = ''
  for instruction in sort:
    next_node = instruction
    distance += dist_map[pos_map[curr]][pos_map[next_node]]
    curr = next_node
  print(distance)

if __name__ == "__main__":
  part1()
  part2()