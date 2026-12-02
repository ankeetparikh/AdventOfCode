def solve(filename):
  with open(filename) as f:
    contents = f.read()
  lines = contents.split("\n")

  L = len(lines)
  nums, ops = lines[:(L - 1)], lines[L - 1]
  nums = [list(map(int, line.split())) for line in nums]
  ops = ops.split()
  N = len(ops)

  p1 = 0
  for i in range(N):
    t = 1 if ops[i] == '*' else 0
    for j in range(len(nums)):
      if ops[i] == '*': t *= nums[j][i]
      else: t += nums[j][i]
    p1 += t
  print("Part 1:", p1)

  nums = lines[:(L - 1)]
  i = len(nums[0]) - 1
  j = len(ops) - 1
  p2 = 0
  while i >= 0:
    v = []

    while i >= 0:
      s = "".join(nums[p][i] for p in range(len(nums)))
      i -= 1
      # print("found", s)
      if any(x.isdigit() for x in s): v += [int(s)]
      else: break
    # print("v =", v)

    if ops[j] == '*':
      t = 1
      for x in v: t *= x
      p2 += t
    else:
      p2 += sum(v)

    j -= 1

  print("Part 2:", p2)


solve('../inputs/day06_sample.txt')
solve('../inputs/day06_actual.txt')