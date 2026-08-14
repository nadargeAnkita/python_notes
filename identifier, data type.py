Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# Rule 3
# In identifier part we can not use special characters except underscore

a b = 8
SyntaxError: invalid syntax

ca$h = 500
SyntaxError: invalid syntax

-123 = 1234
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?

_=500
_
500

_123=1234
_123
1234

123=12
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?

# Rule 4
# In identifier part we can not use keywords

in = 34
SyntaxError: invalid syntax

In = 34
In
34

False = True
SyntaxError: cannot assign to False

# Rule 5
# In identifier part we can pass unlimited characters but according to the PEP8 Rule we can pass 79 characters


# How to check whether the given identifier name is valid or not

# ans--> we have to follow the following syntax
# "identifier_part".isidentifier()


# If the rule is valid output is True otherwise False
# Example
ca$sh = 100
SyntaxError: invalid syntax

"ca$h".isidentifier()
False

_=100
_
100

"_".isidentifier()
True

123qbc=100
SyntaxError: invalid decimal literal

"123abc".isidentifier()
False



# Data Type is type data that is stored in the variable or memory location
# There are two types of Data Type: 1. Single-value data type 2. Multi-value data type
# Single-value data type : Here we can store one-one values and we can use comma
# Single-value data type has two types: 1. Numeric data type 2. Boolean data type
# In numeric there are three types: 1. int 2. float 3. complex
# In boolean there are two types: 1. True 2. False


# we check type of data as follow:
a = 10
a
10
type(a)
<class 'int'>

>>> 
>>> b = "Hello"
>>> b
'Hello'
>>> type(b)
<class 'str'>
>>> 
>>> # String data type:
>>> # String is the sequence of characters (numeric\special characters\boolean) enclosed with quotes:
>>> # single quotes: ' ' - used to show normal lines
>>> # Double qoutes: " " - when in sentence we are using apostrophe, to avoid the syntax error it is used
>>> # Single triple quotes: ''' ''' - used when we have to show the paragraph in multiple line and also to comment the multiple lines of code
>>> # Double triple quotes: "" "" - used when we have to show multiple line and also for comment
>>> 
>>> 
>>> a = 'hi
SyntaxError: unterminated string literal (detected at line 1)
>>> 
>>> a = '''hi
... i am
... Ankita'''
>>> a
'hi\ni am\nAnkita'
>>> 
>>> a = "Hello"
>>> a
'Hello'
>>> 
>>> f = ""I am from
SyntaxError: invalid syntax
>>> 
...  
>>> s = """"""
>>> s
''
>>> 
