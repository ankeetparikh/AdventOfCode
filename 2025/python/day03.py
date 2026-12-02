def solve(filename):
  with open(filename) as f:
    contents = f.read()

  p1 = 0
  for line in contents.split("\n"):
    L = len(line)
    best = 0
    for i in range(L):
      for j in range(i + 1, L):
        best = max(best, 10 * int(line[i]) + int(line[j]))
    p1 += best

  print("Part 1:", p1)

  # iterative dp
  p2 = 0
  for line in contents.split("\n"):
    L = len(line)
    dp = [[0 for j in range(13)] for i in range(L + 1)]
    
    for i in range(L):
      for j in range(min(13, i + 2)):
        dp[i + 1][j] = max(dp[i + 1][j], dp[i][j])
      for j in range(min(12, i + 1)):
        dp[i + 1][j + 1] = max(dp[i + 1][j + 1], 10 * dp[i][j] + int(line[i]))
    p2 += dp[L][12]
  print("Part 2:", p2)

  from functools import lru_cache

  # recursive dp
  p2 = 0
  for line in contents.split("\n"):
    L = len(line)
    
    @lru_cache
    def rec(i, rem):
      if rem == 0 or rem > i + 1: return 0
      if i == 0: return int(line[i]) if rem == 1 else 0
      return max(rec(i - 1, rem), 10 * rec(i - 1, rem - 1) + int(line[i]))
    p2 += rec(L - 1, 12)

  print("Part 2:", p2)

  # greedy
  p2 = 0
  for line in contents.split("\n"):
    L = len(line)
    line = [int(x) for x in line]
    def rec(i, rem):
      v = max(line[i:(L - rem + 1)])
      j = line[i:].index(v) + i
      return v if rem == 1 else int(str(v) + str(rec(j + 1, rem - 1)))
    p2 += rec(0, 12)

  print("Part 2:", p2)


solve('../inputs/day03_sample.txt')
solve('../inputs/day03_actual.txt')