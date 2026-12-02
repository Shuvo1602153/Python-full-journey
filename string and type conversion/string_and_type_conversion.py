# a ='5'

# print(ord(a))   # ord()     -> this function use for finding a character unicode value

b = "Hello! how are you"
# print(b)

# for index,character in enumerate(b):   # enumerate() function is used for index all the string characters
#     print(f"{index}:{character}")



#   for value in b:
#    print(b[value]) এটা এরর আসবে কারণ এখানে ভ্যালু হলো একটা ক্যারেক্টার কিন্তু b[integer] হয় আর তাই b[value] হবে না 



for i in range (len(b)):  # এখানে ই ইন্টিজার সংখ্যা 
    print(b[i])





#                                """STRING SLICING"""

#                                STRING[START:STOP:STEPS]

print(b[:5:])
print(b[7:10:])
print(b[-3::])
