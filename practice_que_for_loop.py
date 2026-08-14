#1. Print each character of a string
#a="Tree Notes"
'''
a = "Tree Notes"
for i in a:
    print(i, end=" ")
'''
#2.Print vowels only
#s = "education"
'''
s = "education"
for i in s:
    if i in 'aeiouAEIOU':
        print(i, end=" ")
'''
#3.Count uppercase letters
#s = "PyTHon"
'''
s = "PyTHon"
count = 0
for i in s:
    if i.isupper():
        count = count + 1
print(count)
'''
#4.Print digits from string
#s = "ab12cd34"
'''
s = "ab12cd34"
char_list = []
num_list = []
for i in s:
    if i.isalpha():
        char_list.append(i)
    else:
        num_list.append(i)
print(char_list)
print(num_list)
'''
#5.Sum of list elements
'''.
x=[25,70,90,100]
sum = 0
for i in x:
    sum = sum + i
print(sum)
'''
#6.Print even numbers from list
'''
e=[23,45,66,78,90]
for i in e:
    if i%2 == 0:
        print(i, end=" ")
'''
#7.Print negative numbers
'''
l = [4,-2,7,-9,3]
for i in l:
    if i < 0:
        print(i, end=" ")
'''
#8.Count odd numbers
'''
l = [1,2,3,4,5,6,7]
for i in l:
    if i % 2 == 1:
        print(i, end = " ")
'''
#9.Print odd numbers 1 to 20
'''
for i in range(1,21):
    if i%2 == 1:
        print(i, end=" ")
'''
#10.wap Sum from 1 to 50
'''
sum = 0
for i in range(1,51):
    sum = sum + i
print(sum)
'''
#11.wap Print numbers divisible by 5 (1 to 51)
'''
for i in range(1, 51):
    if i % 5 == 0:
        print(i, end=" ")
'''
#12.Reverse 10 to 1
'''
for i in range(10, 0, -1):
    print(i, end=" ")
'''
#13.Squares from 1 to 10
'''
for i in range(1, 11):
    print(i**2, end=" ")
'''
#14.Print ASCII values of characters
#s='ABC'
'''
s = "ABC"
for i in s:
    print(ord(i), end=" ")
'''
#15.wap to Count consonants
#s = "education"
'''
count = 0
s = "education"
for i in s:
    if i not in "aeiouAEIOU":
        print(i, end=" ")
'''
#16.Print numbers greater than 50
'''
l = [23,67,12,89,54]
for i in l:
    if i > 50:
        print(i, end=" ")
'''
#17.Count positive numbers
'''
l = [-1,4,-3,7,9]
count = 0
for i in l:
    if i > 0:
        print(i, end=" ")
'''
#18.wap to Separate even/odd
'''
e=[1,2,3,4,5,6,7,8]
even_list = []
odd_list = []
for i in e:
    if i % 2 == 0:
        even_list.append(i)
    else:
        odd_list.append(i)
print(even_list)
print(odd_list)
'''
#19.Sum of even numbers
'''
e=[1,2,3,4,5,6,7,8]
sum = 0
for i in e:
    if i % 2 == 0:
        sum = sum + i
print(sum)
'''
#20.wap to print the number form 1 -20 segregate even and odd number into list
'''
even_list = []
odd_list = []
for i in range(1, 21):
    if i % 2 == 0:
        even_list.append(i)
    else:
        odd_list.append(i)
print(even_list)
print(odd_list)
'''
#21.wap to extract vowels and digits in a string
'''
s="hello123"
vowel = []
digits = []
for i in s:
    if i in "aeiouAEIOU":
        vowel.append(i)
    else:
        digits.append(i)
print(vowel)
print(digits)
'''

#22.wap to capitalize only the first letter of every word in the given list
'''
l=["vaidegi","rahul","shivam","kapil","patil"]
new = []
for i in l:
    word = i.capitalize()
    new.append(word)
print(new)
'''

#23.wap to extract only individual data types form the list
'''
l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
for i in l:
    if isinstance(i, (int, float, complex, bool)):
        print(i, end=" ")
'''

#24.wap to extract only individual data types from the list and sum all the individual data types
'''
l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
sum = 0
for i in l:
    if isinstance(i, (int, float, complex, bool)):
        sum = sum + i
print(sum)     
'''

