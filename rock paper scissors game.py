"""
WORKFLOW OF PROJECT
1- Input from user
2- Computer choice (random)
3- Result print 

Cases: 
Rock - Rock = Draw 
Rock - Paper = Paper wins 
Rock - Scissors = Rock wins
Paper - Rock = Paper wins
Paper - Paper = Draw 
Paper - Scissors = Scissors wins
Scissors - Rock = Rock wins
Scissors - Paper = Scissors wins
Scissors - Scissors = Draw 

"""

import random
item_list = ["Rock", "Paper", "Scissors"]

user_choice = input("Enter your choice (Rock, Paper, Scissors): ")
computer_choice = random.choice(item_list)

print(f"User choice: {user_choice}, Computer Choice = {computer_choice}")

if user_choice == computer_choice: 
    print("Draw")

elif user_choice == "Rock":
    if computer_choice == "Paper":
        print("Paper wins")
    else:
        print("Rock wins")

elif user_choice == "Paper":
    if computer_choice == "Scissors":
        print("Scissors wins")
    else:
        print("Paper wins")

elif user_choice == "Scissors": 
    if computer_choice == "Rock":
        print("Rock wins")
    else:
        print("Scissors wins")


