import random

# Five predefined words for the Hangman game
words = ["python", "coding", "computer", "program", "developer"]

# Select a random word
secret_word = random.choice(words)
guessed_letters = []

max_attempts = 6
incorrect_attempts = 0

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the hidden word, one letter at a time!")
print("You have 6 incorrect attempts.")

while incorrect_attempts < max_attempts:
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect attempts:", incorrect_attempts)
    print("Remaining attempts:", max_attempts - incorrect_attempts)

    # Check whether all letters have been guessed
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        print("The word was:", secret_word)
        break

    guess = input("\nGuess a letter: ").lower().strip()

    # Validate the player's input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        incorrect_attempts += 1

if incorrect_attempts == max_attempts:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")
