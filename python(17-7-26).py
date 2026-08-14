Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> u = 'absenties'
>>> int(u)
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    int(u)
ValueError: invalid literal for int() with base 10: 'absenties'
>>> float(u)
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    float(u)
ValueError: could not convert string to float: 'absenties'
>>> bool(u)
True
>>> 
>>> complex(u)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    complex(u)
ValueError: complex() arg is a malformed string
>>> 
>>> list(u)
['a', 'b', 's', 'e', 'n', 't', 'i', 'e', 's']
>>> 
>>> tuple(u)
('a', 'b', 's', 'e', 'n', 't', 'i', 'e', 's')
>>> 
>>> set(u)
{'t', 'a', 'i', 's', 'b', 'e', 'n'}
>>> 
>>> dict(u)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    dict(u)
ValueError: dictionary update sequence element #0 has length 1; 2 is required

t = '124'
int(t)
124
float(t)
124.0
bool(t)
True
complex(t)
(124+0j)

list(t)
['1', '2', '4']
tuple(t)
('1', '2', '4')
set(t)
{'2', '4', '1'}

dict(t)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    dict(t)
ValueError: dictionary update sequence element #0 has length 1; 2 is required

m = '45.18'
int(m)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    int(m)
ValueError: invalid literal for int() with base 10: '45.18'

float(m)
45.18

str(u)
'absenties'


a = 10
type(a)
<class 'int'>

a = -13
type(a)
<class 'int'>

f = 4.5
type(f)
<class 'float'>

f = -2.4
type(f)
<class 'float'>

b = True
type(b)
<class 'bool'>

b = False
type(b)
<class 'bool'>

c = 4+5j
type(c)
<class 'complex'>

e = 9j
type(e)
<class 'complex'>

int()
0
float()
0.0
bool()
False
complex()
0j
str()
''
tuple()
()
list()
[]
dict()
{}
set()
set()



i = 45
int(i)
45
float(i)
45.0
bool(i)
True
complex(i)
(45+0j)
str(i)
'45'
tuple(i)
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    tuple(i)
TypeError: 'int' object is not iterable
list(i)
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    list(i)
TypeError: 'int' object is not iterable
dict(i)
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    dict(i)
TypeError: 'int' object is not iterable
set(i)
Traceback (most recent call last):
  File "<pyshell#81>", line 1, in <module>
    set(i)
TypeError: 'int' object is not iterable

f = 34.56
int(f)
34
float(f)
34.56
bool(f)
True
complex(f)
(34.56+0j)
str(f)
'34.56'
tuple(f)
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    tuple(f)
TypeError: 'float' object is not iterable
list(f)
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    list(f)
TypeError: 'float' object is not iterable
dict(f)
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    dict(f)
TypeError: 'float' object is not iterable
set(f)
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    set(f)
TypeError: 'float' object is not iterable

b = True
int(b)
1
float(b)
1.0
bool(b)
True
complex(b)
(1+0j)
str(b)
'True'
tuple(b)
Traceback (most recent call last):
  File "<pyshell#100>", line 1, in <module>
    tuple(b)
TypeError: 'bool' object is not iterable
list(b)
Traceback (most recent call last):
  File "<pyshell#101>", line 1, in <module>
    list(b)
TypeError: 'bool' object is not iterable
dict(b)
Traceback (most recent call last):
  File "<pyshell#102>", line 1, in <module>
    dict(b)
TypeError: 'bool' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#103>", line 1, in <module>
    set(b)
TypeError: 'bool' object is not iterable

c = 4+7j
int(c)
Traceback (most recent call last):
  File "<pyshell#106>", line 1, in <module>
    int(c)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(c)
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    float(c)
TypeError: float() argument must be a string or a real number, not 'complex'
bool(c)
True
complex(c)
(4+7j)
str(c)
'(4+7j)'
tuple(c)
Traceback (most recent call last):
  File "<pyshell#111>", line 1, in <module>
    tuple(c)
TypeError: 'complex' object is not iterable
list(c)
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    list(c)
TypeError: 'complex' object is not iterable
dict(c)
Traceback (most recent call last):
  File "<pyshell#113>", line 1, in <module>
    dict(c)
TypeError: 'complex' object is not iterable
set(c)
Traceback (most recent call last):
  File "<pyshell#114>", line 1, in <module>
    set(c)
TypeError: 'complex' object is not iterable

s = "ankita"
int(s)
Traceback (most recent call last):
  File "<pyshell#117>", line 1, in <module>
    int(s)
