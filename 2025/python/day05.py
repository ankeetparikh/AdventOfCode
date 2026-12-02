def solve(filename):
  with open(filename) as f:
    contents = f.read()

  ranges, ids = contents.split("\n\n")

  ranges = [tuple(map(int, a.split("-"))) for a in ranges.split("\n")]
  ids = [int(x) for x in ids.split("\n")]
  
  p1 = sum(any(l <= id <= r for l, r in ranges) for id in ids)
  print("Part 1:", p1)

  ranges.sort()

  p2 = 0
  L, R = ranges[0]
  for l, r in ranges[1:]:
    if l <= R:
      R = max(R, r)
    else:
      p2 += R - L + 1
      L, R = l, r
  p2 += R - L + 1

  print("Part 2:", p2)


solve('../inputs/day05_sample.txt')
solve('../inputs/day05_actual.txt')