# if - else statement
#1 WAP to check whether a number is positive or negative. If Positive print positive message or else print Negative Number.
'''
num = int(input("Enter the number: "))
if num > 0:
    print("Positive number")
else:
    print("Negative number")
'''
#2 WAP to check whether a number is even or odd. If even, print message an even or else print message as odd.
'''
num = int(input("Enter the number: "))
if num % 2 == 0:
    print("Number is even")
else:
    print("Number is Odd")
'''
#3 Write a program to check whether a given number is greater than 10 or not. if it is greater than 10 print message as greater or
#else print that number with not a greater than.
'''
num = int(input("Enter the number: "))
if num > 10:
    print("Greater than 10")
else:
    print("Less than 10")
'''
#4 WAP to check whether the given two input numbers are divisible by 3 and 5. If it
#is divisible, print “Good Morning”, if it is not divisible print “Good Evening”.
'''
num1 = int(input("Enter num1: "))
if num1 % 3 == 0 and num1 % 5 == 0:
    print("Good Morning")
else:
    print("Good Evening")
'''
#WAP to accept two integers and check whether those two values are equal or not.
#If equal, multiply to value or else to display the quotation value.
'''
num1 = int(input("Enter the number1: "))
num2 = int(input("Enter the number2: "))
if num1 == num2:
    print(num1*num2)
else:
    print(num1/num2)
'''
#5 WAP to find the largest of two numbers.
'''
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
if num1 > num2:
    print(f"{num1} is greater than {num2}")
else:
    print(f"{num2} is greater than {num1}")
'''
#6 WAP to the given number integer, if n is greater than 21,print the absolute
#difference between n and 21 otherwise print twice the absolute difference.
'''
num = int(input("Enter the number: "))
if num > 21:
    print(num - 21)
else:
    print(2*(21-num))
'''
#7 WAP to check whether the given number is even or odd. If it is even then make
#it as an odd number, if it is an odd number then make it as even number.
'''
num = int(input("Enter the number: "))
if num % 2 == 0:
    print(num+1)
else:
    print(num+1)
'''
#8 WAP to check whether the given number is divisible by 3 or not if yes, print the
#number or else print the cube of the numbers.
'''
num = int(input("Enter the number: "))
if num % 3 == 0:
    print(num)
else:
    print(num**3)
'''
#9 WAP to check whether the given input is divisible by 3 and 5. If yes print the
#actual number or else print string of that number.
'''
num = int(input("Enter the number: "))
if num % 3 == 0 and num % 5 == 0:
    print(num)
else:
    print(str(num))
    print(type(str(num)))
'''
#10 WAP to check whether the given number lies between 1 to 19, if it is true square
#that number or else false cube that number and display the number.
'''
num = int(input("Enter the number: "))
if 1 < num < 19:
    print(num**2)
else:
    print(num**3)
'''
#11 WAP to check whether the student has passed or failed. If the student got more
#than 40 marks, print ‘PASS’ along with those marks, if it is not printed ‘FAIL’ along
#with those marks.
'''
marks = int(input("Enter the marks: "))
if marks > 40:
    print("PASS")
else:
    print("FAIL")
'''
#12 WAP to check whether a given value is even and in range of 
# 47 to 58. if condition is True, to perform display the ascii character. 
# or else to
#perform floor division with 5 and display it.
'''
num = int(input("Enter the number: "))
if num % 2 == 0 and 47 < num < 58:
    print(chr(num)) 
else:
    print(num // 5)
'''
#13 WAP to check whether a given value is less than 125 and in between 47 to 125 or
# not. if condition is True, to perform store the given value as key and value as a
# character into the dict or else to append the value in list and display it.
'''
num = int(input("Enter the number: "))
if num < 125 and 47 <= num <= 125:
    d = {}
    d[num] = chr(num)
    print(d)
else:
    l = []
    l.append(num)
    print(l)
'''
#14 WAP to check whether a given character is in the alphabet or not. if alphabet,
#display the alphabet with character or else display the not alphabet with
#character.
'''
a = input("Enter the character: ")
if a.isalpha():
    print(f"{a} is an alphabet")
else:
    print(f"{a} is not an alphabet")
'''
#15 WAP to check whether a given character is uppercase or other character. if
#uppercase, display the uppercase with character or else display the other
#character with character.
'''
a = input("Enter the character: ")
if a.isupper():
    print(f"{a} is an uppercase character")
else:
    print(f"{a} is not an uppercase character")
''' 
#16 WAP to check whether a given character is lowercase or other character. if
#lowercase, display the lowercase with character or else display the other
#character with character.
'''
a = input("Enter the character: ")
if a.islower():
    print(f"{a} is a lowercase character")  
else:
    print(f"{a} is not a lowercase character")
'''
#17 WAP to check whether a given character is uppercase or other character. if
#uppercase, convert to lowercase .or else display the ascii number.
'''
a = input("Enter the character: ")
if a.isupper():
    print(a.lower())    
else:
    print(ord(a))
'''
#18 WAP to check whether the given character is in lowercase or uppercase. If it is
#in lowercase, convert it into uppercase, or else it is in uppercase and convert it
#into lowercase. Display the value.
'''
a = input("Enter the character: ")
if a.islower():
    print(a.upper())
else:
    print(a.lower())
'''
#19 WAP to check whether the given string of the first character is a special symbol
#or not. If a special symbol, to extract and display the middle character or else to
#reverse the string and display the half of the string.
'''
a = input("Enter the string: ")
if not a[0].isalnum():
    mid_index = len(a) // 2
    print(f"Middle character: {a[mid_index]}")
else:
    rev = a[::-1]
    print(f"Reversed string: {rev}")
    print(f"Half of the string: {rev[:len(a)//2]}")
'''
#20 WAP to check whether the input character is a vowel or not. If it is vowel print
#‘VOWEL’ along with that character, if it is not just print ‘CONSONANT’.
'''
a = input("Enter the character: ")
if a in "aeiouAEIOU":
    print(f"{a} is a VOWEL")
else:
    print(f"{a} is a CONSONANT")
'''
#21 WAP to check whether a given character is a vowel or consonant. if vowel, to
#print the next character of a given character or else print previous characters.
'''
a = input("Enter the character: ")
if a in "aeiouAEIOU":
    next_char = chr(ord(a) + 1)
    print(f"Next character of {a} is {next_char}")
else:
    prev_char = chr(ord(a) - 1)
    print(f"Previous character of {a} is {prev_char}")
'''
#22 WAP to check whether a given string of first character is alphabet or not
#if the alphabet prints, reverse the string or else print the middle character.
'''
a = input("Enter the string: ")
if a[0].isalpha():
    print(f"Reversed string: {a[::-1]}")
else:
    mid_index = len(a) // 2
    print(f"Middle character: {a[mid_index]}")
'''
#23 WAP to check whether the given input character is uppercase or lowercase. If
#the input character is upper case convert into lower case and vice versa.
'''
a = input("Enter the character: ")
if a.isupper():
    print(a.lower())
else:
    print(a.upper())
'''
#24 WAP to check whether a given string is less than 3 characters, to print the entire
#string otherwise to print after third positions to the remaining string.
'''
a = input("Enter the string: ")
if len(a) < 3:
    print(a)
else:
    print(a[3:])
'''
#25 WAP to check whether a given length of the string is even or not. if even, to
#append the new string called "bye" or else print the first and last characters.
'''
a = input("Enter the string: ")
if len(a) % 2 == 0:
    print(a + "bye")
else:
    print(a[0] + a[-1])
'''
#26 WAP to check whether a given length of the string is odd or not. if odd, to append
#the new string("Haii") from the starting of the given string, or else to avoid the
#starting character and ending character of the given
#string and to display the remaining characters.
'''
a = input("Enter the string: ")
if len(a) % 2 != 0:
    print("Haii" + a)
else:
    print(a[1:-1])
'''
#27 WAP to check whether the last of the given string is a special character or not, if
#the special character prints reverse the string except the last character or else to
#check if the length of the string is odd or not, if odd to extract the middle
#character to the end of the string.
'''
a = input("Enter the string: ")
if not a[-1].isalnum():
    print(a[:-1][::-1])
else:
    if len(a) % 2 != 0:
        print(a[len(a)//2:])
'''
#28 WAP to check whether a given year is a leap year or not. if leap year, print leap
#year or else not a leap year
'''
a = int(input("Enter the year: "))
if (a % 4 == 0)  or (a % 400 == 0):
    print(f"{a} is a leap year")
else:
    print(f"{a} is not a leap year")
'''
#29 WAP to find out the greatest of two numbers and display the greatest number. if
#the greatest number, display the greatest message with value.
'''
a = int(input("Enter num1: "))
b = int(input("Enter num2: "))
if a > b:
    print(f"{a} is the greatest number")
else:
    print(f"{b} is the greatest number")
'''
#30 WAP to check whether the given value is present inside the given collection or
#not.if value is present, display the value is available or else the value is not
#present.
'''
value = input("Enter the value: ")
collection = input("Enter the collection: ")
if value in collection:
    print(f"{value} is available")
else:
    print(f"{value} is not available")
'''
#31 WAP whether a given string, if string length is more than 2, then it displays a new
#string with the first and last characters switched, otherwise the display the 3
#copies of given string.
'''
a = input("Enter the string: ")
if len(a) > 2:
    print(a[-1] + a[1:-1] + a[0])
else:
    print(a * 3)
'''
#32 WAP to check whether a given value is a list and first and last values should be
#integer if condition is satisfied first value is True division by 3 and perform the
#bitwise not for last value and those result values are stored in same positions in
#given list or else, to perform length of the collection power by 2 and display
#value
'''
value = eval(input("Enter the value: "))
if isinstance(value, list) and isinstance(value[0], int) and isinstance(value[-1], int):
    value[0] = value[0] / 3
    value[-1] = ~value[-1]
    print(value)
else:
    print(len(value) ** 2)
'''
#33 WAP to check whether a given value is a string or not and length of the value
#should be more than 7, if condition is satisfied to append the new string in the
#middle of the given string or else to perform the replications with 3 and display
#the result.
'''
a = input("Enter the value: ")
new_string = input("Enter new string: ")
if isinstance(a, str) and len(a) > 7:
    mid_index = len(a) // 2
    a = a[0:mid_index] + new_string + " " + a[mid_index+1:]
    print(a)
else:
    print(a * 3)
'''
'''
a = input("Enter the value: ")
low = 0
high = len(a) - 1
if isinstance(a, str) and len(a) > 7:
    sub_string = input("Enter new string: ")
    mid = (low + high) // 2
    a = a[:mid:] + sub_string + a[mid+1::]
    print(a)
else:
    print(a*3)
'''
#34 WAP to check if the given string of first and second character should be sequence
#or not. if the sequence prints the first, second and last two characters, or else the
#first half string is reversed and the remaining half string should be normal and
#display it.
'''
a = input("Enter the string: ")
if ord(a[1]) - ord(a[0])== 1:
    print(a[0], a[1], a[-2:])   
else:
    print(a[:len(a)//2][::-1] + a[len(a)//2:])
'''
#35 WAP to check whether a given value is present inside the collection or not. If
#present, print the value or else print value is not found.
'''
value = input("Enter the value: ")
collection = input("Enter the collection: ")
if value in collection:
    print(f"{value} is available")
else:
    print(f"{value} is not available")
'''
#36 WAP to check whether a given key is present in the dict or not. if key is present:
# display the value or else add key and new value inside the dict.
# d = eval(input("Enter the dict: "))
# a = eval(input("Enter the key: "))
# if a in d:
#     print(d[a])
# else:
#     d[a] = 10
#     print(d)