#25.wap to print the count of alphabets and numbers and space in the given string
'''
s="india got the independence in the year 1947"
alpha_count = 0
num_count = 0
space_count = 0
for i in s:
    if i.isalpha():
        alpha_count = alpha_count + 1
    elif i.isdigit():
        num_count = num_count + 1
    elif i.isspace():
        space_count = space_count + 1
    else:
        print("Invalid")
print("Alphabet Count: ", alpha_count)
print("Number Count: ", num_count)
print("Space Count: ", space_count)
'''

#26 wap to check how many words are present in the given sentence
'''
a = "hello world sentence"
count = 0
for i in a.split():
    count += 1
print(count)
'''

# 27.wap to create a dictionary and print the characters
# and its Ascii value pair
# output:--> {"h":ascii value,"e":ascii value........}

# s="hello world"
# d = {}
# for i in s:
#     d[i] = len(i)
# print(d)


# 28.wap to create a dictionary and
# traverse into it and if the length is
# even print as it else reverse it
# output:-->{'apple': 'elppa', 'google': 'google', 'yahoo': 'oohay', 'microsoft': 'tfosorcim', 'gmail': 'liamg', 'walmart': 'tramlaw'}

# names=["apple","google","yahoo","microsoft","gmail","walmart"]
# d = {}
# for i in names:
#     if len(i)%2 == 0:
#         d[i] = i
#     else:
#         d[i] = i[::-1]
# print(d)


# 29.wap to print series of factorial(take user input)

# num = int(input("Enter the number: "))
# fact = 1
# for i in range(1, num+1):
#     fact = fact*i
# print(fact)


#30.wap to create a dictionary with element and its count pair
#l=["yellow","red","black","pink","orange","green","red","pink","yellow"]
#output:-->{'yellow': 2, 'red': 2, 'black': 1, 'pink': 2, 'orange': 1, 'green': 1}
'''
l = ["yellow", "red", "black", "pink", "orange", "green", "red", "pink", "yellow"]
d = {}
for i in l:
    if i in d:
        d[i] = d[i] + 1
    else:
        d[i] = 1
print(d)
'''

#31.wap to find the length of the string without using inbuilt function
'''
s="Never Give Up"
count = 0
for i in s:
    count += 1
print(count)
'''

#33.wap to reverse a string without using inbuilt function
'''
x="you did it guys"
for i in range(-1, -len(x)-1, -1):
    print(x[i], end = " ")
'''
'''
x = "you did it guys"
temp = []
for i in x:
    temp = [i] + temp
print(temp)
'''

#34.wap to print alternative character from a given string
'''
s="hello python"
for i in range(0, len(s), 2):
    print(s[i], end = " ")
'''

#35.wap to create a dictionary index and word pair
#s="tomorrow is weekend and non-veg special"
#o/p:-->{0: 'tomorrow', 1: 'is', 2: 'weekend', 3: 'and', 4: 'non-veg', 5: 'special'}
'''
s = "tomorrow is weekend and non-veg special"
l = s.split()
d = {}
for i in range(len(l)):
    d[i] = l[i]
print(d)
'''

#36.wap to create a dictionary words and its length pair
#s="tomorrow is weekend and non-veg special"
#o/p:-->{'tomorrow': 8, 'is': 2, 'weekend': 7, 'and': 3, 'non-veg': 7, 'special': 7}
'''
s="tomorrow is weekend and non-veg special"
d = {}
for i in s.split():
    d[i] = len(i)
print(d)
'''

#37.wap to create a dictionary characters and its corresponding upper case characters
#s="sunday"
#o/p:-->{'s': 'S', 'u': 'U', 'n': 'N', 'd': 'D', 'a': 'A', 'y': 'Y'}
'''
s="sunday"
d = {}
for i in s:
    d[i] = i.upper()
print(d)
'''

#38.wap to create a dictionary Ascii and character pair
#l=[89,51,111,77,108,120]
#o/p:-->{89: 'Y', 51: '3', 111: 'o', 77: 'M', 108: 'l', 120: 'x'}
'''
l=[89,51,111,77,108,120]
d = {}
for i in l:
    d[i] = chr(i)
print(d)
'''

#39.wap to  create a list of characters and its Ascii value pair
#s="sunday"
#o/p:-->[('s', 115), ('u', 117), ('n', 110), ('d', 100), ('a', 97), ('y', 121)
'''
s="sunday"
d = {}
for i in s:
    d[i] = ord(i)
print(d)
'''

