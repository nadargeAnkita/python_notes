Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
l = [1, 2, 3, 4]
l
[1, 2, 3, 4]
int(l)
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
float(l)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    float(l)
TypeError: float() argument must be a string or a real number, not 'list'
complex(l)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    complex(l)
TypeError: complex() first argument must be a string or a number, not 'list'
bool(l)
True
str(l)
'[1, 2, 3, 4]'
set(l)
{1, 2, 3, 4}
tuple(l)
(1, 2, 3, 4)
dict(l)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    dict(l)
TypeError: cannot convert dictionary update sequence element #0 to a sequence


s = {1, 2, 3, 4}
s
{1, 2, 3, 4}
int(s)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    int(s)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
float(s)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    float(s)
TypeError: float() argument must be a string or a real number, not 'set'
complex(s)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    complex(s)
TypeError: complex() first argument must be a string or a number, not 'set'
bool(s)
True
str(s)
'{1, 2, 3, 4}'
list(s)
[1, 2, 3, 4]
tuple(s)
(1, 2, 3, 4)
dict(s)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    dict(s)
TypeError: cannot convert dictionary update sequence element #0 to a sequence


t = (1, 2, 3, 4)
int(t)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(t)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    float(t)
TypeError: float() argument must be a string or a real number, not 'tuple'
complex(t)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    complex(t)
TypeError: complex() first argument must be a string or a number, not 'tuple'
bool(t)
True
str(t)
'(1, 2, 3, 4)'
list(t)
[1, 2, 3, 4]
set)t)
SyntaxError: unmatched ')'
set(t)
{1, 2, 3, 4}
dict(t)
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    dict(t)
TypeError: cannot convert dictionary update sequence element #0 to a sequence


d = {1:2, 3:4, 5:6}
int(d)
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
float(d)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'dict'
complex(d)
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    complex(d)
TypeError: complex() first argument must be a string or a number, not 'dict'
bool(d)
True
str(d)
'{1: 2, 3: 4, 5: 6}'
list(d)
[1, 3, 5]
tuple(d)
(1, 3, 5)
set(d)
{1, 3, 5}
dict(d)
{1: 2, 3: 4, 5: 6}


"hello"-"hello"
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    "hello"-"hello"
TypeError: unsupported operand type(s) for -: 'str' and 'str'
{1,2,3}-{1,2,3}
set()
{1, 2, 3}-{4, 5, 6}
{1, 2, 3}
{1, 2, 4}-{4, 5, 6}
{1, 2}
(1,2)-(3,4)
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    (1,2)-(3,4)
TypeError: unsupported operand type(s) for -: 'tuple' and 'tuple'

(45+7j)-(10+8j)
(35-1j)


(5+7j)*(2+5j)
(-25+39j)


40/5
8.0
>>> 40//6
6
>>> 40%3
1
>>> 
>>> 1**2
1
>>> 2**4
16
\
>>> 4**6
4096
>>> 5**3
125
>>> 
>>> '''
... Operators in Python:
... 1. Arithmetic Operator
... 2. Relational Operator
... 3. Logical Operator
... 4. Assignment Operator
... 5. Bitwise Operator
... 6. Membership Operator
... 7. Identity Operator
... 
... 1. Arithmetic Operator:
...    1. Addition 
...    2. Subtraction
...    3. Muliplication
...    4. Division:
...       1. True Division
...       2. Floor Division
...       3. Modulo Division
...    5. Power
