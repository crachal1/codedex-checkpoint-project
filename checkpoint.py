# rock paper scissors project
import random
def rps_menu():
    print(f"Time to play Rock, Paper, Scissors.")
    print(f"1 is for '✊' (Rock)")
    print(f"2 is for '✋' (Paper)")
    print(f"3 is for '✌️' (Scissors)")

rps_menu()
player = int(input("Select option 1, 2, or 3."))
computer = random.randint(1, 3)

if player == 1:
    print(f"You chose: ✊")
elif player == 2:
    print(f"You chose: ✋")
else:
    print(f"You chose: ✌️")

if computer == 1:
    print(f"CPU chose: ✊")
elif computer == 2:
    print(f"CPU chose: ✋")
else:
    print(f"CPU chose: ✌️")

if player == 1:
    if computer == 1:
        print(f"You both tie!")
    elif computer == 2:
        print(f"The player lost.")
    else:
        print(f"The player won!")
elif player == 2:
    if computer == 1:
        print(f"The player won!")
    elif computer == 2:
        print(f"You both tie!")
    else:
        print(f"The player lost.")
else:
    if computer == 1:
        print(f"The player lost.")
    elif computer == 2:
        print(f"The player win!")
    else:
        print(f"You both tie!")