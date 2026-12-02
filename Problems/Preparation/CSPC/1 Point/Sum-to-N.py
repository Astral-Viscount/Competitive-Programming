"""
Sum to N. Print 1+2+...+N.
In: 4
Out: 10
"""
n = int(input())
total = 0
for i in range(n + 1):
    total += i

print(total)