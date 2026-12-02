def solve(filename):
  with open(filename) as f:
    contents = f.read()


  def get_removable(a):
    n, m = len(a),  len(a[0])
    to_rem = []
    for i in range(n):
      for j in range(m):
        if a[i][j] == '@':
          adj = 0
          for (di, dj) in [(1, 0), (1, 1), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, 0), (-1, -1)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < m and a[ni][nj] == '@': adj += 1
          if adj < 4: to_rem += [(i, j)]
    return to_rem

  a = [[x for x in arr] for arr in contents.split("\n")]
  
  print("Part 1:", len(get_removable(a)))
  
  p2 = 0
  while True:
    to_rem = get_removable(a)
    if len(to_rem) == 0: break;
    p2 += len(to_rem)
    for (i, j) in to_rem: a[i][j] = '.'
  print("Part 2:", p2)


solve('../inputs/day04_sample.txt')
solve('../inputs/day04_actual.txt')