Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# copy() --> new_var_name = old_var_name
# It will copying from one variable to another variable.

a = [10,20,30,40]
a
[10, 20, 30, 40]

b = a
b
[10, 20, 30, 40]

id(a)
2465705722304
id(b)
2465705722304

# modification in a variable
# append() ---> var_name.append(element)
a.append(100)
a
[10, 20, 30, 40, 100]
b
[10, 20, 30, 40, 100]

# modification in b variable
# insert() ----> var_name.insert(position, value)
b.insert(3, 70)
b
[10, 20, 30, 70, 40, 100]
a
[10, 20, 30, 70, 40, 100]

# modification in a variable without using inbuilt function
# syntax:--> var_name[position] = value
a[1] = "morning"
a
[10, 'morning', 30, 70, 40, 100]
b
[10, 'morning', 30, 70, 40, 100]

# # modification in a variable without using inbuilt function
b[5] = "unique"
b
[10, 'morning', 30, 70, 40, 'unique']
a
[10, 'morning', 30, 70, 40, 'unique']

# 1. Shallow copy ---> it will copying from one variable to another variable
# syntax:----> new_var_name = old_var_name.copy()
# case 1:
x = ["abc","xyz","mno","Pqr"]
y = x.copy()
x
['abc', 'xyz', 'mno', 'Pqr']
y
['abc', 'xyz', 'mno', 'Pqr']

id(x)
2465705588800
id(y)
2465705580032

# modification in x variable
x[0] = 100
x
[100, 'xyz', 'mno', 'Pqr']
y
['abc', 'xyz', 'mno', 'Pqr']

# modification in y variable
x[1] = 500
y[2] = 200
y
['abc', 'xyz', 200, 'Pqr']
x
[100, 500, 'mno', 'Pqr']


# case 2: Nested list --->  List inside list
k = [1,2,3[10,20,30]]
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    k = [1,2,3[10,20,30]]
TypeError: 'int' object is not subscriptable
k = [1,2,3,[10,20,30]]
k
[1, 2, 3, [10, 20, 30]]
l = k.copy()
l
[1, 2, 3, [10, 20, 30]]

# complete list id address ----> id(var_name)
id(k)
2465705687296
id(l)
2465705687424

# Nested list id address ----> id(var_name[position])
id(k[3])
2465705588544
id(l[3])
2465705588544

# Modification in k variable
k
[1, 2, 3, [10, 20, 30]]
k[2] = 300
k
[1, 2, 300, [10, 20, 30]]
l
[1, 2, 3, [10, 20, 30]]

# Modification in l variable
l[0] = 100
l
[100, 2, 3, [10, 20, 30]]
k
[1, 2, 300, [10, 20, 30]]

# Modification in nested list
# syntax:---> var_name[position] = value
k
[1, 2, 300, [10, 20, 30]]
k[3]
[10, 20, 30]
k[3][0] = "abc"
k
[1, 2, 300, ['abc', 20, 30]]
l
[100, 2, 3, ['abc', 20, 30]]


l
[100, 2, 3, ['abc', 20, 30]]
l[3]
['abc', 20, 30]
l[3][2] = "python"
l
[100, 2, 3, ['abc', 20, 'python']]
k
[1, 2, 300, ['abc', 20, 'python']]


w = [100, 500, "walmart", ["a", "b", "c", "d"]]
n = w.copy()
w
[100, 500, 'walmart', ['a', 'b', 'c', 'd']]
n
[100, 500, 'walmart', ['a', 'b', 'c', 'd']]

# complete list id address
id(w)
2465705587584
id(n)
2465705800064

# nested list id address
id([3])
2465705802880
id(w[3])
2465705799680
id(n[3])
2465705799680

# modification in outside the nested list
w
[100, 500, 'walmart', ['a', 'b', 'c', 'd']]
w[1] = "snap"
w
[100, 'snap', 'walmart', ['a', 'b', 'c', 'd']]

n
[100, 500, 'walmart', ['a', 'b', 'c', 'd']]
n[1] = "hello"
n
[100, 'hello', 'walmart', ['a', 'b', 'c', 'd']]

# modification inside the nested list
w
[100, 'snap', 'walmart', ['a', 'b', 'c', 'd']]
w[3][1] = "lovely"
w
[100, 'snap', 'walmart', ['a', 'lovely', 'c', 'd']]
n
[100, 'hello', 'walmart', ['a', 'lovely', 'c', 'd']]


n[3][3] = "good"
n
[100, 'hello', 'walmart', ['a', 'lovely', 'c', 'good']]
w
[100, 'snap', 'walmart', ['a', 'lovely', 'c', 'good']]




# deep copy
from copy import deepcopy

# syntax:---> new_var_name = deepcopy(old_var_name)
# case 1
c = [10,100,200,300]
e = deepcopy(c)
c
[10, 100, 200, 300]
e
[10, 100, 200, 300]

id(c)
2465705789312
id(e)
2465705354752

# modification in c var
c[0] = 900
c
[900, 100, 200, 300]
e
[10, 100, 200, 300]

# modification in e var
e[1] = "a"
e
[10, 'a', 200, 300]
c
[900, 100, 200, 300]


# case 2
from copy import deepcopy
r = [10,20,30,40,["a","b","c"]]
u = deepcopy(r)
r
[10, 20, 30, 40, ['a', 'b', 'c']]
u
[10, 20, 30, 40, ['a', 'b', 'c']]

# complete list id address
id(r)
2465705803264

id(u)
2465705802880

# id address of nested list
id(r[4])
2465705799872
id(u[4])
2465705802752


# ASCIIV
ord("A")
65

ord("B")
66

ord("C")
67

ord("Z")
90

ord("a")
97

ord("b")
98

ord("0")
48

ord("1")
49

ord("9")
57

ord("abc")
Traceback (most recent call last):
  File "<pyshell#198>", line 1, in <module>
    ord("abc")
TypeError: ord() expected a character, but string of length 3 found
>>> 
>>> ord(11)
Traceback (most recent call last):
  File "<pyshell#200>", line 1, in <module>
    ord(11)
TypeError: ord() expected string of length 1, but int found
>>> ord("11")
Traceback (most recent call last):
  File "<pyshell#201>", line 1, in <module>
    ord("11")
TypeError: ord() expected a character, but string of length 2 found
>>> 
>>> ord("A")
65
>>> chr(65)
'A'
>>> 
>>> 
>>> # sort() ---> var_name.sort()  or  var_name.sort(reverse=False)  or  var_name.sort(reverse=True)
>>> c = [100, 34, 1, 0.4, 2, 65, 55, 35, 88]
>>> c.sort()
>>> c
[0.4, 1, 2, 34, 35, 55, 65, 88, 100]
>>> c.sort(reverse=False)
>>> c
[0.4, 1, 2, 34, 35, 55, 65, 88, 100]
>>> c.sort(reverse=True)
>>> c
[100, 88, 65, 55, 35, 34, 2, 1, 0.4]
>>> 
>>> 
