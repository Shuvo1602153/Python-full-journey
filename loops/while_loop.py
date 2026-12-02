# #number reverse printing

n = int(input("Enter any number: "))

# rev = 0
# while n > 0:
#     rev = rev * 10 + n % 10
#     n = n//10

# print(f"Reverse of the number is: {rev}")



"""palindrome"""
rev = 0
copy = n 
while n > 0:
    rev = rev * 10 + n % 10
    n = n//10 

if rev == copy:
    print(f"{copy} is a palindrome number")
else:
    print(f"{copy} is not a palindrome number")









