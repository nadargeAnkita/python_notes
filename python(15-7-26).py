Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# Set Data Type:
'''
- If we want to store unique element we use set.
- set is unordered data type.
- set does not support duplicate elements.
- set is mutable data type.
- set data type only accept immutable data type + single value data type.
- syntax: -----> var_name = {ele1, ele2, ele3, .....}
- we can not create empty set in normal way because it act like dictionary but we can create using the object.
- a = {} ----> type(a)---> dict()
- object of set is set().
'''
'\n- If we want to store unique element we use set.\n- set is unordered data type.\n- set does not support duplicate elements.\n- set is mutable data type.\n- set data type only accept immutable data type + single value data type.\n- syntax: -----> var_name = {ele1, ele2, ele3, .....}\n- we can not create empty set in normal way because it act like dictionary but we can create using the object.\n- a = {} ----> type(a)---> dict()\n- object of set is set().\n'
a={}
type(a)
<class 'dict'>

set()
set()
e = set()
type(e)
<class 'set'>

a = {1,2}
a
{1, 2}
type(a)
<class 'set'>

e = {1, 2.2, 3+4j, False, "hi", (1,2)}
e
{False, 1, 2.2, (1, 2), 'hi', (3+4j)}
e = {1, 2.2, 3+4j, False, "hi", (1,2), [1,2,3]}
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    e = {1, 2.2, 3+4j, False, "hi", (1,2), [1,2,3]}
TypeError: unhashable type: 'list'
e = {1, 2.2, 3+4j, False, "hi", (1,2), {1,2,3}}
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    e = {1, 2.2, 3+4j, False, "hi", (1,2), {1,2,3}}
TypeError: unhashable type: 'set'
e = {1, 2.2, 3+4j, False, "hi", (1,2), {23:33}}
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    e = {1, 2.2, 3+4j, False, "hi", (1,2), {23:33}}
TypeError: unhashable type: 'dict'
len(e)
6
e = {1, 2.2, 3+4j, False, "hi", (1,2), [1,2,3]}
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    e = {1, 2.2, 3+4j, False, "hi", (1,2), [1,2,3]}
TypeError: unhashable type: 'list'

t = {0,False, True, 1,8,8,12}
len(t)
4

dir(set)
['__and__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__iand__', '__init__', '__init_subclass__', '__ior__', '__isub__', '__iter__', '__ixor__', '__le__', '__len__', '__lt__', '__ne__', '__new__', '__or__', '__rand__', '__reduce__', '__reduce_ex__', '__repr__', '__ror__', '__rsub__', '__rxor__', '__setattr__', '__sizeof__', '__str__', '__sub__', '__subclasshook__', '__xor__', 'add', 'clear', 'copy', 'difference', 'difference_update', 'discard', 'intersection', 'intersection_update', 'isdisjoint', 'issubset', 'issuperset', 'pop', 'remove', 'symmetric_difference', 'symmetric_difference_update', 'union', 'update']

# Methods of set DT:
# 1. add() ----> var_name.add(element) ----> element can be single value data type + immutable data type
# if we pass mutable list, dict, set it will show type error inside that unhashable error
a = {}
a.add(10)
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    a.add(10)
AttributeError: 'dict' object has no attribute 'add'

b = {1}
b
{1}
type(b)
<class 'set'>

b.add(10)
b
{1, 10}

b.add(False)
b
{False, 1, 10}

b.add("hi")
b
{False, 1, 10, 'hi'}

b.add(3+$j)
SyntaxError: invalid syntax
b.add(3+4j)
b
{False, 1, 10, (3+4j), 'hi'}

b.add(2.2)
b
{False, 1, 2.2, 10, (3+4j), 'hi'}
b.add((100,200,300))
b
{False, 1, 2.2, (100, 200, 300), 10, (3+4j), 'hi'}
b.add(10)
b
{False, 1, 2.2, (100, 200, 300), 10, (3+4j), 'hi'}
b.add(("hi", "hello"))
b
{False, 1, 2.2, ('hi', 'hello'), (100, 200, 300), 10, (3+4j), 'hi'}

