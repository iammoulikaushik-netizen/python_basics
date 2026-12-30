# name = (input("Enter you name :"))
# print("Hey!" + name + " Welcome")
# age = int (input("Enter your age"))
# if age >= 18 and age <= 100:
#     print("you can vote")
# elif age < 18:
#     print ("Minor")
# elif age == 0:
#     print("Not Eligible")
# else :
#     print("you reached your limit, its time to die")



name = input("Enter your name: ")
print("Hey! " + name + " Welcome")

age = int(input("Enter your age: "))
print(f"Your age is {age}")

if age < 0:
    print("Invalid age")

elif age < 18:
    print("Minor")

elif age <= 100:
    print("You can vote")

else:
    print("Please enter a valid age")
















#remove duplicates
"""numbers = [1, 2, 2, 3, 4, 4, 5]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
print(unique)"""


#common element
"""list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
for num in list1:
    if num in list2:
        print(num)
"""

#vowel count
"""text = input("Enter string: ").lower()
count = 0
for ch in text:
    if ch in "aeiou":
        count += 1
print(count)"""

#reverse and letter change
"""name =("python")
a = name.replace("p" , "C")
b = name [:: -1]
print (a)
print(b)"""

#reverse number
"""num =int(input(12345))
b = num [:: -1]
print(b)"""

#multiplication table
"""num = int(input("Enter number:"))
for i in range(1,11):
    print(num,"x" , i,"==",num*i)"""

#positive, negative ,zero
"""num = int(input("Check the number:"))
if num > 0:
    print("Positive")
elif num < 0 :
    print("Negative")
else:
    print("Zero")"""

#largest of two
"""a = int(input("First number:"))
b = int(input("Second number:"))
if  a > b:
    print(a)
else:
    print(b)"""

#even ,odd
"""num = int(input("Enter number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")"""

#addition
"""a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(a + b)"""

#print both name,age
"""name = "Mouli"
age = 20
print(name,age)"""

#hello world
"""name = ("Hello, World")
print(name)"""