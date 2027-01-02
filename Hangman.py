import random

word_list = ["python", "java", "kotlin", "javascript"]
word = random.choice(word_list)
letters_guessed = []
counter = 6  # wrong guesses allowed

while counter > 0:
    # Build the word, showing only the letters guessed so far
    display = ""
    for letter in word:
        if letter in letters_guessed:
            display += letter
        else:
            display += "_"
    print("\n" + display)

    if "_" not in display:
        print("You win!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please type a single letter.")
    elif guess in letters_guessed:
        print("You already guessed that one.")
    else:
        letters_guessed.append(guess)
        if guess not in word:
            counter -= 1
            print("Wrong! Guesses left:", counter)
else:
    # Runs only if the loop ended without "break"
    print("\nYou lose! The word was", word)
