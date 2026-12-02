"""
Dozens. Read N eggs. Print X dozen and Y left.
In: 30
Out: 2 dozen and 6 left
"""
dozen = int(input())

print(f"{dozen // 12} dozen and {dozen % 12} left")