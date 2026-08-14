Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# intersection() ----> syntax: --> var_name1.intersection(var_name2)

# intersection_update() -----> var_name1.intersection_update(var_name2)
'''
In intersection_update when we call the set1 it returns the blank but the set1 is updated with the common elements from the both the sets.
'''
'\nIn intersection_update when we call the set1 it returns the blank but the set1 is updated with the common elements from the both the sets.\n'

x = {100, 55, 66, 10, "a", "b"}
y = {66, 99, 100, "b", "a"}

x.intersection_update(y)
x
{66, 'a', 100, 'b'}
y
{66, 99, 'a', 100, 'b'}

y.intersection_update(x)
x
{66, 'a', 100, 'b'}
y
{66, 'a', 100, 'b'}

a = {100, 200, 300, 400, 500}
b = {500, 700, 800, 900, 300}

a.intersection_update(b)
a
{500, 300}
b
{800, 700, 900, 500, 300}
'''
- Here the original set1 is updated with common elements.'''
'\n- Here the original set1 is updated with common elements.'
b.intersection_update(a)
b
{500, 300}
a
{500, 300}

# symmetric_difference_update() ----> set1.symmetric_difference_update(set2)
'''
- In symmetric_difference_update when we call the set1 it returns the blank but the set1 is updated with the uncommon elements from the both the sets.
- Here the original set1 is updated with uncommon elements.
'''
'\n- In symmetric_difference_update when we call the set1 it returns the blank but the set1 is updated with the uncommon elements from the both the sets.\n- Here the original set1 is updated with uncommon elements.\n'

e = {1, 2, "python", "java", "sql"}
r = {"python", 11, 12, 900, "sql", 111}

e.symmetric_difference(r)
{1, 2, 900, 11, 12, 111, 'java'}

e
{1, 2, 'sql', 'python', 'java'}
r
{'sql', 'python', 900, 11, 12, 111}

r.symmetric_difference(e)
{1, 2, 900, 11, 'java', 12, 111}


e.symmetric_difference_update(r)
e
{1, 2, 900, 11, 'java', 12, 111}

e
{1, 2, 900, 11, 'java', 12, 111}
r
{'sql', 'python', 900, 11, 12, 111}
r.symmetric_difference_update(e)
r
{1, 2, 'sql', 'python', 'java'}

r
{1, 2, 'sql', 'python', 'java'}
e
{1, 2, 900, 11, 'java', 12, 111}


d = {"morning", "eve", "hii", "bye", "hello", "snap"}
e = {"insta", "walmart", "good", "bad", "hello", "snap", "hii"}

d.intersection(e)
{'hii', 'hello', 'snap'}
e.intersection(d)
{'hii', 'hello', 'snap'}

d.intersection_update(e)
d
{'hii', 'hello', 'snap'}
d
{'hii', 'hello', 'snap'}
e
{'bad', 'insta', 'good', 'walmart', 'hii', 'hello', 'snap'}

e.intersection_update(d)
e
{'hii', 'hello', 'snap'}
e
{'hii', 'hello', 'snap'}
d
{'hii', 'hello', 'snap'}

d = {"morning", "eve", "hii", "bye", "hello", "snap"}
e = {"insta", "walmart", "good", "bad", "hello", "snap", "hii"}

d.symmetric_difference(e)
{'bye', 'eve', 'walmart', 'insta', 'bad', 'good', 'morning'}
e.symmetric_difference(d)
{'bye', 'eve', 'walmart', 'insta', 'bad', 'morning', 'good'}

d.symmetric_difference_update(e)
d
{'bye', 'eve', 'walmart', 'insta', 'bad', 'morning', 'good'}
d
{'bye', 'eve', 'walmart', 'insta', 'bad', 'morning', 'good'}
e
{'bad', 'insta', 'good', 'walmart', 'hii', 'hello', 'snap'}

e.symmetric_difference_update(d)
e
{'bye', 'hello', 'snap', 'eve', 'hii', 'morning'}
e
{'bye', 'hello', 'snap', 'eve', 'hii', 'morning'}
d
{'bye', 'eve', 'walmart', 'insta', 'bad', 'morning', 'good'}


# difference_update() ----> set1.difference(set2)
'''
- In difference_update set1 is updated with the uncommon elements from the set1.'''
'\n- In difference_update set1 is updated with the uncommon elements from the set1.'

a = {1000, 2000, 3000, 4000}
b = {5000, 4000, 3000, 2000}

a.difference(b)
{1000}
a
{4000, 1000, 3000, 2000}
b
{5000, 3000, 4000, 2000}
a.difference(b)
{1000}

b.difference(a)
{5000}


a.difference_update(b)
a
{1000}
a
{1000}
b
{5000, 3000, 4000, 2000}

b.difference_update(a)
b
{5000, 3000, 4000, 2000}
a
{1000}
b
{5000, 3000, 4000, 2000}


\

