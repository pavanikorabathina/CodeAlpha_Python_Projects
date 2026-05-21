import random
import os

# ==============================
#        HANGMAN GAME
# ==============================

# Word list
words = [
    "python", "computer", "science",
    "hangman", "student", "coding",
    "developer", "keyboard", "internet"
]

# Hangman stages
hangman_stages = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

# Choose random word
word = random.choice(words)

# Create hidden word
display_word = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Chances
lives = 6

# Clear screen function
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

# Game title
clear_screen()
print("🎮 =========================")
print("      WELCOME TO HANGMAN")
print("========================= 🎮")

# Main game loop
while lives > 0 and "_" in display_word:

    print(hangman_stages[6 - lives])
    print("\nWord: ", " ".join(display_word))
    print("Guessed Letters:", ", ".join(guessed_letters))
    print(f"Lives Remaining: {lives}")

    guess = input("\n👉 Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only ONE alphabet letter.\n")
        continue

    # Already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    # Save guessed letter
    guessed_letters.append(guess)

    # Correct guess
    if guess in word:
        print("✅ Correct Guess!\n")

        for index in range(len(word)):
            if word[index] == guess:
                display_word[index] = guess

    # Wrong guess
    else:
        lives -= 1
        print("❌ Wrong Guess!\n")

# ==============================
#         GAME RESULT
# ==============================

if "_" not in display_word:
    print("\n🎉 CONGRATULATIONS! YOU WON! 🎉")
    print("🏆 The word was:", word.upper())

else:
    print(hangman_stages[6])
    print("\n💀 GAME OVER 💀")
    print("🔎 The correct word was:", word.upper())

print("\n❤️ Thanks for playing Hangman!")