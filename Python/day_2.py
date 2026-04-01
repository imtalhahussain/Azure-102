##functions & variables 

"""
def get_choices():
    choice_1 = "Talha"
    choice_2 = "Hussain"
    return choice_1
response = get_choices()
print(response)
"""

##Dictionaries : Used to store data values and key value pairs
"""
def my_name():
    First_name = input("Enter Your first name ")
    Second_name = input("Enter Your Second name " )
    full_name = {"First Name" : First_name,"Second Name" : Second_name}
    return full_name
fullname = my_name()
print(fullname)
"""
#Librarires, Lists & Methods
"""
## LIbrarires - Libraries are collection of pre-written code modules that you can reuse to perform common tasks efficiently
## Lists - 
1. ordered - Elements keep their insertion in order, so indexing and slicing always return predictable results.
2. Mutable - Lists can be changed after creation. Operations like append(), remove(), or assignment (a[0] = 10) directly modify the same list.
3. Allows Duplicates - Lists can store the same value multiple times without restriction. This is useful for counting, frequency analysis, or maintaining repeated data entries.
## Methods - 
"""
#If statement 
"""
import random

def get_choice():
    my_player = input("What is your choice (rock, paper, scissors) ")
    options = ["Rock", "Paper", "Sissors"]
    my_computer = random.choice(options)
    choices = {"player" : my_player,"computer" : my_computer}
    return choices
def check_win(player, computer):
    print(f"You chose {player}, computer chose {computer}")
    if player == computer:
        return "It's a tie!"
    elif player == "Rock": 
        if computer =="Paper":
            return "Computer won"
        else:
            return "Player won"
    elif player == "Paper":
        if computer =="Scissors":
            return "Computer won"
        else:
            return "Player won"
    elif player == "Scissors":
        if computer =="Rock":
            return "Computer won"
        else:
            return "Player won"
    
choices = get_choice()
result = check_win(choices["player"], choices["computer"])
print(result)
"""
import random
def get_random():
    my_user = input("Guess the Number (From 1-10) ")
    options = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    my_comp = random.choice(options)
    choices = {"player" : my_user, "computer" : my_comp}
    return choices
def check_win(player,computer):
    if player == computer:
        return "You got it!"
    elif player > computer:
        return "Higher"
    else:
        return "Lower"
    
choices = get_random()
result = check_win(choices["player"], choices["computer"])
print(result)

