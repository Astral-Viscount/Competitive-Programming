from collections import Counter

counts = Counter()

with open("input.txt", "r") as file:
  for line in file:
    for num in line.split():
      counts[int(num)] += 1 

total = 1
most = counts.most_common(3)
least = counts.most_common()[:-4:-1]

for number, amount in least:
    total *= number

print(total)