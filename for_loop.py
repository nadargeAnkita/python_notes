'''for i in 'python':
    print(i, end=', ')
'''
#d = [1,2,3,4,5,6,7,8,9,10]
'''for i in d:
    print(i)'''
'''
for i in d:
    if i % 2 == 0:
        print(i)'''
'''
s = ["abc", "xyz", "python", "java", "sql"]
for i in s:
    print(i.upper())
print("-----------------------------------------------")

for i in s:
    print("First element: ", i[0], ", Last element: ", i[-1])
print("-----------------------------------------------")

for i in s:
    if len(i)%2 == 0:
        print("Even Length strings: ", i)
print("-----------------------------------------------")

s = "Python123"
for i in s:
    if i.isdigit():
        print(i, "is Digit")
print("-----------------------------------------------")

s = "Good Luck"
for i in s:
    if i not in "aeiouAEIUO":
        print(i, "is consonant")
print("-----------------------------------------------")
'''


'''
#range(start_point, end_point, step_value)
# single parameter
for i in range(10):
    print(i, end=" ")
print()

# three parameters
for i in range(0,10,1):
    print(i, end=" ")
print()

# wap to print 15 to 30
for i in range(15, 30+1, 1):
    print(i, end=" ")
print()

# wap to print even numbers between 10 to 20
for i in range(10, 20+1, 2):
    print(i, end=" ")
print()

for i in range(10, 21, 1):
    if i%2 == 0:
        print(i, end=" ")
print()

#wap to print 10 to 1
for i in range(10, 1, -1):
    print(i, end=" ")
print()

# wap to print 50 to 30
for i in range(50, 29, -1):
    print(i, end=" ")
print()

#wap to print position of the character in the given string
s = "PYTHON"
for i in range(len(s)):
    print(i, end=" ")
print()

for i in range(len(s)):
    print(i,s[i])
print()

s = ["Morning", "walmart", "Hello", "joy", "Part"]
for i in range(len(s)):
    print(i, s[i])
'''

# wap to print sum of the number(0-10)
'''
sum = 0
for i in range(11):
    sum = sum + i
print("Sum: ", sum)
print()
'''
'''
s = "Hello"
res_dict = {}
for i in s:
    res_dict[i] = ord(i)
print(res_dict)
print()

s = "Hello"
res_dict = {}
for i in s:
    res_dict.update({i:ord(i)})
print(res_dict)
print()
'''
'''
# count uppercase letters
s = "PyTHon"
count = 0
for i in s:
    if i.isupper():
        count = count+1
print(count)
'''




# <-------enumerate-------->

s = "Hello"
print(enumerate(s))

# using typecasting
print(list(enumerate(s)))
print(tuple(enumerate(s)))
print(set(enumerate(s)))
print(dict(enumerate(s)))

# using looping
for i in enumerate(s):
    print(i)
'''
for i, j in enumerate(s):
    print(i, end=" ")
for i, j in enumerate(s):
    print(j, end=" ")
for i, j in enumerate(s):
    print(i, j, end=" ")
'''

'''
k = [10, 20, 30, 40, 50]
print(enumerate(k))

# using typecasting
print(set(enumerate(k)))
print(str(enumerate(k)))
print(tuple(enumerate(k)))
print(dict(enumerate(k)))

# using looping
for i, j in enumerate(k):
    print(i)
for i, j in enumerate(k):
    print(j)
for i, j in enumerate(k):
    print(i, j)
'''



#<---------reversed---------->
# reversed using inbuilt function
'''
s = "Python"
print(reversed(s))
print()

#using typecasting
print(list(reversed(s)))
print(set(reversed(s)))
print(tuple(reversed(s)))
#print(dict(reversed(s)))# valueError

# using looping
for i in reversed(s):
    print(i, end=" ")
'''
# reverse using slicing
'''
s= "Python"
for i in s[::-1]:
    print(i)
'''
# reverse using range function
'''
s = "Python"
for i in range(-1, -len(s)-1, -1):
    print(s[i], end=" ")
'''
# reverse using temp var
'''
res = " " # temp var
s = "Python"
for i in s:
    res = i + " " + res
print(res)
'''

'''
#using inbuilt function
d = [1,2,3,4,5]
#usig looping
for i in reversed(d):
    print(i, end=" ")
print()

# using slicing
d = [1,2,3,4,5]
for i in d[::-1]:
    print(i, end=" ")
print()

# using range function
d = [1,2,3,4,5]
for i in range(-1, -len(d)-1, -1):
    print(d[i], end=" ")
print()

# using temp var
d = [1,2,3,4,5]
temp = []
for i in d:
    temp = [i] + temp
print(temp)
'''    


# wap to check how many words are present in the given sentence
'''
a = "hello world sentence"
count = 0
for i in a.split():
    count += 1
print(count)
'''



#<---------- zip() --------------->
# using typecasting
'''
a = [1,2,3,4]
b = [11, 12, 13, 14]
print(tuple(zip(a,b)))
print(set(zip(a,b)))
print(dict(zip(a,b)))
print(list(zip(a,b)))
# using looping
for i in zip(a,b):
    print(i)

print()

a = (1,2,3,4,51)
b = "sql"
c = [1,2, 3,6]
for i in zip(a,b,c):
    print(i)

x = ["ankita", "nadarge", "balaji", "ishwar"]
y = ["a", 13, "b", 78, 90]
z = (12, 31, 13)
for i in zip(x,y,z):
    print(i)
'''



# <---------- zip_longest() ------------------->
'''
from itertools import zip_longest
a = (1,2,3,4,51)
b = "sql"
c = [1,2, 3,6]

for i in zip_longest(a,b,c, fillvalue = ("data", 10)):
                     print(i)

from itertools import zip_longest
x = ["ankita", "nadarge", "balaji", "ishwar"]
y = ["a", 13, "b", 78, 90]
z = (12, 31, 13)
for i in zip_longest(x,y,z):
    print(i)
'''

# wap to get the given o/p in the format ---> gninrom doog olleh ih
'''
s = "hi hello good morning"
for i in reversed(s):
    print(i, end="")
print()

for i in range(-1,-len(s)-1, -1):
    print(s[i], end = "")
print()

for i in s[::-1]:
    print(i, end="")
print()

temp = " "
for i in s:
    temp = i + temp
print(temp)
print()

var = " "
for i in s.split():
    var = i[::-1] + " " + var
print(var)
'''
# wap to create a dictionary with letter and its words starting with that letter pair
'''
s = "hi hello good morning welcome to python session"
d = {}
for i in s.split():
    if i[0] not in d:
        d[i[0]] = [i]
    else:
        d[i[0]] += [i]
print(d)
'''
'''
s = "hello python"
d={}
for i, j in enumerate(s):
    if j not in d:
        d[j] = [i]
    else:
        d[j] += [i]
print(d)
'''
'''
l = [1, 2, 4, 6, 9]
for i in range(1, 11):
    if i not in l:
        print(i)
'''
