"""
Valid Triangle. Read three angles (one per line). Print valid if all are positive and their sum is 180, otherwise invalid.
In: 60 / 60 / 60
Out: valid
"""
a = int(input()); b = int(input()); c = int(input())

if a + b + c == 180 and a > 0 and b > 0 and c > 0:
    print("valid")
else:
    print("invalid")