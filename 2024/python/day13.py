import re
with open('../inputs/day13input.txt') as f:
  contents = f.read()
'''
Button A: X+97, Y+12
Button B: X+52, Y+63
Prize: X=10471, Y=4350
na, nb 
want to minimize 3 * na + nb
subject to:
97 * na + 52 * nb = 10471
12 * na + 63 * nb = 4350
this is a linear system with a unique solution
|97 52||na| = |10471|
|12 63||nb| = | 4350|

|ax bx||na| = |x|
|ay by||nb| = |y|

|na| = (1 / (ax * by - bx * ay))|by -bx||x|
|nb| =                          |-ay ax||y|
'''

def solve_fast(ax, ay, bx, by, x, y):
  inv_denom = ax * by - bx * ay
  if inv_denom == 0: return 0
  na_num = by * x - bx * y
  nb_num = -ay * x + ax * y
  if na_num % inv_denom != 0 or na_num // inv_denom < 0: return 0
  if nb_num % inv_denom != 0 or nb_num // inv_denom < 0: return 0
  return 3 * na_num // inv_denom + nb_num // inv_denom

p1, p2 = 0, 0
for block in contents.split("\n\n"):
  [ax, ay, bx, by, x, y] = [int(x) for x in re.findall(r"(\d+)", block)]
  p1 += solve_fast(ax, ay, bx, by, x, y)
  p2 += solve_fast(ax, ay, bx, by, 10000000000000 + x, 10000000000000 + y)
print("Part 1:", p1)
print("Part 2:", p2)




