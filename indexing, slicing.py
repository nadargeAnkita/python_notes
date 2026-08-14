Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# Indexing - Extracting single-single character
# Types of Indexing: 1. Forward 2. Backward
y="Python"
y[0]
'P'

y[1]
'y'

y[-5]
'y'

y[-10]
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    y[-10]
IndexError: string index out of range

y[7]
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    y[7]
IndexError: string index out of range

y[0,1]
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    y[0,1]
TypeError: string indices must be integers, not 'tuple'

y[0,1,2]
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    y[0,1,2]
TypeError: string indices must be integers, not 'tuple'

y[3]
'h'

t = "Good Boy"
t[5]
'B'

t[4]
' '

t[-4]
' '
t[0]
'G'

t[-8]
'G'

len(t)
8

s=
SyntaxError: invalid syntax








'
s = "well come to all"
s[1]
'e'

s[-15]
'e'

s[7]
'm'

s[-9]
'm'

s[14]
'l'

s[13]
'a'

s[-3]
'a'

s[10]
't'

s[-6]
't'

s[4]
' '
s[-13]
'l'

s[-12]
' '


# Slicing - extracting multiple characters
# Types of Slicing:
# 1. Forward slicing:

x="Python"

x[0:2:1]
'Py'

x[0:3:1]
'Pyt'
x[0:6:1]
'Python'

x[::]
'Python'

y = "PROGRAMMING"
y[4:7:1]
'RAM'

y[4:8:3]
'RM'

y[0:11:10]
'PG'

# 2. Backward slicing:

y = "Python and Java)
SyntaxError: unterminated string literal (detected at line 1)

y = "Python and Java"

y
'Python and Java'

y[-2:-13:-1]
'vaJ dna noh'

# Methods in Strings:
# 1. upper()
# convert lower case to upper case
# Syntax:---> var_name.upper()    or  "string".upper()

a = "python"
a.upper()
'PYTHON'

"python".upper()
'PYTHON'

b = "JAVA"
b.upper()
'JAVA'

# 2. lower() - converts upper case to lower case
# syntax:--->  var_name.lower()  or "string".lower()
b
'JAVA'
b.lower()
'java'

g = "GOOD"
g.lower()
'good'

# 3. swapcase()
# convert  lowewr to upper or vice versa
# syntax:--> var_name.swapcase()  or "string".swapcase
s="Python CLASS"
s.swapcase()
'pYTHON class'

b="ProGrAmmING"
b.swapcase()
'pROgRaMMing'
>>> 
>>> # 4. Capitalize()
>>> # Syntax:---> var_name.capitalize()  or "string".capitalize
>>> # When we want only first char upper case
>>> 
>>> s="hello"
>>> s.upper()
'HELLO'
>>> 
>>> s.capitalize()
'Hello'
>>> 
>>> # 5. title()
>>> # Syntax:----> var_name.title()  or "string".title()
>>> # In given sentence the first character is converted into upper case after every space.
>>> 
>>> a="hihellohowareyou"
>>> a.upper()
'HIHELLOHOWAREYOU'
>>> 
>>> a.capitalize()
'Hihellohowareyou'
>>> 
>>> b = "hi hello how are you"
>>> b.upper()
'HI HELLO HOW ARE YOU'
>>> 
>>> b.capitalize()
'Hi hello how are you'
>>> 
>>> b.title()
'Hi Hello How Are You'
>>> 
>>> c = "hello, python"
>>> c.title()
'Hello, Python'

