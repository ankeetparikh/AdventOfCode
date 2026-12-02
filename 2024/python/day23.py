with open('../inputs/day23input.txt') as f:
  contents = f.read()


conn = {}
nodes = set()
for line in contents.split("\n"):
  a, b = line.split("-")
  conn[(a, b)] = conn[(b, a)] = True
  nodes.add(a)
  nodes.add(b)

p1 = 0
for a in nodes:
  for b in nodes:
    if a == b: continue
    if (a, b) not in conn: continue
    for c in nodes:
      if a == c or b == c: continue
      if (b, c) in conn and (a, c) in conn and (a[0] == 't' or b[0] == 't' or c[0] == 't'): 
        p1 += 1
p1 //= 6
print("Part 1:", p1)

from collections import defaultdict
deg = defaultdict(int)
g = defaultdict(list)
for line in contents.split("\n"):
  a, b = line.split("-")
  deg[a] += 1
  deg[b] += 1
  g[a] += [b]
  g[b] += [a]

# in my input, all nodes have a degree of 13
# so the size of the maximum clique is <= 14
def is_clique(se):
  for a in se:
    for b in se:
      if a == b: continue
      if (a, b) not in conn: return False
  return True

# check if a size 14 clique exists
for x, ne in g.items():
  if is_clique(ne + [x]):
    print("Found a clique of size 14!", v)

# check if a size 13 clique exists
# must be a node and 12 of its neighbors
p2 = ''
for x, ne in g.items():
  for i in range(len(ne)):
    se = [x] + ne[:i] + ne[i+1:]
    if is_clique(se):
      p2 = ','.join(sorted(se))
      break
print("Part 2:", p2)