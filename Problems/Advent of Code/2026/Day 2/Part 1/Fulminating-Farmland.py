with open("input.txt", "r") as file:
    for line in file:
        program = line.strip()

        waypoints = {
            "r": 0, 
            "o": 1, 
            "y": 2, 
            "g": 3, 
            "b": 4, 
            "v": 5
        }

        current = 0
        total = 0

        for prog in program:
            target = waypoints[prog]

            step = (target - current) % 6

            if step == 0:
                step = 6

            total += step
            current = target

        print(total)
