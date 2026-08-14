Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#python:

Tuple Data Type:
Tuple data type is identify by using ().
object will be: tuple() --> internal represent by using object

tuple is combination of homogeneous and heterogeneous element.
Homogeneous ---> same type of data ----> ex. x = (1, 2, 3, 4)
Heterogeneous ---> different type of data -----> ex. a = (11, 12, True, "abc", "$")


In tuple data type each element separated by comma.

In tuple data type boundary condition is not mandatory but comma is mandatory.
ex. a = (1, 2, 3, 4)
    b = 1, 2, 3, 4, 5 ----> this is also accepted in tuple is also shows the type as tuple ( <class 'tuple'> )

Tuple accepts duplicate elements.
Tuple is ordered data type.

Syntax: var_name = (ele1, ele2, ele3,..)

Tuple also use len() function.

SyntaxError: invalid syntax

a = (1, 2, 3, 4)
a
(1, 2, 3, 4)
type(a)
<class 'tuple'>

 
b = 1, 2, 3, 4
b
(1, 2, 3, 4)
type(b)
<class 'tuple'>

len(b)
4

len((1, 2, 3, 4))
4

# How to create empty tuple in normal way ---> var_name = ()
a = ()
a
()
>>> type(a)
<class 'tuple'>
>>> 
>>> #How to create empty tuple by using object ---> tuple() or var = type()
>>> tuple()
()
>>> 
>>> y = tuple()
>>> y
()
>>> 
>>> # How to create single value tuple
>>> a = (900)
>>> a
900
>>> type(a)
<class 'int'>
>>> 
>>> a = (900,)
>>> type(a)
<class 'tuple'>
>>> 
>>> b = "Hii"
>>> type(b)
<class 'str'>
>>> 
>>> b="Hii,)
SyntaxError: unterminated string literal (detected at line 1)
>>> b = ("hiii",)
>>> type(b)
<class 'tuple'>
>>> 
>>> # Tuple data type is immutable and we can not do any modification also.
>>> 
>>> # becoz tuple has very limited method, it won't support assignment, once boundary condition is applied we can not do any modification
>>> 
