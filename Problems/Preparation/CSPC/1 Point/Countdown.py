"""
Countdown. Read N and print N down to 1, then Liftoff!
In: 3
Out: 3 / 2 / 1 / Liftoff!
"""
n = int(input())

for i in range(n, 0, -1):
    print(i)