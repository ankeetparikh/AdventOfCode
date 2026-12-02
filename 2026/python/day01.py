from collections import Counter

def solve(filename):
  with open(filename) as f:
    contents = f.read()
  arr = [int(x) for x in contents.strip().split("\n")]

  p1, p2 = 1, 1
  c = Counter(arr)
  for a, b in c.most_common(3): p1 *= a
  for a, b in c.most_common()[-3:]: p2 *= a

  print("Part 1:", p1)
  print("Part 2:", p2)

solve('../inputs/day01_sample.txt')
solve('../inputs/day01_actual.txt')