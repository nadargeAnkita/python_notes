#1 wap to check a data is a sequence/iterable/individual data type
'''
a = eval(input("Enter the data: "))
if isinstance(a, (list, tuple, str)):
    print("Sequence Data Type")
elif isinstance(a, (set, dict)):
    print("Iterable Data Type")
elif isinstance(a, (int, float, complex, bool)):
    print("Individual Data Type")
else:
    print("Unknown Data Type")
'''
#2 wap if input is string return its length,else if input is list pop element,else
#if input is tuple reverse else invalid input
'''
a = eval(input("Enter the data: "))
if isinstance(a, str):
    print("Length of the string:", len(a))
elif isinstance(a, list):
        popped_element = a.pop()
        print("Popped element:", popped_element)
        print("List after popping:", a)
elif isinstance(a, tuple):
    reversed_tuple = a[::-1]
    print("Reversed tuple:", reversed_tuple)
else:
    print("Invalid input")
'''
#3 wap to check a age belongs to category 0 to 17 child and 18 to 30 
#ur adult,31 to 60 ur men,61 to 100 senior citizen,else invalid
'''
age = int(input("Enter your age: "))
if 0 <= age <= 17:
    print("You are a child.")
elif 18 <= age <= 30:
    print("You are an adult.")
elif 31 <= age <= 60:
    print("You are a man.")
elif 61 <= age <= 100:
    print("You are a senior citizen.")
else:
    print("Invalid age.")
'''
#4 wap to take marks of 5 sub,calculate the average if the average is 
# b/w 90-100 print Distinction
#if 75-89 print first class and if it's 60-74 print second class, 
# if 50-59 print Third class,below 50 is fail
'''
sub1 = int(input("Enter marks of Subject 1: "))
sub2 = int(input("Enter marks of Subject 2: "))
sub3 = int(input("Enter marks of Subject 3: "))
sub4 = int(input("Enter marks of Subject 4: "))
sub5 = int(input("Enter marks of Subject 5: "))
average = (sub1 + sub2 + sub3 + sub4 + sub5) / 5

if 90 <= average <= 100:
    print("Distinction")
elif 75 <= average <= 89:
    print("First Class")
elif 60 <= average <= 74:
    print("Second Class")
elif 50 <= average <= 59:
    print("Third Class")
elif 0 <= average < 50:
    print("Fail")
else:
    print("Invalid Marks")
'''
#5 WAP to check whether a given number is divisible by 3 and 5. 
# If the number is divisible by 3 print Fizz, if the number divisible 
# by 5 print 'buzz' if it divisible by both then print fizz buzz 
'''
number = int(input("Enter a number: "))
if number % 3 == 0 and number % 5 == 0:
    print("Fizz Buzz")
elif number % 3 == 0:
    print("Fizz")
elif number % 5 == 0:
    print("Buzz")
else:
    print("Not divisible by either 3 or 5")
'''
#6 WAP to check if a given number is one digit or two digit or 
# three digit or more than 3 digit. If one digit display the one 
# digit, if two digit display the two digit value and so on. 
'''
number = int(input("Enter a number: "))
if -9 <= number <= 9:
    print("One digit")
elif -99 <= number <= 99:
    print("Two digits")
elif -999 <= number <= 999:
    print("Three digits")
else:
    print("More than three digits")
'''
#7 WAP to accept any number from 1-5 and display that number 
# is word form 
'''
a = int(input("Enter a number between 1 and 5: "))
if a == 1:
    print("One")
elif a == 2:
    print("Two")
elif a == 3:
    print("Three")
elif a == 4:
    print("Four")
elif a == 5:
    print("Five")
else:
    print("Invalid input")
'''
#8 WAP to check whether a given character is uppercase or lowercase 
# or special character. if uppercase convert to lowercase or leif 
# lowercase, conver into upper or else display the [revious, given 
# and next characters and display it.] 
'''
a = input("Enter a character: ")
if a.isupper():
    print("Lowercase:", a.lower())
elif a.islower():
    print("Uppercase:", a.upper())
else:
    print("Special character.")
    print("Previous character:", chr(ord(a) - 1))
    print("Given character:", a)
    print("Next character:", chr(ord(a) + 1))
'''
#9 wap  to check given Password length is lessthan 6 print week and length 
# is in between 6 to 8 medium else password length is 9 to 12 strong 
# above print 
'''
password = input("Enter your password: ")
if len(password) < 6:
    print("Weak password")
elif 6 <= len(password) <= 8:
    print("Medium password")
elif 9 <= len(password) <= 12:
    print("Strong password")
else:
    print("Very strong password")   
'''
#10 Create a Login System:

