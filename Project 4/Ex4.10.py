import random

def guess_the_number():
    while True:
        number_to_guess = random.randint(1, 1000)
        print("Guess my number between 1 and 1000 with the fewest guesses:")
        
        while True:
                guess = int(input("Your guess: "))
                if guess < number_to_guess:
                     print("Too low. Try again.")
                elif guess > number_to_guess:
                    print("Too high. Try again.")
                else:
                    print("Congratulations! You guessed the number!")
                    break
        play_again = input("Do you want to play again? (yes/no): ")
        if play_again == 'no':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    guess_the_number()


import random

while True:
    random_number = random.randint(1, 1000)

    while True:
        guess = input("Guess a number from 1 to 1000: ")

        if guess < random_number:
            print("Too low. Try again.")
        elif guess > random_number:
            print("Too high. Try again.")
        else:
            print("Congratulations! You guessed the right number.")
            break

    play_again = input("Would you like to play again? (yes/no): ")
    if play_again != "yes":
        print("Thanks for playing!")
        break 


import random

while True:
    number = random.randrange(1, 1001)  # same as randint(1, 1000)
    print("Guess my number between 1 and 1000 with the fewest guesses:")

    for _ in range(10):
        guess = int(input("Enter your guess: "))
        if guess < number:
            print("Too low. Try again.")
        elif guess > number:
            print("Too high. Try again.")
        else:
            print("Congratulations. You guessed the number!")
            break
    else:
        print(f"Sorry, you're out of guesses. The number was {number}.")

    play_again = input("Play again? (yes/no): ").lower()
    if play_again != "yes":
        break