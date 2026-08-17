'''# wap to print hello 5 times
i = 0
while i<=5:
    print("Hello")
    i += 1
print("---------------")

# wap to print numbers from 1 to 10
i = 1
while i<=10:
    print(i, end=" ")
    i += 1
print("\n----------------")

# wap to print numbers from 10 to 1
i = 10
while i>=1:
    print(i, end=" ")
    i -= 1
print("\n-----------------")



# wap to print even numbers from 1 to 10
i = 2
while i <= 10:
    print(i, end = " ")
    i += 2
print("\n-----------------")

# wap to print odd numbers from 1 to 10
i = 1
while i <= 10:
    print(i, end=" ")
    i += 2
print("\n--------------------")

# wap to print even numbers from 15 to 1
i = 15
while i>0:
    if i%2 == 0:
        print(i, end = " ")
    i -= 1
print("\n-----------------")

# wap to print odd numbers from 15 to 1
i = 15
while i>0:
    if i%2 == 1:
        print(i, end = " ")
    i -= 1
print("\n---------------------")
'''
'''
# wap to print addition of n natural number
num = int(input("Enter the number: "))
i = 1
sum = 0
while i<=num:
    sum += i
    i += 1
print(sum)
'''
'''
# wap to print multiplication of n natural number
num = int(input("Enter the number: "))
i = 1
mul = 1
while i<=num:
    mul *= i
    i += 1
print(mul)
print()

# wap to print multiplication of even n natural numbers
num = int(input("Enter the number: "))
i = 1
mul = 1
while i<=num:
    if i % 2 == 0:
        mul *= i
    i += 1
print(mul)
'''

# wap to fetch the lower case characters from the string
'''
s = input("Enter the string: ")
i = 0
res = ''
while i<len(s):
    if s[i].islower():
        res += s[i]
    i += 1
print(res)

s = input("Enter the string: ")
i = 0
while i<len(s):
    if s[i].islower():
        print(s[i], end = "")
    i += 1
print()
'''

# wap to fetch the upper case characters from the string
'''
s = input("Enter the string: ")
i = 0
while i<len(s):
    if s[i].isupper():
        print(s[i], end="")
    i += 1
print()
'''

# wap to fetch the digits from the string
'''
s = input("Enter the string: ")
i = 0
while i<len(s):
    if s[i].isdigit():
        print(s[i], end="")
    i += 1
print()
'''
# wap to fetch the lower case, upper case, digit, special char from the string
'''
s = input("Enter the number: ")
i = 0
while i<len(s):
    if s[i].islower():
        print("lower case: ", s[i])
    elif s[i].isupper():
        print("upper case: ", s[i])
    elif s[i].isdigit():
        print("digits: ", s[i])
    elif not s[i].isalnum():
        print("Special char: ", s[i])
    i += 1
print()
'''
'''
s = input("Enter the number: ")
i = 0
l_c = ''
u_c = ''
d = ''
sp = ''
while i<len(s):
    if s[i].islower():
        l_c += s[i]
    elif s[i].isupper():
        u_c += s[i]
    elif s[i].isdigit():
        d += s[i]
    elif not s[i].isalnum():
        sp += s[i]       
    i += 1
print("lower case: ", l_c)
print("upper case: ", u_c)
print("digits: ", d)
print("Special char: ", sp)
'''
#wap to print addition of interger from the list
'''
a = [10, 4j+9, 'SHRUUU', 'Donkey', 45, 90, 'DI']
i = 0
add = 0
while i<len(a):
    if str(a[i]).isdigit():
        add += a[i]
    i += 1
print(add)
'''


# wap to fetch str value from a list only if len is > 3
'''
lst = eval(input("Enter the data: "))
i = 0
while i < len(lst):
    if isinstance(lst[i], str) and len(lst[i]) > 3:
        print(lst[i])
    i += 1
print()
'''


# wap to do addition of ascii value of the special char in a string
'''
s = input("Enter the string: ")
i = 0
add = 0
while i < len(s):
    if not s[i].isalnum():
        add += ord(s[i])
    i += 1
print(add)        
'''

