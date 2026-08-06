# my first python project

import random

def stone_paper_scissor():
    choices=["stone","paper"  ,"scissor"  ]
    print("Welcome to Game !!!!!")
    user_choice=input("Enter your choice (Stone/Paper/Scissor): ").lower()

    if(user_choice not in choices):
        print ("Enter valid choice")
    
    comp_choice= random.choice(choices)
    print(f"PC choose: {comp_choice}")

    if(comp_choice==user_choice):
        print("It's A Tie, Try Again!!!")
    elif(comp_choice== "stone" and user_choice=="paper"):
        print("You Win Congo!!!")
    elif(comp_choice== "stone" and user_choice=="scissor"):
        print("You lose !!!")
    elif(comp_choice== "paper" and user_choice=="scissor"):
        print("You Win Congo!!!")
    elif(comp_choice== "paper" and user_choice=="stone"):
        print("You lose !!!")
    elif(comp_choice== "scissor" and user_choice=="paper"):
        print("You lose !!!")
    elif(comp_choice== "scissor" and user_choice=="stone"):
        print("You Win Congo!!!")

    

# run
stone_paper_scissor()