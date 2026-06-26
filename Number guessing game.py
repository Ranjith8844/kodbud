import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

print("===== Number Guessing Game =====")
print("I have chosen a number between 1 and 100.")
print("Can you guess it?")

attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.\n")
        elif guess > secret_number:
            print("Too high! Try again.\n")
        else:
            print("\n Congratulations!")
            print("You guessed the correct number:", secret_number)
            print("Total attempts:", attempts)
            break

    except ValueError:
        print("Please enter a valid integer.\n")