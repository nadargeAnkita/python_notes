#1. Write a program to check if a number is positive.
'''
num = int(input("Enter the number: "))
if num > 0:
    print(" the no  is good",num)
'''
#2. Write a program to check if a number is negative.
'''
num = int(input("Enter the number: "))
if num < 0:
    print(f"The given number {num} is negative")
'''
#3. Write a program to check if a number is zero.
'''
num = int(input("Enter the number: "))
if num == 0:
    print(f"The given number {num} is zero")
'''
#4. Write a program to check whether a number is greater than 100.
'''
num = int(input("Enter the number: "))
if num > 100:
    print(f"The given number {num} is greater than 100")
'''
#5. Write a program to print "Even Number" if a number is even.
'''
num = int(input("Enter the number: "))
if num % 2 == 0:
    print(f"The given number {num} is Even Number.")
'''
'''
num = int(input("Enter the number: "))
if (num // 2)*2 == num:
    print(f"The given number {num} is Even Number.")
'''
'''
num = int(input("Enter the number: "))
if (num & 1) == 0:
    print(f"The given number {num} is Even Number.")
'''
#6. Write a program to print "Odd Number" if a number is odd.
'''
num = int(input("Enter the number: "))
if num % 2 == 1:
    print(f"The given number {num} is Odd Number.")
'''
'''
num = int(input("Enter the number: "))
if num % 2 != 0:
    print(f"The given number {num} is Odd Number.")
'''
#7. Write a program to check if a person is eligible to vote (age ≥ 18).
'''
age = int(input("Enter the Age: "))
if age >= 18:
    print("The Person is eligible to vote")
'''
#8. Write a program to check if a student passed (marks ≥ 35).
'''
marks = int(input("Enter the marks: "))
if marks >= 35:
    print(f"Student passed with {marks} marks.")
'''
#9. Write a program to check if the temperature is above 40°C.
'''
temp = int(input("Enter the Temperature: "))
if temp > 40:
    print(f"The temperature {temp} is above 40 degree ")
'''
#10. Write a program to check if a salary is greater than 50,000.
'''
sal = int(input("Enter the salary: "))
if sal > 50000:
    print(f"Salary {sal} is greater than 50,000")
'''