#37 WAP to check whether a given collection is set or not. if set, append the new
#value, or else eliminate the duplicate values in collection. final results should be
#set type.
'''
a = eval(input("Enter the collection: "))
if isinstance(a, set):
    a.add(10)
    print(a)
else:
    a = set(a)
    print(a)
'''
#38 WAP to read the age of a candidate and determine whether it is eligible for
#his/her own vote or not.it eligible print age and eligible messages or else print
#not eligible.
'''
age = int(input("Enter the age: "))
if age >= 18:
    print(f"{age} is eligible for vote")
else:
    print(f"{age} is not eligible for vote")
'''
#39 WAP to check whether a given value is even and in between 47 to 58 and not in
#0 or odd. if condition is True, to perform display the ascii character or else to
#perform floor division with 5 and display it.
'''
value = int(input("Enter the value: "))
if value % 2 == 0 and 47 <= value <= 58 and a!=0:
    print(chr(value))
else:
    print(value // 5)
'''
#40 WAP to check whether the given string is palindrome or not if it is a palindrome
#string palindrome along with the string if it is not a palindrome print not
#palindrome
'''
a = input("Enter the string: ")
if a == a[::-1]:
    print(f"{a} is a palindrome")
else:
    print(f"{a} is not a palindrome")
'''
#41 WAP to check length of both string collections are equal or not. if both are equal
#print the concat the two strings and display, or else if any one of the collection
#not equal print both the collections with lengths
'''
a = input("Enter the first string: ")
b = input("Enter the second string: ")
if len(a) == len(b):
    print(a + b)
else:
    print(a, len(a))
    print(b, len(b))
'''
#42 WAP to check whether both given values point to the same memory location or
#not. if it is true print the middle item of the second collection, or else if it is false
#print the first item and last item of the first collection along with the memory
#address.
'''
a = eval(input("Enter the first collection: "))
b = eval(input("Enter the second collection: "))
if id(a) == id(b):
    print("Middle item of the second collection:", b[len(b)//2])
else:
    print(a[0], a[-1], id(a))
'''
#43 WAP to check whether a given string collection is more than ten, and the first +
#last character of the ascii values should be divisible by 5, if condition is satisfied
#print first, middle, last characters ASCII values or else print the string three
#times.
'''
a = input("Enter the string: ")
if len(a) > 10 and (ord(a[0]) + ord(a[-1])) % 5 == 0:
    print(ord(a[0]), ord(a[-1]), ord(a[len(a)//2]))
else:
    print(a * 3)
'''
#44 WAP to check whether the middle of the item present in the list is string data type
#or not if it is string print that list or else if it is not string then print that middle
#item.
'''
a = eval(input("Enter the list: "))
if isinstance(a[len(a)//2], str):
    print(a)
else:
    print(a[len(a)//2])
'''
#45 WAP Given a string, return a new string where the first and last characters have
#been exchanged.
'''
a = input("Enter the string: ")
if len(a) > 1:
    print(a[-1] + a[1:-1] + a[0])
else:
    print(a)
'''
#46 Write a program to find out such numbers which are divisible by 7 but are not a
#multiple of 5. Both the conditional is satisfied and print actual value. if one
#condition is not satisfied actual number is multiply by 4 and print result
'''
a = int(input("Enter the number: "))
if a % 7 == 0 and a % 5 != 0:
    print(a)
else:
    print(a * 4)
'''
#47 WAP to check whether two values are pointing to the same memory address or
#not. If the same memory displays the address or else displays the two values
#addresses.
'''
a = eval(input("Enter the first value: "))
b = eval(input("Enter the second value: "))
if id(a) == id(b):
    print("Both values point to the same memory address:", id(a))
else:
    print("Values point to different memory addresses:")
    print("First value:", a, "Address:", id(a))
    print("Second value:", b, "Address:", id(b))
'''
#48 WAP to check whether a given input character is a special symbol or not if it is a
#special symbol then print that character three times and tell print that character
#5 times.
'''
a = input("Enter the character: ")
if not a.isalnum():
    print(a * 3)
else:
    print(a * 5)
'''
#49 WAP to check length of both string collections equal or not if it is equal print the
#connection of any one of the collections if it is not equal print both the collection.
'''
a = input("Enter the first string: ")
b = input("Enter the second string: ")
if len(a) == len(b):
    print(a)
else:
    print(a)
    print(b)
'''
#50 WAP To check whether both input variables point to the same memory location
#or not if it is true print the last item of the second collection, if it is false print the
#first item of the first collection along with the memory address.
'''
a = eval(input("Enter the first collection: "))
b = eval(input("Enter the second collection: "))
if id(a) == id(b):
    print(b[-1])
else:
    print(a[0], "Memory address:", id(a))
'''
#51 WAP to print the string collection five times when the length of the string
#collection should be more than 3 and the middle character of the string should
#be vowel and the first character ASCII value should be even, to print the previous
#character of middle character, or else if ASCII value is odd then print the string
#three times as print that string.
'''
a = input("Enter the string: ")
if len(a) > 3 and a[len(a)//2] in "aeiouAEIOU" and ord(a[0]) % 2 == 0:
    print(chr(ord(a[len(a)//2]) - 1))
else:
    print(a * 3)
'''
#52 Ravi would like to buy a new cello or red pen. The cost of the pen should be 10.
#If the pen is available in the shop, he will buy the pen. If it is not there he will
#come out of the shop.
'''
a = input("Is the pen available in the shop? ")
if a.lower() == "yes":
    print("Ravi will buy the pen.")
else:
    print("Ravi will not buy the pen.")
'''
#53 WAP to perform addition and subtraction operation by using list collection if the
#first and middle data items number are even performing addition operation, or
#else performing subtraction.
'''
a = eval(input("Enter the list: "))
if a[0] % 2 == 0 and a[len(a) // 2] % 2 == 0:
    result = a[0] + a[len(a) // 2]
    print(f"Addition of first and middle items is {result}")
else:
    result = a[0] - a[len(a) // 2]
    print(f"Subtraction of first and middle items is {result}")
'''
#54 WAP to check whether the first item of these two lists is either integer or not.
#If it is an integer, concatenate these two lists or else print the memory
#address of these two lists.
'''
a = eval(input("Enter the first list: "))
b = eval(input("Enter the second list: "))
if isinstance(a[0], int) and isinstance(b[0], int):
    print("Concatenated list: ", a + b)   
else:
    print(id(a), id(b))
'''
