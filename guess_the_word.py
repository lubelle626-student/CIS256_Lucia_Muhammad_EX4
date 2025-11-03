# Lucia T Muhammad
# CIS256
# 11/2/2025
# EX4

import random

# Select a random word from a predefined list
words = ['cat', 'dog', 'horse', 'cow', 'goat', 'duck']
word = random.choice(words)

# Prompt the user to guess one letter at a time.
print("Which farm animal should I buy first? Guess each character at a time.")
guess = ''
turns = 10

# Continue until the user guesses the word or runs out of attempts.
while turns > 0:
    failed = 0
    # Reveal letters if the guess is correct; indicate if incorrect.
    for char in word:
        if char in guess:
            print (char, end = '')
        else:
            print (" ")
            failed += 1
# Display a congratulatory message when the word is guessed.
    if failed == 0:
        print ("You guessed the word!")
        break

    print ()
    guess = input("Guess the next character? ")

    if guess not in word:

        turns -= 1
        print("Try again")
        print("You have", + turns, 'more guesses')

        if turns == 0:
            print("Sorry. The word was", word )
