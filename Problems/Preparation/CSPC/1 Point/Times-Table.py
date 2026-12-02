"""
Times Table. Read N; print N x 1 to N x 10 as 3 x 1 = 3.
In: 2
Out: 2 x 1 = 2 / ... / 2 x 10 = 20
"""
n = int(input())

for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")