import random

random_number = random.randint(1, 100)

# print(random_number)
flag = True
n = int(input("Enter a number between 1 and 100: "))
count = 0
while flag:
    count += 1 
    if n == random_number:
        print(f"You guessed it right! with a {count} try")
        flag = False
    elif n < random_number:
        print("sorry! guess wrong number. Go higher")
        n = int(input("please enter more: "))
    elif n > random_number:
        print("sorry! guess wrong number. Go lower")
        n= int(input("please enter less: "))

