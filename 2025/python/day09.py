from collections import Counter
def solve(filename):
  with open(filename) as f:
    contents = f.read()
  a = [list(map(int, line.split(","))) for line in contents.split("\n")]
  N = len(a)
  p1 = 0
  for i in range(N):
    for j in range(i + 1, N):
      area = (abs(a[i][0] - a[j][0]) + 1) * (abs(a[i][1] - a[j][1]) + 1)
      p1 = max(p1, area)
  print("Part 1:", p1)

  X = sorted(set(x for x, y in a))
  Y = sorted(set(y for x, y in a))
  NX = len(X)
  NY = len(Y)

  segments = []
  for i in range(len(a)):
    x, y = a[i]
    xx, yy = a[(i + 1) % len(a)]
    segments.append((x, y, xx, yy))

  p2 = 1
  for i in range(len(a)):
    for j in range(i + 1, len(a)):
      x, y = a[i]
      xx, yy = a[j]
      bad = False
      # check that no segment intersects the rectangle
      # if the segment has constant x, then that x must lie strictly
      # in between the min and max x for the rectangle. And the min
      # y and max y for the segment must intersect the interior of
      # the rectangle
      #
      # vice-versa for constant y
      #
      # note that this doesn't check if the rectangle itself is inside
      # or outside the shape. This isn't really a justified assumption
      # and isn't true for many shapes, but works for AOC (it's like
      # that sometimes lol) 
      minx, maxx = min(x, xx), max(x, xx)
      miny, maxy = min(y, yy), max(y, yy)
      for u, v, uu, vv in segments:
        def pos_overlap(a, b, aa, bb):
          if a > b: a, b = b, a
          if aa > bb: aa, bb = bb, aa
          return a + 1 < b and aa < b and a < bb
        f = False
        if u == uu and minx < u < maxx and pos_overlap(v, vv, y, yy): f = True
        if v == vv and miny < v < maxy and pos_overlap(u, uu, x, xx): f = True
        if f:
          bad = True
          break
      if not bad: 
        area = (abs(y - yy) + 1) * (abs(x - xx) + 1)
        p2 = max(p2, area)
  
  print("Part 2:", p2)

solve('../inputs/day09_sample.txt')
solve('../inputs/day09_actual.txt')