import re
from word2number import w2n
data = open("in.txt").readlines();

sum = 0

# for i in data:
#   find = re.findall(r'\d+', i)
#   nums = [find[0][0], find[-1][-1]]
#   num = int(''.join(nums))
#   sum += num

# print(sum)

units = [
        "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
        "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
        "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

for i in data: 
  find = re.findall(r'\d+', i)
  new = []
  for k in units:
    results = re.search(k, i)
    if (results):
      find.append(k)
  for k in find:
    if k.isdigit():
      new.append(k)
    else:
      new.append(w2n.word_to_num(k))

  print(new)
  nums = [new[0][0], new[0][-1]]
  num = int(''.join(nums))
  sum += num
print(sum)

