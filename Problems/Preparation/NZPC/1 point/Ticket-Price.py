"""
Ticket Price. Read an age: under 5 prints Free; 5-17 $8; 18-64 $15; 65 or more $10.
In: 4
Out: Free
"""
age = int(input())

if age < 5:
    print("Free")
elif 5 <= age <= 17:
    print("$8")
elif 18 <= age <= 64:
    print("$15")
else:
    print("$10")