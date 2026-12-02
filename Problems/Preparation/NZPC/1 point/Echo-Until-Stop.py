"""
Echo Until Stop. Print every input line in upper case until a line that is exactly STOP (not printed).
In: hi / ok / STOP
Out: HI / OK
"""
while True:
    word = input()

    if word == "STOP":
        break
    print(word.upper())