b.add([1,2,3])
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    b.add([1,2,3])
TypeError: unhashable type: 'list'
b.add({1,2})
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    b.add({1,2})
TypeError: unhashable type: 'set'
b.add({2:3})
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    b.add({2:3})
TypeError: unhashable type: 'dict'

# update() ----> var_name(iterable)
# iterables can be string, list, tuple, dict, set
# if we pass int, float, complex, boolean it will show error
# in update when we are passing iterables it removes the boundary condition when we are adding element.
x = {1}

x.update(100)
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    x.update(100)
TypeError: 'int' object is not iterable

x.update(True)
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    x.update(True)
TypeError: 'bool' object is not iterable

x.update(4.5)
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    x.update(4.5)
TypeError: 'float' object is not iterable

x.update(3+4j)
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    x.update(3+4j)
TypeError: 'complex' object is not iterable

x.update("Python")
x
{1, 'y', 'n', 'h', 't', 'o', 'P'}

x.update([100, 200, 300])
x
{1, 100, 'y', 200, 'n', 300, 'h', 't', 'o', 'P'}

x.update([["a", "b", "c"]])
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    x.update([["a", "b", "c"]])
TypeError: unhashable type: 'list'

x.update({900, 800, 600})
x
{800, 1, 100, 900, 'y', 200, 'n', 600, 300, 'h', 't', 'o', 'P'}

x.update({55:66, 88:99, 100:33})
x
{800, 1, 100, 900, 'y', 200, 88, 'n', 600, 300, 'h', 55, 't', 'o', 'P'}

x.update("abc", [11, 123, 456], {4444, 5555})
x
{1, 900, 11, 'b', 800, 'n', 300, 5555, 55, 'P', 'a', 'y', 200, 456, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}


# 3. pop() ----> var_name.pop()
'''
It removes random element and we can not allow to pass any element inside the pop method
'''
'\nIt removes random element and we can not allow to pass any element inside the pop method\n'
x
{1, 900, 11, 'b', 800, 'n', 300, 5555, 55, 'P', 'a', 'y', 200, 456, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}
x.pop()
1
x.pop()
900
x.pop()
11
x.pop()
'b'
x.pop()
800
x
{'n', 300, 5555, 55, 'P', 'a', 'y', 200, 456, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}
x.pop()
'n'


t = {"walmart", "snap", "insta", "python"}
t.pop()
'snap'
t.pop()
'walmart'
t.pop()
'insta'


# 4. remove() ----> var_name.remove(element)
'''
It will remove the specific element which we need to pass inside the remove method'''
'\nIt will remove the specific element which we need to pass inside the remove method'

x
{300, 5555, 55, 'P', 'a', 'y', 200, 456, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}
x.remove(55)
x
{300, 5555, 'P', 'a', 'y', 200, 456, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}
x.remove(456)
x
{300, 5555, 'P', 'a', 'y', 200, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}

x.remove(22)
Traceback (most recent call last):
  File "<pyshell#136>", line 1, in <module>
    x.remove(22)
KeyError: 22

# 5. discard() ----> var_name.discard(element)
x
{300, 5555, 'P', 'a', 'y', 200, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}
x.discard(300)
x
{5555, 'P', 'a', 'y', 200, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}
x.remove(5555)
x
{'P', 'a', 'y', 200, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}
x.discard(222)
x
{'P', 'a', 'y', 200, 88, 600, 'o', 4444, 100, 123, 'h', 't', 'c'}


# 6. clear() ----> var_name.clear()
x.clear()
x
set()

# 7. del ----> del var_name
del x
x
Traceback (most recent call last):
  File "<pyshell#154>", line 1, in <module>
    x
