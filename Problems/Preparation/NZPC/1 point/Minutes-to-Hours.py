"""
Minutes to Hours. Read minutes. Print H hour(s) and M minute(s) with correct singular forms.
In: 61
Out: 1 hour and 1 minute
"""
minute = int(input())

print(f"{minute // 60} hour and {minute % 60} minute")