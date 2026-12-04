from collections import defaultdict

def solve(filename):
  with open(filename) as f:
    contents = f.read()

  s = contents.split("\n")
  n = len(s)
  m = len(s[0])

  def V(r, c): return 0 <= r < n and 0 <= c < m and s[r][c] == '#'

  p1 = 0
  for i in range(n - 1):
    for j in range(m - 1):
      k = 2
      while i + k - 1 < n and j + k - 1 < m:
        if V(i, j) and V(i + k - 1, j) and V(i, j + k - 1) and V(i + k - 1, j + k - 1):
          p1 += 1
        k += 1

  p2 = 0
  for i in range(n - 1):
    for j in range(m - 1):
      if not V(i, j): continue
      for L in range(1, m - j):
        for U in range(i + 1):
          if V(i - U, j + L) and V(i - U + L, j + L + U) and V(i + L, j + U): 
            p2 += 1

  print("Part 1:", p1)
  print("Part 2:", p2)

solve('../inputs/day03_sample.txt')
solve('../inputs/day03_actual.txt')