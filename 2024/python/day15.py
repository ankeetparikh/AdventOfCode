with open('../inputs/day15input.txt') as f:
  contents = f.read()

g, mvs = contents.split("\n\n")
g = [list(x) for x in g.split("\n")]
n = len(g)
m = len(g[0])
P = len(mvs)

for i in range(n):
  for j in range(m):
    if g[i][j] == '@':
      si, sj = i, j
print(si, sj)
g[si][sj] = '.'
for row in g:
  print("".join(row))

for mv in mvs:
  