from functools import lru_cache
with open('../inputs/day19input.txt') as f:
  contents = f.read()

patterns, designs = contents.split("\n\n")
patterns = patterns.split(", ")
designs = designs.split("\n")

@lru_cache
def possible(design):
  if len(design) == 0: return True
  for pattern in patterns:
    if design.startswith(pattern) and possible(design[len(pattern):]):
      return True
  return False

p1 = sum(possible(design) for design in designs)
print("Part 1:", p1)

@lru_cache
def ways(design):
  if len(design) == 0: return 1
  w = 0
  for pattern in patterns:
    if design.startswith(pattern):
      w += ways(design[len(pattern):])
  return w

p2 = sum(ways(design) for design in designs)
print("Part 2:", p2)