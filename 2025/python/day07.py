from collections import defaultdict
def solve(filename):
  with open(filename) as f:
    contents = f.read()
  lines = contents.split("\n")
  N = len(lines)
  pos = set()
  pos.add(lines[0].index("S"))
  
  p1 = 0
  
  for i in range(1, N):
    npos = set()
    for p in pos:
      if lines[i][p] == '.':
        npos.add(p)
      else:
        p1 += 1
        npos.add(p - 1)
        npos.add(p + 1)
    pos = npos
  print("Part 1:", p1)

  pos = defaultdict(int)
  pos[lines[0].index("S")] = 1
  for i in range(1, N):
    npos = defaultdict(int)
    for p, w in pos.items():
      if lines[i][p] == '.':
        npos[p] += w
      else:
        npos[p - 1] += w;
        npos[p + 1] += w;
    pos = npos
  p2 = sum(pos.values())
  print("Part 2:", p2)


solve('../inputs/day07_sample.txt')
solve('../inputs/day07_actual.txt')