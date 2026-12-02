
import random

# Number Guessing Game
def guessing_game():
    number = random.randint(1, 100)

    print("\nGuess a number between 1 and 100")

    while True:
        guess = int(input("Enter your guess: "))

        if guess == number:
            print("Correct! You won.")
            break
        elif guess < number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")


# Word Counter
def word_counter():
    filename = input("Enter file name: ")

    try:
        with open(filename, "r") as file:
            text = file.read()
            words = text.split()
            print("Total words:", len(words))

    except FileNotFoundError:
        print("File not found!")


# Main Menu
while True:
    print("\n1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
