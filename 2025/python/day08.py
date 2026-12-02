from collections import Counter
def solve(filename, num_conn, num_circ):
  with open(filename) as f:
    contents = f.read()
  a = [tuple(map(int, line.split(","))) for line in contents.split("\n")]
  N = len(a)

  def dist_sq(i, j):
    x, y, z = a[i]
    xx, yy, zz = a[j]
    return (x - xx)**2 + (y - yy)**2 + (z - zz)**2

  d = sorted([(dist_sq(i, j), i, j) for i in range(N) for j in range(i + 1, N)])
  dsu = list(range(N))
  sz = [1 for i in range(N)]
  def find(x):
    if x == dsu[x]: return dsu[x]
    f = find(dsu[x])
    dsu[x] = f
    return f
  def merge(x, y):
    fx = find(x)
    fy = find(y)
    if fx != fy:
      sz[fy] += sz[fx]
      sz[fx] = 0
      dsu[fx] = fy


  for dist, i, j in d[:num_conn]: merge(i, j)
  c = Counter()
  for i in range(N): c[find(i)] += 1
  p1 = 1
  for x, y in c.most_common(num_circ): p1 *= y
  print("Part 1:", p1)

  dsu = list(range(N))
  sz = [1 for i in range(N)]
  for dist, i, j in d:
    merge(i, j)
    if sz[find(i)] == N:
      print("Part 2:", a[i][0] * a[j][0])
      break



solve('../inputs/day08_sample.txt', 10, 3)
solve('../inputs/day08_actual.txt', 1000, 3)