Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a = []
a
[]

e = list()
e
[]

type(e)
<class 'list'>

# list data type is a ordered data type
s = [11, 12, 13, 14]
s
[11, 12, 13, 14]

s1 = ["abc", 890, True, 5+6j, False]
s1
['abc', 890, True, (5+6j), False]

# list data type it will accept duplicate elements.
x = [1, 2, 3, 1, 2, 3, "a", "b"]
x
[1, 2, 3, 1, 2, 3, 'a', 'b']

len(x)
8

len(1, 2, 3, 1, 2, 3, "a", "b")
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    len(1, 2, 3, 1, 2, 3, "a", "b")
TypeError: len() takes exactly one argument (8 given)
len([1, 2, 3, 1, 2, 3, "a", "b"])
8

# In list data type is separated by comma
c = [1 2]
SyntaxError: invalid syntax. Perhaps you forgot a comma?
c = [1, 2]
c
[1, 2]

# In list data type we can do indexing and slicing.
e = [100, 89.34, True, "welcome", "walmart", "goodluck", 12]
e[-4]
'welcome'

e[-6]
89.34

e[6]
12

e[4]
'walmart'

e[90]
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    e[90]
IndexError: list index out of range

e[3] = 100
e
[100, 89.34, True, 100, 'walmart', 'goodluck', 12]

e[2] = False
e
[100, 89.34, False, 100, 'walmart', 'goodluck', 12]

dir(list)
['__add__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getstate__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', 'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']

# append()
# it adds the element at the end of the list.
# if we don't pass any element it will show error and also if we pass more than one element it will show error.

x=[]
x
[]
x.append(10)
x
[10]

x.append(45.23)
x
[10, 45.23]

x.append(1+2j)
x
[10, 45.23, (1+2j)]

x.append(True)
x
[10, 45.23, (1+2j), True]

x.append("Ankita")
x
[10, 45.23, (1+2j), True, 'Ankita']

x.append((1,4,8))
x
[10, 45.23, (1+2j), True, 'Ankita', (1, 4, 8)]

x.append({"Hi", "python"})
x
[10, 45.23, (1+2j), True, 'Ankita', (1, 4, 8), {'Hi', 'python'}]

x.append({2:3, 3:4})
x
[10, 45.23, (1+2j), True, 'Ankita', (1, 4, 8), {'Hi', 'python'}, {2: 3, 3: 4}]

x.append({234, 456})
x
[10, 45.23, (1+2j), True, 'Ankita', (1, 4, 8), {'Hi', 'python'}, {2: 3, 3: 4}, {456, 234}]

x.append()
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    x.append()
TypeError: list.append() takes exactly one argument (0 given)

a.append(11,13)
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    a.append(11,13)
TypeError: list.append() takes exactly one argument (2 given)

# extend() ---> it adds the elements at the end of the list without boundary condition.
s=[]
s
[]
s.append([1,2])
s
[[1, 2]]

s.extend([100, 200, 300])
s
[[1, 2], 100, 200, 300]

s.extend({"a","b","c"})
s
[[1, 2], 100, 200, 300, 'c', 'a', 'b']

e.extend({555:999})
s.extend({555:999})
s
[[1, 2], 100, 200, 300, 'c', 'a', 'b', 555]

s.extend("Hello")
s
[[1, 2], 100, 200, 300, 'c', 'a', 'b', 555, 'H', 'e', 'l', 'l', 'o']

s.extend(10)
Traceback (most recent call last):
  File "<pyshell#105>", line 1, in <module>
    s.extend(10)
TypeError: 'int' object is not iterable

s.extend(True)
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    s.extend(True)
TypeError: 'bool' object is not iterable

s.extend({"hi":"hello"})
s
[[1, 2], 100, 200, 300, 'c', 'a', 'b', 555, 'H', 'e', 'l', 'l', 'o', 'hi']


# insert() -----> var_name.insert(position, value)
# in insert method we can pass both single value and multi value

x = [10, 20, 30, 40]
x
[10, 20, 30, 40]

