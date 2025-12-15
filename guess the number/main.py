# Generate a random number between 1 and 10
import random
secret_number = random.randint(1, 10)
attempts = 0
print("Welcome to Guess the Number!")
print("I am thinking of a number between 1 and 10.")

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed the number.")
            print("Total attempts:", attempts)
            break

    except ValueError:
        print("Please enter a valid number.")