# inbuilt functions
'''
1. type() ---> type(var_name)

2. id() ----> id(var_name)

3. ord('char') ---> ord("char_name") --- > gives ASCII value for that char

4. chr(number) ---> gives the char for that ASCII number

5. abs() ----> convert negative number to positive

   x = -1234
   abs(x) ==> 1234
   abs(-1234) ==> 1234

   -abs() ---> convert positive to negative
   t = 1234
   -abs(t) ==> -1234
   -abs(1234) ===> -1234
   
6. round() ----> it round off's the given float numbers into int.
   if the number before '.' is odd number and after the '.' is there 5 it converts to next number.
   if the number before '.' is even number and after the '.' is there 5 it does not converts to next number it returns
   the same number.
   
   a = 13.5
   round(a) ===> 14

   a = 12.6
   round(a) ===> 13

   a = 22.5
   round(a) ===> 22
   
7. isinstance() ---> isinstance(value, data_type) for single value data type
                     isinstance(value, (data_type1, data_type2, ...))
   it checks that passed value has the correct passed type or not if yes return True otherwise False.
   it accepts only two parameters otherwise it shows TypeError.
   
   a = 900
   isinstance(900, int) ---->o/p: True
   isinstance(900, float) ---> o/p: False

   we can pass var_name or the value

   isinstance(45.78, (int, float, complex, bool, string))--> o/p: True
   isinstance(45.78, (int, complex, bool, string))--> o/p: False

8. len() ---> len(vr_name)

9. max() ---> max(var_name) --> returns the maximum number

10. min() ---> min(var_name) ---> returns the minimum nuber

11. sum() ---> sum(var_name) ---> gives the sum of all the numbers from the list.
'''
'\n1. type() ---> type(var_name)\n\n2. id() ----> id(var_name)\n\n3. ord(\'char\') ---> ord("char_name") --- > gives ASCII value for that char\n\n4. chr(number) ---> gives the char for that ASCII number\n\n5. abs() ----> convert negative number to positive\n\n   x = -1234\n   abs(x) ==> 1234\n   abs(-1234) ==> 1234\n\n   -abs() ---> convert positive to negative\n   t = 1234\n   -abs(t) ==> -1234\n   -abs(1234) ===> -1234\n   \n6. round() ----> it round off\'s the given float numbers into int.\n   if the number before \'.\' is odd number and after the \'.\' is there 5 it converts to next number.\n   if the number before \'.\' is even number and after the \'.\' is there 5 it does not converts to next number it returns\n   the same number.\n   \n   a = 13.5\n   round(a) ===> 14\n\n   a = 12.6\n   round(a) ===> 13\n\n   a = 22.5\n   round(a) ===> 22\n   \n7. isinstance() ---> isinstance(value, data_type) for single value data type\n                     isinstance(value, (data_type1, data_type2, ...))\n   it checks that passed value has the correct passed type or not if yes return True otherwise False.\n   it accepts only two parameters otherwise it shows TypeError.\n   \n   a = 900\n   isinstance(900, int) ---->o/p: True\n   isinstance(900, float) ---> o/p: False\n\n   we can pass var_name or the value\n\n   isinstance(45.78, (int, float, complex, bool, string))--> o/p: True\n   isinstance(45.78, (int, complex, bool, string))--> o/p: False\n\n8. len() ---> len(vr_name)\n\n9. max() ---> max(var_name) --> returns the maximum number\n\n10. min() ---> min(var_name) ---> returns the minimum nuber\n\n11. sum() ---> sum(var_name) ---> gives the sum of all the numbers from the list.\n'

'''
single value data type       object       default value
  int                         int()         0
  float                       float()       0.0
  complex                     complex()     0j
  boolean                     bool()        False

... Multi value data type        object       default value
...   string                      str()         ' '
...   list                        list()        [ ]
...   tuple                       tuple()       ( )
...   set                         set()         set()
...   dict                        dict()        { }
... 
... 
... - complex ----> combination of real part + imaginary part
...                 j ---> under root -1
...                 can not use other char insted of j
... 
...                 x = 1+2j
...                 x
...                 (1+2j)
...                 type(x) <class 'complex'>
... 
...                 d = complex(10,20)
...                 d
...                 (10+20j)
... 
...                 d.real ---> 10.0
...                 d.imag ---> 20.0
...                 '''
"\nsingle value data type       object       default value\n  int                         int()         0\n  float                       float()       0.0\n  complex                     complex()     0j\n  boolean                     bool()        False\n\nMulti value data type        object       default value\n  string                      str()         ' '\n  list                        list()        [ ]\n  tuple                       tuple()       ( )\n  set                         set()         set()\n  dict                        dict()        { }\n\n\n- complex ----> combination of real part + imaginary part\n                j ---> under root -1\n                can not use other char insted of j\n\n                x = 1+2j\n                x\n                (1+2j)\n                type(x) <class 'complex'>\n\n                d = complex(10,20)\n                d\n                (10+20j)\n\n                d.real ---> 10.0\n                d.imag ---> 20.0\n                "
>>> 
>>> 
