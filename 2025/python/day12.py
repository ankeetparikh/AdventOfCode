from functools import cache
def solve(filename):
  with open(filename) as f:
    contents = f.read()

  a = contents.split("\n\n")
  shapes = a[:-1]
  areas = [x.count('#') for x in shapes]

  regions = a[-1].split("\n")
  yes, no, maybe = 0, 0, 0
  for s in regions:
    W, H = [int(x) for x in s.split(":")[0].split("x")]
    cnts = [int(x) for x in s.split(":")[1].split()]
    area_needed = sum(a * c for a, c in zip(cnts, areas))
    if area_needed > W * H:
      no += 1
    elif (W // 3) * (H // 3) >= sum(cnts):
      yes += 1
    else:
      maybe += 1
  print(f"Yes: {yes}, No: {no}, Maybe: {maybe}")

solve('../inputs/day12_actual.txt')