#1.wap to print a-z character
'''
for i in range(97, 123):
    print(chr(i), end=" ")
'''

#2.wap to print A-Z character
'''
for i in range(65, 90):
    print(chr(i), end=" ")
'''

#3. WAP to get the given o/p
# s = 'hi hello good morning'
# #exp o/p: 'gninrom doog olleh ih'
'''
s = 'hi hello good morning'
for i in reversed(s):
    print(i,end="")
print()

res=" "
for i in s.split():
    res=i[::-1]+" "+res
print(res)  
'''
#4. wap to create a dictionary with letter and
# its words starting with that letter pair
# s="hi hello good morning welcome to python session"
# o/p:-->{'h': ['hi', 'hello'], 'g': ['good'], 'm': ['morning'], 'w': ['welcome'], 't': ['to'], 'p': ['python'], 's': ['session']}
'''
s="hi hello good morning welcome to python session"
d = {}
for i in s.split():
    if i[0] in d:
        d[i[0]] = d[i[0]] + [i]
    else:
        d[i[0]] = [i]
print(d)
'''
#5. wap to create a dictionary of characters
# and its indices pair
# s="hello python"
# o/p:-->{"h":[0,9],"e":1..........}
'''
s="hello python"
d = {}
for i, j in enumerate(s):
    if j in d:
        d[j] += [i]
    else:
        d[j] = [i] 
print(d)
'''

#6. wap to create a dictionary word and reverse word pair
#s="tomorrow is weekend and non-veg special"
#o/p:-->{'tomorrow': 'worromot', 'is': 'si', 'weekend': 'dnekeew', 'and': 'dna', 'non-veg': 'gev-non', 'special': 'laiceps'
'''
s="tomorrow is weekend and non-veg special"
d = {}
for i in s.split():
    d[i] = i[::-1]
print(d)
'''

#7. 2.wap to Sum of numbers
'''
s = 'Sony12India567pvt21ltd'
sum = 0
for i in s:
    if i.isdigit():
        sum = sum + int(i)
print(sum)
'''
#8. Print all the missing numbers from 1-10 in the below list
'''
l = [1, 2, 3, 4, 6, 7, 10]
for i in range(1, 11):
    if i not in l:
        print(i, end = " ")
'''

#9. WAP to remove duplicates from the list without using inbuilt function
'''
d=[1,2,3,4,5,6,7,1,2,3,4]
unique = []
for i in d:
    if i not in unique:
        unique.append(i)
print(unique)
'''

#10. wap to replace all the character with "-" if the characters occurs more than once in a string
#s="hellohai"
#o/p---->-e--o-ai
'''
s="hellohai"
result = ""
for i in s:
    if s.count(i) > 1:
        result += "-"
    else:
        result += i
print(result)
'''
'''
for i in s:
    if s.count(i)>1:
        s = s.replace(i, "-")
print(s)
'''

#11. wap to print first and last char of each name in the list
'''
a=["Sunil","anil","Suresh","Mahesh","Dinesh"]
l = []
for i in a:
    l.append(i[0] + i[-1])
print(l)
'''

#12. wap to create a new list as square of each number of below list
'''
b=[2,4,5,6,7,1]
l = []
for i in b:
    l.append(i**2)
print(l)
'''

#13. .wap if number is even the print its square else print its cube
'''
c=[2,4,5,3,7,9]
l1 = []
l2 = []
for i in c:
    if i % 2 == 0:
        l1.append(i**2)
    else:
        l2.append(i**3)
print(l1)
print(l2)
'''

#14. wap to create a list with square and cube of each numbers
# d=[2,4,5,1,8,9,10]
#o/p-->[(4, 8), (16, 64), (25, 125), (1, 1), (64, 512), (81, 729), (100, 1000)]
'''
d=[2,4,5,1,8,9,10]
res = []
for i in d:
    res.append((i**2, i**3))
print(res)
'''

#15. wap to create a new list of reversing each name from the list
'''
names=["prince","Rekha","Madhu","Sindhu","denga","manga"]
l = []
for i in names:
    l.append(i[::-1])
print(l)
'''