ValueError: invalid literal for int() with base 10: 'ankita'
float(s)
Traceback (most recent call last):
  File "<pyshell#118>", line 1, in <module>
    float(s)
ValueError: could not convert string to float: 'ankita'
bool(s)
True
complex(s)
Traceback (most recent call last):
  File "<pyshell#120>", line 1, in <module>
    complex(s)
ValueError: complex() arg is a malformed string
str(s)
'ankita'
tuple(s)
('a', 'n', 'k', 'i', 't', 'a')
list(s)
['a', 'n', 'k', 'i', 't', 'a']
set(s)
{'t', 'a', 'i', 'k', 'n'}
dict(s)
Traceback (most recent call last):
  File "<pyshell#125>", line 1, in <module>
    dict(s)
ValueError: dictionary update sequence element #0 has length 1; 2 is required

t = (1,2,3)
int(t)
Traceback (most recent call last):
  File "<pyshell#128>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(t)
Traceback (most recent call last):
  File "<pyshell#129>", line 1, in <module>
    float(t)
TypeError: float() argument must be a string or a real number, not 'tuple'
bool(t)
True
complex(t)
Traceback (most recent call last):
  File "<pyshell#131>", line 1, in <module>
    complex(t)
TypeError: complex() first argument must be a string or a number, not 'tuple'
str(t)
'(1, 2, 3)'
tuple(t)
(1, 2, 3)
set(t)
{1, 2, 3}
dict(t)
Traceback (most recent call last):
  File "<pyshell#135>", line 1, in <module>
    dict(t)
TypeError: cannot convert dictionary update sequence element #0 to a sequence

s = '123'
int(s)
123
float(s)
123.0
bool(s)
True
complex(s)
(123+0j)
str(s)
'123'
tuple(s)
('1', '2', '3')
list(s)
['1', '2', '3']
tuple(s)
('1', '2', '3')
set(s)
{'2', '3', '1'}
dict(s)
Traceback (most recent call last):
  File "<pyshell#147>", line 1, in <module>
    dict(s)
ValueError: dictionary update sequence element #0 has length 1; 2 is required

l = [1,2,3]
int(l)
Traceback (most recent call last):
  File "<pyshell#150>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
float(l)
Traceback (most recent call last):
  File "<pyshell#151>", line 1, in <module>
    float(l)
TypeError: float() argument must be a string or a real number, not 'list'
bool(l)
True
complex(l)
Traceback (most recent call last):
  File "<pyshell#153>", line 1, in <module>
    complex(l)
TypeError: complex() first argument must be a string or a number, not 'list'
str(l)
'[1, 2, 3]'
tuple(l)
(1, 2, 3)
list(l)
[1, 2, 3]
set)l)
SyntaxError: unmatched ')'
set(l)
{1, 2, 3}
dict(l)
Traceback (most recent call last):
  File "<pyshell#159>", line 1, in <module>
    dict(l)
TypeError: cannot convert dictionary update sequence element #0 to a sequence

d = {1:2, 4:6, 7:8}
int(d)
Traceback (most recent call last):
  File "<pyshell#162>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
float(d)
Traceback (most recent call last):
  File "<pyshell#163>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'dict'
bool(d)
True
complex(d)
Traceback (most recent call last):
  File "<pyshell#165>", line 1, in <module>
    complex(d)
TypeError: complex() first argument must be a string or a number, not 'dict'
str(d)
'{1: 2, 4: 6, 7: 8}'
tuple(d)
(1, 4, 7)
list(d)
[1, 4, 7]
set(d)
{1, 4, 7}
dict(d)
{1: 2, 4: 6, 7: 8}

s = {1, 2,3}
int(s)
Traceback (most recent call last):
  File "<pyshell#173>", line 1, in <module>
    int(s)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
float(s)
Traceback (most recent call last):
  File "<pyshell#174>", line 1, in <module>
    float(s)
TypeError: float() argument must be a string or a real number, not 'set'
bool(s)
True
complex(s)
Traceback (most recent call last):
  File "<pyshell#176>", line 1, in <module>
    complex(s)
TypeError: complex() first argument must be a string or a number, not 'set'
str(s)
'{1, 2, 3}'
tuple(s)
(1, 2, 3)
list(s)
[1, 2, 3]
set(s)
{1, 2, 3}
dict(s)
Traceback (most recent call last):
  File "<pyshell#181>", line 1, in <module>
    dict(s)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
