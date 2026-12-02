n = input("Enter a number: ")

# for i in range(n):
#     print("hello world")
#2  natural numbers
# for i in range(n):
#     print(i+1,)

#3 Reverse for loop — print n down to 1

# for i in range (n,0,-1):
#     print(i)

# Q4
# Print the multiplication table of a number.
# for i in range(10):
#     print(f"{n} * {i+1} = {n * (i+1)}")

# Q5
# Sum of first n natural numbers.
# sum = 0
# for i in range(n):
#     sum += i+1
# print(sum)

# Q6
# Factorial of a number.
# factorial = 1
# for i in range(n):
#     factorial *= i+1
# print(factorial)


# Q7
# Print sum of all even and odd numbers in a range separately.
# eve_sum = 0 
# odd_sum = 0

# for i in range (1,11):
#     if i%2 == 0:
#         eve_sum += i
#     else:  
#         odd_sum += i

# print(f"Sum of even numbers: {eve_sum}")
# print(f"Sum of odd numbers: {odd_sum}")


# Q8
# Print all factors of a number.
# for i in range (n+1):
#     if n % (i+1) == 0:
#         print(f"{i+1} is a factor of {n}")



# Q9
# Check if a number is perfect (sum of factors = the number itself).
# factor_sum = 0
# for i in range(1, n+1):
#     if n % i == 0 and i != n:
#         factor_sum += i
# if factor_sum == n:
#     print(f"{n} is a perfect number")
# else:
#     print(f"{n} is not a perfect number")


# Q10
# Check if a number is prime.
# for i in range (2,n):
#     if n % i == 0:
#         print(f"{n} is not a prime number")
#         break
#     else:
#         print(f"{n} is a prime number")
#         break

# Q11
# Reverse a string without using built-in functions.
# print(n[-1::-1])



# Q12
# Check if a string is a palindrome.
# if n[-1::-1].lower() == n.lower():
#     print(f"{n} is a palindrome")
# else:
#     print(f"{n} is not a palindrome")




# Q13
# Count letters, digits, and special symbols in a string.
# letters = []
# digits = []
# symbols = []

# for char in n :
#     if char.isalpha():
#         letters.append(char)
#     elif char.isdigit():
#         digits.append(char)
#     else:
#         symbols.append(char)
# print(f"Letters: {letters}")
# print(f"Digits: {digits}")
# print(f"Symbols: {symbols}")