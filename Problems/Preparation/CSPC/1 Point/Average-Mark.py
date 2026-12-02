"""
Average Mark. Read N then N marks (one per line). Print the average with one decimal.
In: 3 / 70 / 80 / 91
Out: 80.3
"""
n = int(input())
total = 0
for _ in range(n):
    total += int(input())

print(round((total / n), 1))