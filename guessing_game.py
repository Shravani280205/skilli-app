
import random

# Generate random number
number = random.randint(1, 100)

print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 100")

attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == number:
        print("Congratulations! You guessed correctly.")
        print("Total attempts:", attempts)
        break

    elif guess < number:
        print("Too low! Try a bigger number.")

    else:
        print("Too high! Try a smaller number.")
      