x.insert(2, 300)
x
[10, 20, 300, 30, 40]

x.insert(3, "Hi")
x
[10, 20, 300, 'Hi', 30, 40]

x.insert(5, "Python")
x
[10, 20, 300, 'Hi', 30, 'Python', 40]

x.insert(2, {1,2,3})
x
[10, 20, {1, 2, 3}, 300, 'Hi', 30, 'Python', 40]

x.insert(1, True)
x
[10, True, 20, {1, 2, 3}, 300, 'Hi', 30, 'Python', 40]

x.insert(60, "Morning")
x
[10, True, 20, {1, 2, 3}, 300, 'Hi', 30, 'Python', 40, 'Morning']

x.insert(-1, (2,6))
x
[10, True, 20, {1, 2, 3}, 300, 'Hi', 30, 'Python', 40, (2, 6), 'Morning']

x.insert(-60, "Think")
x
['Think', 10, True, 20, {1, 2, 3}, 300, 'Hi', 30, 'Python', 40, (2, 6), 'Morning']

# pop() ----> var_name.pop()   or var_name.pop(position)
# if we want to remove the element from the list use pop()
x
['Think', 10, True, 20, {1, 2, 3}, 300, 'Hi', 30, 'Python', 40, (2, 6), 'Morning']
x.pop()
'Morning'
x
['Think', 10, True, 20, {1, 2, 3}, 300, 'Hi', 30, 'Python', 40, (2, 6)]

s.pop()
'hi'

x.pop()
(2, 6)

x.pop(1)
10

x
['Think', True, 20, {1, 2, 3}, 300, 'Hi', 30, 'Python', 40]
x.pop(-2)
'Python'

x
['Think', True, 20, {1, 2, 3}, 300, 'Hi', 30, 40]

# remove() ---->  var_name.remove(element)
x
['Think', True, 20, {1, 2, 3}, 300, 'Hi', 30, 40]
s.remove(True)
Traceback (most recent call last):
  File "<pyshell#162>", line 1, in <module>
    s.remove(True)
ValueError: list.remove(x): x not in list

x.remove(True)
x
['Think', 20, {1, 2, 3}, 300, 'Hi', 30, 40]

x.remove(30)
x
['Think', 20, {1, 2, 3}, 300, 'Hi', 40]

# clear() ---> var_name.clear()
x.clear()
x
[]

# del var_name  ---> del removes the memory location of that var
del x
x
Traceback (most recent call last):
  File "<pyshell#176>", line 1, in <module>
    x
NameError: name 'x' is not defined

x = [1,2,3,4,5,[90,100,200], "hello", 89.34]

x[5].pop(1)
100
x
[1, 2, 3, 4, 5, [90, 200], 'hello', 89.34]

x[5].clear()
x
[1, 2, 3, 4, 5, [], 'hello', 89.34]

del x[5]
x
[1, 2, 3, 4, 5, 'hello', 89.34]

r = [[[100,300,600],9000,1000]]
r
[[[100, 300, 600], 9000, 1000]]
r[0]
[[100, 300, 600], 9000, 1000]
r[0]
[[100, 300, 600], 9000, 1000]
r[0][0]
[100, 300, 600]
r[0][0].remove(300)
>>> r
[[[100, 600], 9000, 1000]]
>>> 
>>> 
>>> 
>>> # count()
>>> d= [100, 200, 300, 400, 100, 500]
>>> d.count(100)
2
>>> 
>>> d.count(400)
1
>>> 
>>> # index
>>> d
[100, 200, 300, 400, 100, 500]
>>> d.index(100)
0
>>> 
>>> d.index(100,2)
4
>>> d.index(1000)
Traceback (most recent call last):
  File "<pyshell#210>", line 1, in <module>
    d.index(1000)
ValueError: 1000 is not in list
>>> 
>>> 
>>> # reverse() ---> reverse the given string
>>> d
[100, 200, 300, 400, 100, 500]
>>> d.reverse()
>>> d
[500, 100, 400, 300, 200, 100]
