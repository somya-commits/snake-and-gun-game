
import random

def game_win(user, computer):

    if user == computer:
        return None

    # Snake vs Water
    if user == 'S' and computer == 'W':
        return False

    if user == 'W' and computer == 'S':
        return True

    # Water vs Gun
    if user == 'W' and computer == 'G':
        return False

    if user == 'G' and computer == 'W':
        return True

    # Gun vs Snake
    if user == 'G' and computer == 'S':
        return False

    if user == 'S' and computer == 'G':
        return True


# Computer's turn
rand_no = random.randint(1, 3)

print("Computer's turn: Snake(S), Water(W), or Gun(G)")

if rand_no == 1:
    computer = 'S'
elif rand_no == 2:
    computer = 'W'
else:
    computer = 'G'


# User's turn
user = input("Your turn: Snake(S), Water(W), Gun(G): ").strip().upper()

# Validate user input
if user not in ['S', 'W', 'G']:
    print("Invalid choice! Please enter S, W, or G.")

else:
    result = game_win(user, computer)

    print("\nYou chose:", user)
    print("Computer chose:", computer)

    if result is None:
        print("The game is a tie!")

    elif result:
        print("Congratulations! You win!")

    else:
        print("You lose!")
