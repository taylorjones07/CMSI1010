
import random


secret_number = random.randint(1, 1000)
attempts = 0

while True:
    answer = input(
        "Guess a number between 1 and 1000, or type 'bye' or 'exit' to quit: "
    ).strip().lower()

    if answer in ("bye", "exit"):
        break

    if not answer.isdecimal():
        print("Please enter a valid number")
        continue

    guess = int(answer)
    attempts += 1

    if guess > secret_number:
        print("Too high!")
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Congratulations! You guessed the number!")
        print(f"Number of attempts: {attempts}")

        # Start a new round after a correct guess.
        secret_number = random.randint(1, 1000)
        attempts = 0
