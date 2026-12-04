from collections import defaultdict

def solve(filename):
  with open(filename) as f:
    contents = f.read()
  prog = contents.strip()


  z = "roygbv"

  def dist(prog):
    p = 0
    for c in prog:
      p += 1
      while z[p % len(z)] != c: p += 1 
    return p
  
  def p1():
    return dist(prog)
  def p2():
    nz = "r" + z[1:][::-1]
    nprog = sorted(prog, key=nz.index)
    return dist(nprog)

  print("Part 1:", p1())
  print("Part 2:", p2())

solve('../inputs/day02_sample.txt')
solve('../inputs/day02_actual.txt')