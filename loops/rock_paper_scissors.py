
import random


flag = True
while flag:
    computer_input = random.randint(1,3)
    user_input = int(input(" Enter a input between 1 to 3 where 1 = 'ROCK' 2 = 'PAPER' and 3 ='SCISSORS' : "))

    names = ["","ROCK","PAPER","SCISSORS"]

    if (user_input == 3 and computer_input == 2) or (user_input == 1 and computer_input == 3) or (user_input == 2 and computer_input == 1) :
        print(f"Congratulation! You won the game.Your input:{names[user_input]} and Opposion input:{names[computer_input]}")
        flag = False
    elif user_input == computer_input:
        print(f"Draw. Next round! Your input:{names[user_input]} and Opposion input:{names[computer_input]}")
        flag = False
            
    else:
        print(f"You loose! Please try again. Your input : '{names[user_input]}' and Opposion input : '{names[computer_input]}' ")
        flag = False
        
