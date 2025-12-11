#Simple rolling dice
#output is 2 numbers
#user input, do you want to roll dice
import random

def roll_dice():
    return random.randint(1, 6)

print("🎲 Dice Rolling Game 🎲")

while True:
    user_input = input("Press Enter to roll the dice or type 'q' to quit: ").strip().lower()

    if user_input == 'q':
        print("Game ended. Goodbye!")
        break

    result = roll_dice()
    print(f"You rolled: {result}\n")















