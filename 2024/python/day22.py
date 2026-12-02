from collections import defaultdict
def next_sec(n):
  n = n ^ (n * 64) % 16777216
  n = n ^ (n // 32) % 16777216
  n = n ^ (n * 2048) % 16777216
  return n

with open('../inputs/day22input.txt') as f:
  contents = f.read()

p1 = 0
for line in contents.split("\n"):
  n = int(line)
  for i in range(2000):
    n = next_sec(n)
  p1 += n
print("Part 1:", p1)


z = defaultdict(int)
for line in contents.split("\n"):
  n = int(line)
  p = [n]
  for i in range(2000):
    p += [next_sec(p[-1])]
  d = [(p[i + 1] % 10) - (p[i] % 10) for i in range(2000)]
  s = set()
  for i in range(0, len(d) - 3):
    t = tuple(d[i:i + 4])
    if t not in s:
      z[t] += (p[i + 4] % 10)
      s.add(t)
print("Part 2:", max(z.values()))