#11. Check whether a number is divisible by 5.
'''
num = int(input("Enter the Number: "))
if num % 5 == 0:
    print(f"The number {num} is divisible by 5")
'''
#12. Check whether a number is divisible by 10.
'''
num = int(input("Enter the number: "))
if num % 10 == 0:
    print(f"The number {num} is divisible by 10")
'''
#13. Check whether a number is divisible by 7.
'''
num = int(input("Enter the number: "))
if num % 7 == 0:
    print(f"The number {num} is dividible by 7")
'''
#14. Check whether a number is divisible by both 2 and 3.
'''
num = int(input("Enter the number: "))
if num % 2 == 0 and num % 3 == 0:
    print(f"The given number {num} is divisible by both 2 and 3")
'''
#15. Check whether a number leaves remainder 1 when divided by 5.
'''
num = int(input("Enter the number: "))
if num % 5 == 1:
    print(f"The given number {num} leaves remainder 1 when divided by 5")
'''
#16. Check if a number is a multiple of 8.
'''
num = int(input("Enter the number: "))
if num % 8 == 0:
    print(f"The given number {num} is multiple of 8")
'''
#17. Check if a number is greater than 50 and even.
'''
num = int(input("Enter the number: "))
if num > 50 and num % 2 == 0:
    print("number is valid")
'''
#18. Check if a number is less than 0.
'''
num = int(input("Enter the number: "))
if num < 0:
    print(f"The given number {num} is less than 0.")
'''
#19. Check if a number is between 10 and 20.
'''
num = int(input("Enter the number: "))
if num > 10 and num < 20:
    print(f"The given number {num} is between 10 and 20")
'''
#20. Check if a number is outside the range 1–100.
'''
num = int(input("Enter the number: "))
if num < 1 or num > 100:
    print(f"The given number is outside the range 1-100.")
'''
#21. Check if a string starts with "A".
'''
a = input("Enter string : ")
if a.startswith("A"):
    print(f"The given sentence startswith 'A'")
'''
#22. Check if a string ends with "y".
'''
a = input("Enter the string: ")
if a.endswith("y"):
    print(f"The given sentence ends with 'y'")
'''
#23. Check if a string is completely uppercase.
'''
a = input("Enter the string: ")
if a.isupper():
    print(f"The given string is completely uppercase")
'''
#24. Check if a string is completely lowercase.
'''
a = input("Enter the string: ")
if a.islower():
    print(f"The given string is completely lowercase")
'''
#25. Check if a string contains only digits.
'''
a = input("Enter string: ")
if a.isdigit():
    print(f"The given string contains only digits")
'''
#26. Check if a string contains only alphabets.
'''
a = input("Enter string: ")
if a.isalpha():
    print(f"The given string contains only alphabets")
'''
#27. Check if a string is a valid identifier.
'''
a = input("Enter string: ")
if a.isidentifier():
    print(f"The given string {a} is a valid identifier")
'''
#28. Check if the first character is uppercase.
'''
a = input("Enter string: ")
if a and a[0].isupper():
    print(f"The given string '{a}' have the first character uppercase")
'''
#29. Check if the length of a string is greater than 10.
'''
a = input("Enter the string: ")
if len(a) > 10:
    print(f"The length of given string '{a}' is greater than 10")
'''
#30. Check if a string contains the word "Python".
'''
a = input("Enter the string: ")
if "Python" in a:
    print("The string contains 'Python'.")
'''
#31. Check if age is greater than 18 and salary is above 30,000.
'''
age = int(input("Enter the Age: "))
sal = int(input("Enter the salary: "))
if age > 18 and sal > 30000:
    print(f"Age {age} and Salary {sal} satisfy the condition.")
'''
#32. Check if marks are above 80 and attendance is above 75%.
'''
marks = int(input("Enter the marks: "))
attend = int(input("Enter the attendance: "))
if marks > 80 and attend > 75:
    print(f"The Marks {marks} and Attendance {attend} satisfies the condition.")
'''
#33. Check if the username is "admin" and password length is greater than 8.
'''
username = input("Enter the username: ")
password = input("Enter the Password: ")
if username == "admin" and len(password) > 8:
    print("Valid")
'''
#34. Check if a number is positive and even.
'''
num  = int(input("Enter the number: "))
if num > 0 and num % 2 == 0:
    print(f"The given number {num} is positive and even")
'''               
#35. Check if a number is divisible by both 4 and 6.
'''
num = int(input("Enter the number: "))
if num % 4 == 0 and num % 6 == 0:
    print(f"The given number {num} is divisible by both 4 and 6")
'''
#36. Check if a character is a vowel.
'''
a = input("Enter the character: ")
if a == 'a' or a == 'e' or a == 'i' or a == 'o' or a == 'u' or a == 'A' or a == 'E' or a == 'I' or a == 'O' or a == 'U':
    print(f"The given character {a} is vowel")
'''
'''
a = input("Enter the character: ")
if a in "aeiouAEIOU":
    print(f"The given character {a} is vowel")
'''
#37. Check if a number is between 100 and 999.
'''
num = int(input("Enter the number: "))
if num > 100 and num < 999:
    print(f"The given number {num} is between 100 and 999")
'''
#38. Check if a person is both an adult and a citizen.
'''
age = int(input("Enter age: "))
citizen = input("Are you a citizen?: ")
if age >= 18 and citizen.lower() == "yes":
    print("The person is an adult and a citizen.")
'''
#39. Check if a number is greater than 50 or divisible by 7.
'''
num = int(input("Enter the number: "))
if num > 50 or num % 7 == 0:
    print(f"The given number {num} is valid")
'''
#40. Check if a string is not empty.
'''
a = input("Enter a string: ")
if a != "":
    print(f'The given string is not empty')
'''