#Correct username and password → Login Successful
#Correct username, wrong password → Incorrect Password
#Wrong username → User Not Found 
'''
username = input("Enter your username: ")
password = input("Enter your password: ")   
if username == "admin" and password == "admin123":
    print("Login Successful")
elif username == "admin" and password != "admin123":
    print("Incorrect Password")
else:
    print("User Not Found")
'''
#11 WAP to classify a given number. If the number is positive and even, 
# print "Positive Even". Else if it is positive and odd, print 
# "Positive Odd". Else if it is negative and even, print 
# "Negative Even". Else if it is negative and odd, print 
# "Negative Odd". Otherwise, print "Zero". 
'''
a = int(input("Enter a number: "))
if a > 0 and a % 2 == 0:
    print("Positive Even")
elif a > 0 and a % 2 != 0:
    print("Positive Odd")
elif a < 0 and a % 2 == 0:
    print("Negative Even")
elif a < 0 and a % 2 != 0:
    print("Negative Odd")
else:
    print("Zero")
'''
#12 WAP to build a simple menu-driven food ordering system. 
# Accept a menu number from the user and display the corresponding 
# food item along with its price. If the entered menu number is 
# invalid, print "Invalid Menu". 
'''
menu_num = int(input("Enter a menu number (1-5): "))
if menu_num == 1:
    print("Food Item: Pizza, Price: $10")
elif menu_num == 2:
    print("Food Item: Burger, Price: $8")
elif menu_num == 3:
    print("Food Item: Pasta, Price: $12")
elif menu_num == 4:
    print("Food Item: Salad, Price: $6")
elif menu_num == 5:
    print("Food Item: Soup, Price: $5")
else:
    print("Invalid Menu")
'''
#13 WAP to check the teacher's mood based on the percentage of 
# assignments submitted by the class.Conditions:If 100% of the 
# assignments are submitted, print "Teacher is Very Happy "          
# .Else if the percentage is between 75% and 99%, print "Teacher is 
# Happy     ".Else if the percentage is between 50% and 74%, print 
# "Teacher is Angry   ".Otherwise (below 50%), print "Surprise Test 
# Tomorrow!  "
'''
percentage = eval(input("Enter the percentage: "))
if percentage == 100:
    print("Teacher is Very Happy")
elif 75 <= percentage <= 99:
    print("Teacher is Happy")
elif 50 <= percentage <= 74:
    print("Teacher is Angry")
else:
    print("Surprise Test Tomorrow!")
'''
#14 WAP to suggest a weekend plan based on the user's money and 
# mobile battery percentage.

#Money ≥ ₹1000 and Battery ≥ 80% → Go on a Trip 🏖️
#Money ≥ ₹500 and Battery ≥ 50% → Watch a Movie 🍿
#Money ≥ ₹200 and Battery ≥ 20% → Go to a Café ☕
#Otherwise → Stay Home and Study Python 🐍 
'''
money = eval(input("Enter your money: "))
battery = eval(input("Enter your mobile battery percentage: ")) 
if money >= 1000 and battery >= 80:
    print("Go on a Trip 🏖️")
elif money >= 500 and battery >= 50:
    print("Watch a Movie 🍿")
elif money >= 200 and battery >= 20:
    print("Go to a Café ☕")
else:
    print("Stay Home and Study Python 🐍")
'''