# wap to print the factors of given number
'''
num = int(input("enter the number: "))
i = 1
res = []
while i <= num:
    if num % i == 0:
        res.append(i)
    i += 1
print(res)
'''

# wap to print perfect number
'''
num = int(input("Enter the number: "))
i = 1
res = 0
while i < num:
    if num % i == 0:
        res = res + i
        if res == num:
            print(res, "is perfect number")
    i += 1
'''

# wap to find the prime numbers
'''
num = int(input("Enter the number: "))
i = 1
res = []
while i <= num:
    if num % i == 0:
        res.append(i)
    i += 1
if len(res) == 2:
    print(num, " is prime number")
'''

# wap to check whether the given number is armstrong number or not
'''
num = int(input("Enter the number: "))
temp = num
sum = 0
power = len(str(num))
while num > 0:
    digit = num % 10
    sum = sum + digit ** power
    num = num // 10
if sum == temp:
    print(temp, " is armstrong number")
else:
    print(temp, " is not armstrong number")
'''

# wap to check the given number is disarium
'''
num = int(input("Enter the number: "))
temp = num
sum = 0
while num > 0:
    digit = num % 10
    sum = sum + digit ** len(str(num))
    num = num // 10
if sum == temp:
    print(temp, " is disarium number")
else:
    print(temp, " is not disarium number")
'''  


    
# wap to print python for 5 times
# i = 0
# while i < 5:
#     print("python")
#     i += 1


# wap to print n natural numbers
# n = int(input("Enter the value of n: "))
# i = 1
# while i <= n:
#     print(i)
#     i += 1


# wap to print multiplication table of n
# n = int(input("Enter the value of n: "))
# i = 1
# while i <= 10:
#     print(n, "x", i, "=", n * i)
#     i += 1


# wap to find the sum of n natural numbers
# n = int(input("Enter the value of n:"))
# i = 1
# sum = 0
# while i <= n:
#     sum += i
#     i += 1
# print("Sum of", n, "natural numbers is:", sum)


# wap to find the product of n natural numbers or factorial of a number
# n = int(input("Enter the value of n:"))
# i = 1
# product = 1
# while i <= n:
#     product *= i
#     i += 1
# print("Product of", n, "natural numbers is:", product)


# wap  to run infinite loop until user enters the correct password
# correct_password = "python123"
# while True:
#     password = input("Enter the password: ")
#     if password == correct_password:
#         print("Access granted!")
#         break
#     else:
#         print("Incorrect password. Try again.")


# wap to print all the characters of a string
# s = input("Enter the string:")
# i = 0
# while i < len(s):
#     print(s[i])
#     i += 1


# wap to find the sum of cube of a number in a string
# num = int(input("Enter the number: "))
# sum = 0
# while num > 0:
#     digit = num % 10
#     sum += digit ** 3
#     num = num // 10
# print(sum)


# wap to find the sum of cube of a number in a string
# num = input("Enter the number: ")
# sum = 0
# for digit in num:
#     cube = int(digit) ** 3
#     sum = sum + cube
# print(sum)


# wap to find the greatest number in a given list of integers
# lst = eval(input("Enter the list of integers:"))
# i = 0
# max_num = 0
# while i < len(lst):
#     if isinstance(lst[i], int):
#         if lst[i] > max_num:
#             max_num = lst[i]
#     i += 1
# print("The greatest number in the list is:", max_num)


# wap to find the sum of all the odd numbers between the given range
# n = int(input("Enter the range: "))
# i = 0
# sum = 0
# while i <= n:
#     if i % 2 == 1:
#         sum += i
#     i += 1
# print(sum)


# WAP to remove duplicates from a list without converting into set
# lst = eval(input("Enter the list: "))
# new_lst = []
# i = 0
# while i < len(lst):
#     if lst[i] not in new_lst:
#         new_lst.append(lst[i])
#     i += 1
# print(new_lst)


# wap to extract all the even integers present in a tuple at odd index
# t = eval(input("Enter the integers: "))
# i = 0
# while i < len(t):
#     if i % 2 == 1:
#         if t[i] % 2 == 0:
#             print(t[i])
#     i+=1