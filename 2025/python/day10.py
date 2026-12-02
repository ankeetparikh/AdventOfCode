from collections import defaultdict
import z3
def solve(filename):
  with open(filename) as f:
    contents = f.read()

  def get_ind_val(s):
    v = 0
    for i in range(1, len(s) - 1):
      if s[i] == '#':
        v += 1 << (i - 1)
    return v
  def get_but_val(s):
    v = 0
    for i in s[1:len(s) - 1].split(","):
      v += 1 << int(i)
    return v

  p1 = 0
  for line in contents.split("\n"):
    a = line.split()
    n = len(a)
    i = get_ind_val(a[0])
    b = [get_but_val(s) for s in a[1:n - 1]]
    m = len(b)
    best = m
    for mask in range(0, 1 << m):
      x = 0
      for j in range(m): 
        if mask >> j & 1: 
          x ^= b[j]
      if x == i:
        best = min(best, bin(mask).count('1'))
    p1 += best
  print("Part 1:", p1)


  inf = 10**6
  p2 = 0
  for line in contents.split("\n"):
    a = line.split()
    buttons = [[int(x) for x in s[1:-1].split(",")] for s in a[1:-1]]
    joltages = list(map(int, a[-1][1:-1].split(",")))
    M = len(buttons)
    N = len(joltages)
    b_vars = [z3.Int(f"b_{i}") for i in range(M)]
    
    opt = z3.Optimize()
    for b in b_vars: opt.add(b >= 0)
    for i in range(N):
      opt.add(sum(b_vars[j] for j in range(M) if i in buttons[j]) == joltages[i])
    opt.minimize(sum(b_vars))
    assert(opt.check() == z3.sat)
    m = opt.model()
    c = 0
    for b in b_vars: c += m[b].as_long()
    p2 += c
  print("Part 2:", p2)
solve('../inputs/day10_sample.txt')
solve('../inputs/day10_actual.txt')

'''
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}

x0 * (b4 + b5) + x1 * (b1 + b5) + x2 * (b2 + b3 + b4) + x3 * (b0 + b1 + b3) = 3 * x0 + 5 * x1 + 4 * x2 + 7 * x3

'''