"""
One Word Per Line. Read a line of words; print each word on its own line.
In: kia ora e hoa
Out: kia / ora / e / hoa
"""
word = input().split()

for i in word:
    print(i)