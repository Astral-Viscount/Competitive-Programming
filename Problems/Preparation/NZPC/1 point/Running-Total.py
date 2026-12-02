"""
Running Total. Read integers until 0; after each, print the total so far.
In: 5 / 3 / 2 / 0
Out: 5 / 8 / 10
"""
total = 0
while True:
    n = int(input())

    if n == 0:
        break


    total += n
    print(total)