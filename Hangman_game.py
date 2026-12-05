
import random

def hangman():
    words = ["apple", "tiger", "python", "chair", "school"]

    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("Welcome to Hangman Game!")

    while attempts > 0:
        display = ""

        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)

        if all(letter in guessed_letters for letter in word):
            print("Congratulations! You won!")
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            attempts -= 1
            print("Wrong guess!")
            print("Remaining attempts:", attempts)

    else:
        print("\nGame Over!")
        print("The correct word was:", word)

hangman()