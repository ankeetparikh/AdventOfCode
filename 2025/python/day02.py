def solve(filename):
  with open(filename) as f:
    contents = f.read()

  invalids_p1 = set()
  invalids_p2 = set()

  for range_str in contents.split(","):
    L, R = map(int, range_str.split("-"))
    p10 = 10
    x = 0
    while True:
      x += 1
      if x == p10: p10 *= 10
      xx = x * p10 + x;
      if L <= xx <= R: invalids_p1.add(xx)

      yy = xx;
      while True:
        if R < yy: break
        if L <= yy: invalids_p2.add(yy);
        yy = yy * p10 + x;
      
      if R < xx: break

  print("Part 1:", sum(invalids_p1))
  print("Part 2:", sum(invalids_p2))


solve('../inputs/day02_sample.txt')
solve('../inputs/day02_actual.txt')