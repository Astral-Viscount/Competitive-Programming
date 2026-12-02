"""
Double Trouble. Read integers until 0 (not processed). Print each doubled on its own line.
In: 4 / 10 / 0
Out: 8 / 20
"""
while True:
    n = int(input())

    if n == 0:
        break

    print(n * 2)