NameError: name 'x' is not defined

# 8. intersection() ----> set1.intersection(set2)  or  var1.intersection(var2)
'''
if we want to print only common element from two sets.
here set1/var1 is original set and set2/var2 is specified set or reference set
'''
'\nif we want to print only common element from two sets.\nhere set1/var1 is original set and set2/var2 is specified set or reference set\n'
x = {"apple", "pen", "market", "laptop"}
y = {"pen", "apple", 100, 12, 34}
x.intersection(y)
{'apple', 'pen'}
y.intersection(x)
{'apple', 'pen'}

x = {"market", "laptop"}
y = {"pen", "apple", 100, 12, 34}
x.intersection(y)
set()
y.intersection(x)
set()

# 2. symmetric_difference() -----> set1.symmetric_difference(set2)  or  var1.symmetric_difference(var2)
'''
 - if we want to show the uncommon element.
 '''
'\n - if we want to show the uncommon element.\n '
x = {"apple", "pen", "market", "laptop"}
y = {"pen", "apple", 100, 12, 34}
x.symmetric_difference(y)
{34, 100, 'laptop', 'market', 12}
y.symmetric_difference(x)
{34, 100, 'market', 12, 'laptop'}

z = {"pen", "apple", 100, 12, 34}
y.symmetric_difference(z)
set()

# 10. difference() -----> set1.difference(set2)  or  var1.difference(var2)
# It returns the uncommon element from the original set.
x = {"apple", "pen", "market", "laptop"}
y = {"pen", "apple", 100, 12, 34}
x.difference(y)
{'market', 'laptop'}
y.difference(x)
{34, 100, 12}

e = {"chat", "snap", "mat", "cat", "hit"}
r = {"insta", "snap", "bat"}
e.difference(r)
{'mat', 'chat', 'cat', 'hit'}
r.difference(e)
{'insta', 'bat'}


# Boolean methods
# 11. isdisjoint() ----> var1.isdisjoint(var2)
# if we have any common element it will return False otherwise it returns True
a = {1,2,3,4,5}
b = {10,20, 30}

a.disjoint(b)
Traceback (most recent call last):
  File "<pyshell#200>", line 1, in <module>
    a.disjoint(b)
AttributeError: 'set' object has no attribute 'disjoint'. Did you mean: 'isdisjoint'?

a.isdisjoint(b)
True

c = (1,2,30,40}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
c = {1,2,30,40}
a.isdisjoint(c)
False

# 12. issuperset() ----> var1.issuperset(var2)
# If all the elements from the reference set are present in the original set thenit return True otherwise it return False
z = {100, 200, 300, 400, 500}
d = {200, 300, 400}

z.issuperset(d)
True

d.issuperset(z)
False

# 13. issubset() -----> var1.issubset(var2)if all the elements from the original set are present in the reference set then it return True otherwise it return False
z = {100, 200, 300, 400, 500}
d = {200, 300, 400}
z.issubset(d)
False
b.issubset(z)
False
d.issubset(z)
True

>>> # 14. union() ----> var1.union(var2)
>>> z = {100, 200, 300, 400, 500}
>>> d = {200, 300, 400}
>>> z.union(d)
{400, 100, 500, 200, 300}
>>> d.union(z)
{100, 200, 300, 400, 500}
>>> 
>>> # 15. copy() -----> new_var = old_var
... # it will copying from one var to another var.
>>> d
{400, 300, 200}
>>> r=d
>>> d
{400, 300, 200}
>>> r
{400, 300, 200}
>>> 
>>> id(d)
2239881318400
>>> id(r)
2239881318400
>>> 
>>> d.add(5000)
>>> d
{400, 300, 5000, 200}
>>> r
{400, 300, 5000, 200}
>>> 
>>> r.add(7000)
>>> r
{5000, 200, 300, 400, 7000}
>>> d
{5000, 200, 300, 400, 7000}
