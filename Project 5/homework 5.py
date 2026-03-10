import random

def tortoise_turn():
    tort_move = random.randrange(1, 11)
    tort_space = 0
    if tort_move <= 5:  # Fast Plod
        tort_space = 3
    elif tort_move <= 7:  # Slip
        tort_space = -6
    else: 
        tort_space = 1  # Slow Plod
    return tort_space


def hare_turn():
    hare_move = random.randrange(1, 11)
    hare_space = 0
    if hare_move <= 2:  # Sleep
        hare_space = 0
    elif hare_move <= 4:  # Big Hop
        hare_space = 9
    elif hare_move <= 5:  # Big Slip
        hare_space = -12
    elif hare_move <= 8:  # Small Hop
        hare_space = 1
    else:  # Small Slip
        hare_space = -2
    return hare_space


def the_race():
    print("ON YOUR MARK, GET SET")
    print("BANG !!!!!")
    print("AND THEY'RE OFF !!!!!")
    
    tortoise_pos = 1
    hare_pos = 1

    while tortoise_pos <= 70 and hare_pos <= 70:
        tortoise_pos += tortoise_turn()
        if tortoise_pos <= 0:
            tortoise_pos = 1

        hare_pos += hare_turn()
        if hare_pos <= 0:
            hare_pos = 1

        for square in range(1,71):
            if hare_pos == tortoise_pos == square:
                print("OUCH!", end="")
            elif hare_pos == square:
                print("H", end="")
            elif tortoise_pos == square:
                print("T", end="")
            else:
                print(" ", end="")
        print()

    if hare_pos == tortoise_pos:
        print("It's a tie.")
    elif tortoise_pos > hare_pos:
        print("TORTOISE WINS!!! YAY!!!")
    else:
        print("Hare wins. Yuch.")
the_race()