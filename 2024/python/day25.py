with open('../inputs/day25input.txt') as f:
  contents = f.read()

sc = [x.split("\n") for x in contents.split("\n\n")]
locks = []
keys = []
for s in sc:
  c = [sum(s[i][j] == '#' for i in range(7)) - 1 for j in range(5)]
  if s[0] == '#' * 5: locks += [c]
  else: keys += [c]

p1 = sum(all(l + k < 6 for l, k in zip(lock, key)) for lock in locks for key in keys)
print("Part 1:", p1)