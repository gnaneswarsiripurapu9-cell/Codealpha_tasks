import random

# Predefined words
words = ["python", "computer", "program", "coding", "hangman"]
# Select a random word
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6
print("Welcome to Hangman!")
while wrong_guesses < max_wrong_guesses:
    # Display current progress
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word)
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)
    # Check if word is guessed
    if "_" not in display_word:
        print("\nCongratulations! You guessed the word:", word)
        break
    guess = input("Enter a letter: ").lower()
    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(guess)
    if guess in word:
        print("Correct!")
    else:
        print("Wrong!")
        wrong_guesses += 1
# Game over condition
if wrong_guesses == max_wrong_guesses:
    print("\nGame Over! You ran out of guesses.")
    print("The word was:", word)
