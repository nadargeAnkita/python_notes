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
    if num % 2 == 0:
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


    
