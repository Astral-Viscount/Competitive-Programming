"""
Largest Seen. Read integers until -1; print the largest (at least one before -1).
In: 5 / 17 / 3 / -1
Out: 17
"""

largest = 0

while True:
    n = int(input())

    if n == -1:
        break

    if n > largest:
        largest = n

print(largest)