#==========PROJECT GOAL===============
#TO MAKE A SIMPLE ROCK PAPER GAME WHERE USER ENTER A CHOICE AND IF IT IS RIGHT
#USER WIN AND WHEN GAME END PLAYER GET THE SCORE

import random

choice = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

print("🎮 Rock–Paper–Scissors Game!")
print("Type 'exit' to stop the game.\n")

while True:
    user = input("choose rock/paper/scissors: ").lower()

    if user == "exit":
        print("/n GAME OVER")
        print(f"/n YOUR SCORE :{user_score}")
        print(f"COMPUTER SCORE :{computer_score} ")
        break
    if user not in choice:
        print("\n invalid choice ! try again")
        continue

    computer = random.choice(choice)
    print(f'computer chose :{computer}')

    if user == computer:
        print("IT'S A TIE")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win this round! 🎉\n")
        user_score +=1
    else:
        print("computer wins this rounnd! ")
        computer_score +=1


