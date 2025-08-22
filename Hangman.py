import random

def hangman():
    # Step 1: Predefined list of words
    words = ["apple", "banana", "grape", "orange", "mango"]

    # Step 2: Pick a random word
    word = random.choice(words)

    # Step 3: Setup game variables
    guessed_word = ["_"] * len(word)   # list of underscores
    attempts = 6                       # max incorrect guesses
    guessed_letters = []               # track guessed letters

    print("🎮 Welcome to Hangman Game!")
    print("Guess the word: ", " ".join(guessed_word))

    # Step 4: Main game loop
    while attempts > 0 and "_" in guessed_word:
        guess = input("\nEnter a letter: ").lower()

        # Step 4a: Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Step 4b: Check guess
        if guess in word:
            print("✅ Correct guess!")
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed_word[i] = guess
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}")

        # Step 4c: Show progress
        print("Word: ", " ".join(guessed_word))
        print("Guessed letters: ", ", ".join(guessed_letters))

    # Step 5: End of game
    if "_" not in guessed_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
    else:
        print("\n💀 Game Over! The word was:", word)


# Run the game
if __name__ == "__main__":
    hangman()
