# import random
# import hangman_words

# logo = r"""
#  _                                             
# | |                                            
# | |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
# | '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
# | | | | (_| | | | | (_| | | | | | | (_| | | | |
# |_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
#                     __/ |                      
#                    |___/                       
# """



# hangman_stages = [
# r"""
#    _______
#   |/      |
#   |       O
#   |      /|\
#   |       |
#   |      / \
# __|__
# """,
# r"""
#    _______
#   |/      |
#   |       O
#   |      /|\
#   |       |
#   |      / 
# __|__
# """,
# r"""
#    _______
#   |/      |
#   |       O
#   |      /|\
#   |       |
#   |       
# __|__
# """,
# r"""
#    _______
#   |/      |
#   |       O
#   |      /|
#   |       |
#   |       
# __|__
# """,
# r"""
#    _______
#   |/      |
#   |       O
#   |       |
#   |       |
#   |       
# __|__
# """,
# r"""
#    _______
#   |/      |
#   |       O
#   |       
#   |       
#   |       
# __|__
# """,
# r"""
#    _______
#   |/      |
#   |       
#   |       
#   |       
#   |       
# __|__
# """
# ]
# print("\n" + "="*50)
# print(logo)
# lives=6

# chosen_word=random.choice(hangman_words.word_list)
# print(chosen_word)

# placeholder=""
# word_length=len(chosen_word)

# for position in range(word_length):
#     placeholder += "_"
# print(placeholder)

# game_over=False
# correct_letters=[]
# while not game_over:

#     print("Lives left: " + "❤️ " * lives)

#     guess=input("Guess a letter:").lower()
#     print(guess)

#     if guess in correct_letters:
#         print(f"You've already guessed {guess}")

#     display=""

#     for letter in chosen_word:
#         if letter == guess:
#             display += letter
#             correct_letters.append(guess)

#         elif letter in correct_letters:
#             display += letter
#         else:
#             display +="_"

#     print("Word to guess: "+ display)

#     if guess not in display:
#         lives -= 1
#         print(f"You guessed {guess}, that's not in the word. You lost a life.")
#         if lives == 0:
#             game_over=True
#             print(f"💀 You Lose! The word was: {chosen_word}")

#     if "_" not in display:
#         game_over=True
#         print(f"🎉 You Won! The word was: {chosen_word}")

#     print (hangman_stages[lives])


import random
import time
import hangman_words

# Classic 90s style ASCII logo
logo = r"""
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                       
"""

# Hangman stages (from full to empty)
hangman_stages = [
"""
   _______
  |/      |
  |       O
  |      /|\\
  |       |
  |      / \\
__|__
""",
"""
   _______
  |/      |
  |       O
  |      /|\\
  |       |
  |      / 
__|__
""",
"""
   _______
  |/      |
  |       O
  |      /|\\
  |       |
  |       
__|__
""",
"""
   _______
  |/      |
  |       O
  |      /|
  |       |
  |       
__|__
""",
"""
   _______
  |/      |
  |       O
  |       |
  |       |
  |       
__|__
""",
"""
   _______
  |/      |
  |       O
  |       
  |       
  |       
__|__
""",
"""
   _______
  |/      |
  |       
  |       
  |       
  |       
__|__
"""
]

# --- GAME START ---
print("\n" + "="*50)
print("🕹️  WELCOME TO RETRO HANGMAN 90s EDITION 🎮")
print("="*50)
time.sleep(1)
print(logo)
time.sleep(1)

# Choose random word
chosen_word = random.choice(hangman_words.word_list)
word_length = len(chosen_word)
lives = 6
correct_letters = []
game_over = False
display = ["_"] * word_length

# Dramatic intro
print("\nGuess the word, one letter at a time...")
time.sleep(1)
print("You have 6 lives. Don’t hang the man!\n")
time.sleep(1)

# Main game loop
while not game_over:
    print(f"\n{' '.join(display)}")
    print(f"Lives left: {lives}  {'❤️ ' * lives}")
    print(hangman_stages[lives])
    guess = input("Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️  Please enter only one letter (a-z).")
        continue

    if guess in correct_letters:
        print(f"🔁 You already guessed '{guess}'. Try again.")
        continue

    correct_letters.append(guess)

    # Check guess
    if guess in chosen_word:
        print("✅ Nice! That letter is in the word.")
    else:
        print("❌ Wrong guess. You lost a life.")
        lives -= 1

    # Update display
    display = [letter if letter in correct_letters else "_" for letter in chosen_word]

    # Check for end conditions
    if "_" not in display:
        game_over = True
        print("\n🎉 YOU WON! The word was:", chosen_word.upper())
    elif lives == 0:
        game_over = True
        print(hangman_stages[0])
        print("\n💀 GAME OVER! The word was:", chosen_word.upper())

# Classic game end message
print("\n" + "="*50)
print("👾 THANKS FOR PLAYING RETRO HANGMAN! 👾")
print("="*50)
