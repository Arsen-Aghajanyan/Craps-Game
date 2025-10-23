import random
#
def roll_dice():
    dice_roll1 = random.randint(1, 6)
    dice_roll2 = random.randint(1, 6)
    total = dice_roll1 + dice_roll2
    print(f"total: {dice_roll1} + {dice_roll2} = {total}")
    return total

def play():
    print("Welcome to Craps")
    input("Press Enter to roll the dice...")
    first_roll = roll_dice()

    if first_roll in (7, 11):
        print("You win!")
        return
    elif first_roll in (2, 3, 12):
        print("You lose!")
        return
    else:
        goal = first_roll
        print(f"Your goal is {goal}. Keep rolling until you get {goal} again to win.")
        print("But if you roll a 7 before that, you lose.")

        while True:
            input("Press Enter to roll the dice...")
            roll = roll_dice()
            if roll == goal:
                print("You win!")
                break
            elif roll == 7:
                print("You lose!")
                break


def main():
    while True:
        play()
        again = input("\nDo you want to play again? (y/n) ").strip().lower()
        if again not in ("y", "yes"):
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()