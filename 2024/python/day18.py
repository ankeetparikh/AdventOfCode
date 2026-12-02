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

def part1():
  with open('../inputs/day18input.txt') as f:
    contents = f.read()

  co = [[int(x) for x in line.split(",")] for line in contents.split("\n")]
  N = 71

  a = [['.' for i in range(N)] for j in range(N)]
  for i in range(1024):
    j, i = co[i]
    a[i][j] = '#'

  def nei(u):
    i, j = u
    for di, dj in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
      ni, nj = i + di, j + dj
      if 0 <= ni < N and 0 <= nj < N and a[ni][nj] == '.':
        yield (ni, nj), 1

  sources = [(0, 0)]
  dist = djikstra(sources, nei)
  print("Part 1:", dist[(N - 1, N - 1)])

def part2():
  with open('../inputs/day18input.txt') as f:
    contents = f.read()

  co = [[int(x) for x in line.split(",")] for line in contents.split("\n")]
  N = 71

  def path_exists(M):
    a = [['.' for i in range(N)] for j in range(N)]
    for i in range(M):
      j, i = co[i]
      a[i][j] = '#'

    def nei(u):
      i, j = u
      for di, dj in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        ni, nj = i + di, j + dj
        if 0 <= ni < N and 0 <= nj < N and a[ni][nj] == '.':
          yield (ni, nj), 1

    sources = [(0, 0)]
    dist = djikstra(sources, nei)
    return (N - 1, N - 1) in dist

  L, H = 0, len(co)
  while L + 1 < H:
    M = (L + H) // 2
    if path_exists(M):
      L = M
    else:
      H = M
  print("Part 2:", ','.join(str(x) for x in co[H - 1]))

part1()
part2()