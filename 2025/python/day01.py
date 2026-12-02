def solve(filename):
  with open(filename) as f:
    contents = f.read()

  x = 50
  p1, p2 = 0, 0
  for line in contents.split("\n"):
    dis = int(line[1:])
    prev_x = x;

    if line[0] == "L":
      x -= dis
    else:
      x += dis

    if x % 100 == 0:
      p1 += 1
    
    mn = min(x, prev_x)
    mx = max(x, prev_x)

    def div_euclid(n, d):
      if n < 0 and d < 0: return div_euclid(-n, -d)
      if n > 0 and d > 0: return n // d
      n, d = abs(n), abs(d)
      if n % d == 0: return n // d
      return -(1 + n // d)

    p2 += div_euclid(mx, 100) - div_euclid(mn - 1, 100)

    if prev_x % 100 == 0:
      p2 -= 1

  print("Part 1:", p1)
  print("Part 2:", p2)

solve('../inputs/day01_sample.txt')
solve('../inputs/day01_actual.txt')