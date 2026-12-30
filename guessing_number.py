import random
guessing_number = random.randint(1, 100)

guess = int(input("Guess a number between 1 and 100: "))

while guess != guessing_number:
    if guess < guessing_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guess = int(input("Guess a number between 1 and 100: "))

print(f"Congratulations! You guessed the number {guessing_number} correctly.")