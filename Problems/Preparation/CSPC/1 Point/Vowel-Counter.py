"""
Vowel Counter. Read a lower case word; print how many of a, e, i, o, u it contains.
In: banana
Out: 3
"""
vowels = ["a", "e", "i", "o", "u"]

word = input()
counter = 0

for vowel in vowels:
    counter += word.count(vowel)

print(counter)