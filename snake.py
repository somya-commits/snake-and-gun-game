import random

def game_win(user,computer):
    if user==computer:
        return None

    #Snake vs Water
    if user=='S' and computer=='W':
        return True

    if user=='W' and computer=='S':
        return False

    #Water vs Gun
    if user=='W' and computer=='G':
        return True
    
    if user=='G' and computer=='W':
        return False

    #Gun vs Snake
    if user=='G' and computer=='S':
        return True

    if user=='S' and computer=='G':
        return False


rand_no = random.randint(1,3)

print("Computer's turn: Snake(S), Water(W), or Gun(G)")
if rand_no ==1:
    computer ='S'
elif rand_no ==2:
    computer ='W'
else:
    computer ='G'

user = input("Your turn: Snake(S), Water(W),  Gun(G): ").lower()

result = game_win(user,computer)    #Returns true if you win
print(f"\nYou chose: {user} ")
print(f"\nComputer chose: {computer} ")

if result is None:
    print("The game is a tie!")
elif result:
    print("You win!")
else:
    print("You lose!")