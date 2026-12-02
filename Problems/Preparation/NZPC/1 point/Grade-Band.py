"""
Grade Band. Read a mark. 90 or more: Excellence; 75-89: Merit; 50-74: Achieved; otherwise Not Achieved.
In: 75
Out: Merit
"""
mark = int(input())

if mark >= 90:
    print("Excellence")
elif 75 <= mark <= 89:
    print("Merit")
else:
    print("Achieved")