"""
Threes. Read N; print every multiple of 3 from 3 up to N inclusive.
In: 10
Out: 3 / 6 / 9
"""
n = int(input())

for i in range(1, n + 1):
    if i % 3 == 0:
        print(i)