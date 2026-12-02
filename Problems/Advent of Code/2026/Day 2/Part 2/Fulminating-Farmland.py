from collections import Counter

with open("input.txt", "r") as file:
  for line in file:
    program = line.strip()

    colors = ["r", "o", "y", "g", "b", "v"]

    counts = Counter(program)

    current = 0
    total = 0

    for _ in range(len(program)):
      for step in range(6, 0, -1):
        target = (current + step) % 6
        color = colors[target]

        if counts[color] > 0:
          counts[color] -= 1

          total += step
          current = target

          break

    print(total)
