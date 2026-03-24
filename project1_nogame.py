#===========PROJECT GOAL==========
# to make a game where computer slects a random no and player tryies to guess it. 
import random 

print("====WELCOME TO THE NUMBER GUESSING  GAME=====")
print("I'M THINKING OF A NUMBER BETWEEN 1 AND 20 ")

secret_number = random.randint(1,30)
while True:
  
  guess =input("Enter a number between 1 and 30 :")

  if not guess.isdigit():
    print("enter a valid no")
    continue
  
  guess = int(guess)
  if guess > secret_number:
    print("to high ! try again.")
  elif guess < secret_number:
    print("to low ! try again.")
  else:
    print("correct ! you guseed the right number")
    break
