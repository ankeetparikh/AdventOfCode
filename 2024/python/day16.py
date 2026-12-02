with open('../inputs/day16input.txt') as f:
  contents = f.read()

# (1, 0) -> (0, -1) -> (-1, 0) -> (0, 1)
def rot_cl(di, dj): return dj, -di

# (1, 0) -> (0, 1) -> (-1, 0) -> (0, -1)
def rot_ccl(di, dj): return -dj, di

g = [list(x) for x in contents.split("\n")]
n, m = len(g), len(g[0])
for i in range(n):
  for j in range(m):
    if g[i][j] == 'S': si, sj = i, j
    if g[i][j] == 'E': ei, ej = i, j

import heapq
def djikstra(sources, neighborsFunc):
  inf = 10**20
  
  vis = set()
  dist = {}
  Q = []
  for source in sources:
    dist[source] = 0
    Q += [(0, source)]
  while Q:
    _, u = heapq.heappop(Q)
    if u in vis: continue
    vis.add(u)
    for nei, cost in neighborsFunc(u):
      tmp = dist[u] + cost
      if nei not in dist or tmp < dist[nei]:
        dist[nei] = tmp
        heapq.heappush(Q, (dist[nei], nei))
  return dist

def nei(u):
  i, j, di, dj = u
  all_nei = []

  all_nei += [((i, j, dj, -di), 1000)]
  all_nei += [((i, j, -dj, di), 1000)]

  ni, nj = i + di, j + dj
  if 0 <= ni < n and 0 <= nj < m and g[ni][nj] in ['.', 'E', 'S']: 
    all_nei += [((ni, nj, di, dj), 1)]

  return all_nei

sources = [(si, sj, 0, 1)]
dist = djikstra(sources, nei)
p1 = 10**50
for k, v in dist.items():
  if (k[0], k[1]) == (ei, ej):
    p1 = min(p1, v)
print("Part 1:", p1)

s = {}
def calc(x):
  if x in s: return
  if (x[0], x[1]) == (ei, ej):
    s[x] = dist[x] == p1
  else:
    s[x] = False
    for y, cost in nei(x):
      if dist[x] + cost == dist[y]:
        calc(y)
        s[x] |= s[y]
calc(sources[0])

places = set((k[0], k[1]) for k, v in s.items() if v)
print("Part 2:", len(places))