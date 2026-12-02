

import heapq

# sources is a list of the starting nodes (the distance to them is zero)
# each element in sources must be hashable
# neighborsfunc must return a list of (neighbor, cost) pairs
# returns a map: { node: distance }
# any node not reachable from source will not be in the returned map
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


with open('../inputs/day20input.txt') as f:
  contents = f.read()
a = contents.split("\n")
n, m = len(a), len(a[0])
for i in range(n):
  for j in range(m):
    if a[i][j] == 'S': si, sj = i, j
    if a[i][j] == 'E': ei, ej = i, j

side_dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
def nei(u):
  i, j = u
  for di, dj in side_dirs:
    ni, nj = i + di, j + dj
    if 0 <= ni < n and 0 <= nj < m and a[ni][nj] in ['.', 'E', 'S']:
      yield (ni, nj), 1

sources = [(si, sj)]
dist = djikstra(sources, nei)
print(dist[(ei, ej)])