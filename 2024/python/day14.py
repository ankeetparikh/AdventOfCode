import re, operator
from functools import reduce
from collections import defaultdict

def sgn(x):
  return 0 if x == 0 else 1 if x > 0 else -1
def mod(x, M):
  x %= M
  if x < 0: x += M
  return x

with open('../inputs/day14input.txt') as f:
  contents = f.read()

X = 101
Y = 103
p1 = 0

q = defaultdict(int)
for line in contents.split("\n"):
  [px, py, vx, vy] = [int(x) for x in re.findall(r"(-?\d+)", line)]
  for i in range(100):
    px = mod(px + vx, X)
    py = mod(py + vy, Y)
  qx = px - (X // 2)
  qy = py - (Y // 2)

  if qx and qy:
    q[(sgn(qx), sgn(qy))] += 1
p1 = reduce(operator.mul, q.values())
print("Part 1:", p1)

robs = []
for line in contents.split("\n"):
  [px, py, vx, vy] = [int(x) for x in re.findall(r"(-?\d+)", line)]
  robs.append([px, py, vx, vy])

p2 = 0
R = len(robs)
for it in range(1, 50000):
  a = [['.' for j in range(X)] for i in range(Y)]
  for i in range(R):
    [px, py, vx, vy] = robs[i]
    robs[i] = [mod(px + vx, X), mod(py + vy, Y), vx, vy]
    a[robs[i][1]][robs[i][0]] = '#'
  num_bad = 0
  if any('#' * 10 in ''.join(row) for row in a):
    print(it, "---------------------------------------")
    for row in a:
      print(''.join(row))
    p2 = it
    break

print("Part 2:", p2)
