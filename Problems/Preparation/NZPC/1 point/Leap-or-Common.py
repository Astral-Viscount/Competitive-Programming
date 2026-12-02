"""
Leap or Common. Read a year; print leap or common using the full rule (divisible by 4, not by 100 unless by 400).
In: 1900
Out: common
"""
year = int(input())
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("leap")
else:
    print("common")