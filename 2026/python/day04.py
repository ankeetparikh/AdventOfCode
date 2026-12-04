from collections import defaultdict

def solve(filename):
  with open(filename) as f:
    contents = f.read()

  def get(txt):
    for L in range(1, len(txt) + 1):
      d = ['?'] * L
      for i, c in enumerate(txt):
        if d[i % L] == '?': d[i % L] = c
        if c != '?' and c != d[i % L]: break
      else: return L

  lines = contents.split("\n")
  print("Part 1:", sum(get(line) for line in lines) )

  full = contents.replace("\n", "")
  print("Part 2:", get(full))

solve('../inputs/day04_sample.txt')
solve('../inputs/day04_actual.txt')