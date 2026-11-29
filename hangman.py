
import random

# List of words
words = ["apple", "tiger", "house", "chair", "water"]

# Select a random word
word = random.choice(words)

guessed = []
chances = 6

print("Welcome to Hangman Game!")

while chances > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if all(letter in guessed for letter in word):
        print("Congratulations! You Win!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter!")
        continue

    if guess in guessed:
        print("You already guessed this letter!")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        chances -= 1
        print("Wrong Guess!")
        print("Chances left:", chances)

if chances == 0:
    print("\nGame Over!")
    print("The word was:", word)