#16. wap to create a new list, of individual and collection data type from list
'''
data=[20.12,True,[10,20],"super",{1,2},{"a":10},100,(8,9)] 
ind_list = []
coll_list = []
for i in data:
    if isinstance(i, (int, float, complex, bool)):
        ind_list.append(i)
    else:
        coll_list.append(i)
print("Individual data types:", ind_list)
print("Collection data types:", coll_list)
'''

#17. wap to create a dictionary characters and its count pair
'''
char=["a","M","i","A","M","I","i","H","a","H"]
d = {}
for i in char:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
print(d)
'''

#18. wap to group fruit name and country pair
# d={"apple":45,"mango":67,"cherry":90,"berry":23}
# p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
for i, j in zip(d, p):
    print(i, ":", d[i], "->", j, ":", p[j])
'''

#19. wap to sum of same index element from l1,l2,l3
'''
l1=[10,20,30,40]
l2=[78,44,11,99]
l3=[1,2,3,4]
from itertools import zip_longest
for i in zip_longest(l1, l2, l3):
    print(sum(i), end=" ")
'''

#20. wap to pair values of both dictionary
'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"india","America":"us","UK":"Toronto","Africa":"Uganda"}
for i,j in zip(d,p):
    print(d[i], ":",p[j])
'''
'''
for i in zip(d.values(),p.values()):
    print(i)
'''

#21. WAP to extract only file names
# l= ['forloop.txt', 'http://python.py', 'while.pdf', 'functions.pptx',
    # 'lambda.png', 'http://map.py', 'python.pdf', 'http://oops.py']
#output:-['forloop', 'python', 'while', 'functions', 'lambda', 'map', 'oops'] 
'''
l= ['forloop.txt', 'http://python.py', 'while.pdf', 'functions.pptx',
    'lambda.png', 'http://map.py', 'python.pdf', 'http://oops.py']
l1 = []
for i in l:
    if i.endswith('.txt') or i.endswith('.pdf') or i.endswith('.pptx') or i.endswith('.png'):
        l1.append(i.split('.')[0])
    else:
        l1.append(i.split('/')[-1].split('.')[0])
print(l1)
'''
'''
l= ['forloop.txt', 'python.py', 'while.pdf', 'functions.pptx',
    'lambda.png', 'map.py', 'python.pdf', 'oops.py']
k = []
for i in l:
    m = i.split(".")
    k.append(m[0])
print(k)
'''











































#Write a Python program to take an integer n from the user and find the sum of all
#even numbers from 1 to n using a for loop.
'''
a = int(input("enter the number of count: "))
sum = 0
for i in range(1,a):
    if i % 2 == 0:
        sum = sum + i
print(sum)
'''
#Write a Python program to take an integer from the user and calculate its factorial using a for loop.
'''
a = int(input("Enter the integer: "))
fact = 1
for i in range(1,a+1):
    fact = fact * i
print(fact)
'''
#Write a Python program to check whether a given number is a prime number using a for loop.
'''
n = int(input("Enter the number: "))
count = 0
for i in range(1, n+1):
    if n % i == 0:
        count = count + 1
if count == 2:
    print("Prime")
else:
    print("Not prime")
'''
#Write a Python program to take two integers (start and end) from the user and print all
#prime numbers between them using for loops.
'''
start = int(input("Enter start index: "))
end = int(input("Enter end index: "))
for i in range(start, end + 1):
    count = 0
    for n in range(1, i + 1):
        if i % n == 0:
            count = count + 1
    if count == 2:
        print(i)
'''
#Write a Python program to take an integer n from the user and print the first n terms of
#the Fibonacci series using a for loop.
'''
n = int(input("Enter: "))
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    c = a+b
    a = b
    b = c
''' 
#Write a Python program to check whether a given three-digit number is an Armstrong number using a for loop.
# Program to check if a 3-digit number is an Armstrong number
'''
num = int(input("Enter three digit number: "))
original_num = num
sum = 0
for i in range(len(str(num))):
    digit = num % 10
    sum = sum + digit ** 3
    num = num // 10
if sum == original_num:
    print("Armstrong number")
else:
    print("Not armstrong number")
'''


#Write a Python program to take an integer from the user and reverse the digits of the number using a for loop.
# n = int(input("Enter the number: "))
# reverse = 0
# for i in range(len(str(n))):
#     digit = n % 10
#     reverse = reverse * 10 + digit
#     n = n // 10
# print(reverse)




