from functools import cache
def solve(filename):
  with open(filename) as f:
    contents = f.read()

  g = {}
  for line in contents.split("\n"):
    a = line.split(":")[0]
    b = line.split(":")[1].split()
    g[a] = b

  @cache
  def ways(s, sink):
    if s == sink: return 1
    if s not in g or len(g[s]) == 0: return 0
    return sum(ways(x, sink) for x in g[s])

  print("Part 1:", ways("you", "out"))
  p2 = (ways("svr", "dac") * ways("dac", "fft") * ways("fft", "out")) + (ways("svr", "fft") * ways("fft", "dac") * ways("dac", "out"))
  print("Part 2:", p2)

solve('../inputs/day11_sample.txt')
solve('../inputs/day11_sample_2.txt')
solve('../inputs/day11_actual.txt')