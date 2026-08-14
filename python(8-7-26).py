Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# join() - it adds the char/num/sp in between the string but we can not add at start or at end
# syntax - 'joining_character'.join(iterable)

a = "Good Morning"
"*".join(a)
'G*o*o*d* *M*o*r*n*i*n*g'

b = "hello"
"123".join(b)
'h123e123l123l123o'

c = "Master"
"-".join(c)
'M-a-s-t-e-r'

d = "Ankita"
" ".join(d)
'A n k i t a'

l = ["abc", "xyz", "mno"]
str(l)
"['abc', 'xyz', 'mno']"

l
['abc', 'xyz', 'mno']

"".join(l)
'abcxyzmno'

" ".join(l)
'abc xyz mno'

"--".join(l)
'abc--xyz--mno'
t
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    t
NameError: name 't' is not defined


t = ("Ram","sham","rahul")
"".join(s)
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    "".join(s)
NameError: name 's' is not defined
"".join(t)
'Ramshamrahul'

" ".join(t)
'Ram sham rahul'

# in the given string if we want to add the character we use join but we can not add at start or at end
a = "xyz"
"%".join(a)
'x%y%z'

t
('Ram', 'sham', 'rahul')

s = {"abcd","xyz","wert"}
"".join(s)
'abcdwertxyz'

r = {"abcd","xyzmno","wert"}
"".join(r)
'abcdxyzmnowert'


d = {"abc":"xyz","hello":"hi","get":"key"}
"".join(d)
'abchelloget'

" ".join(d)
'abc hello get'

# Note: In dictionary while we are doing operation only it will visible key layer because all the values are dependent on keys.


# split()
# Syntax :--> var_name.split(separable, maxsplit)
# Split is also called froward --> left to right

# rsplit()
# rsplit() also called  backward --> right to left
# syntax :--> var_name.rsplit(separable,maxsplit)

a = " hello "
a.split()
['hello']

b = " hello "
a.split(" ")
['', 'hello', '']

a.split("l")
[' he', '', 'o ']


t = "Good morning"
t.split()
['Good', 'morning']

t = "Goodmorning"
t.split()
['Goodmorning']

t.split("Good")
['', 'morning']

t
'Goodmorning'

t.split("o")
['G', '', 'dm', 'rning']

t.split("o",1)
['G', 'odmorning']

t.split("o", 2)
['G', '', 'dmorning']

t.split()
['Goodmorning']

t.split("o")
['G', '', 'dm', 'rning']

t.rsplit("o")
['G', '', 'dm', 'rning']

t.split("o",1)
['G', 'odmorning']

t.rsplit("o",1)
['Goodm', 'rning']

# split() - used to separate the characters from the string.

s = "Rahul kiran mahii rohit sachin"
s.split()
['Rahul', 'kiran', 'mahii', 'rohit', 'sachin']


# return type of split is list.


# removeprefix()
# syntax :--->  var_name('characters')

# removesuffix()
# syntax :---> var_name.removesuffix('characters')

s = "Python"
s.removeprefix("P")
'ython'

s.removeprefix("Pyt")
'hon'

 
# If we want to delete the middle character we can not delete we have to delete revious characters also if not it will show as it is string


s
'Python'

s.removesuffix("n")
'Pytho'

s.removesuffix("hon")
'Pyt'

s.removesuffix("noh")
'Python'


# index
# syntax :---> var_name.index('substring', si, ei+1)
# si, ei+1 --> optional
# in index we pass the character and we get the output as the index of that character.
# if the specified position is not present it will show the value error.
# if the speicied character has duplicate it will consider the first occurance of that character.

x = "GoodMorning"
x.index("M")
4

x.index("Good")
0

x.index("Morning", 5, 12)
Traceback (most recent call last):
  File "<pyshell#142>", line 1, in <module>
    x.index("Morning", 5, 12)
ValueError: substring not found

x.index("o")
1

x.index("o",2)
2

x.index("o",3)
5

x.index(:g")
        
SyntaxError: unterminated string literal (detected at line 1)
x.index("g")
        
10


x.index("n")
        
7
 x.index("n", 8)
        
SyntaxError: unexpected indent

x.index("n",8)
        
9

x.index("Mor")
        
4

x.index("Python")
        
Traceback (most recent call last):
  File "<pyshell#161>", line 1, in <module>
    x.index("Python")
ValueError: substring not found


y = "Welcome to all"
        
y.index(" ")
        
7

y.index(" ", 8)
        
10

y.index("l")
        
2

y.index("l",3)
        
12

y.index("come")
        
3


# rindex()
        
# syntax :---> var_name.rindex('substring',si,ei+!)
        
y
        
'Welcome to all'
y.rindex("l")
        
13

x
        
'GoodMorning'
x.rindex("o")
        
5

x.rindex("n", 0, 8)
        
7
x.rindex("o",0,2)
        
1


t = "First class first marks first day"
        
x.index("a")
        
Traceback (most recent call last):
  File "<pyshell#189>", line 1, in <module>
    x.index("a")
ValueError: substring not found
t.index("a")
        
8

t.rindex("a")
        
31

t.rindex("a",0,9)
        
8



# find()
        
# syntax:---> var_name.find('substring', si, ei+1)
        

x
        
'GoodMorning'

# find() method works same as the index() method
        
# In find() method if the specified character is not present it will show -1.
        



#rfind()
        
# syntax:---> var_name.rfind('substring', si, ei+1)
        
# rfind() works same as rindex() method
        



# strip()
        
# syntax:---> var_name.strip('character')
        
# By default it will remove the spaces
        
# it removes the beginning and ending spaces not the middle spaces - leading--> start  trailing-->end
        

s = "  hi   "
        
s.strip()
        
'hi'

s.strip(" ")
        
'hi'

s.strip("h")
...         
'  hi   '
>>> 
>>> k
...         
Traceback (most recent call last):
  File "<pyshell#227>", line 1, in <module>
    k
NameError: name 'k' is not defined
>>> 
>>> e = '@#Hello@#'
...         
>>> e.strip("@")
...         
'#Hello@#'
>>> 
>>> e = '@#Hello#@'
...         
>>> e.strip("@")
...         
'#Hello#'
>>> 
>>> # in strip if the specified character is not present it will show the output as it is
...         
>>> 
>>> e = "@#$Hi$#@"
...         
>>> e.strip("@#$")
...         
'Hi'
>>> 
>>> 
>>> 
>>> # lstrip() ---> var_name.rstrip('charater')
...         
>>> # rstrip() ---> var_name.rstrip('character')



        
