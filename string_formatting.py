Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a = "My name is %s"%("Ankita")
print(a)
My name is Ankita

a = "My name is %s and my CGPA is %d"%("Ankita", 7.6)
print(a)
My name is Ankita and my CGPA is 7
a = "My name is %s and my CGPA is %f"%("Ankita", 7.6)
print(a)
My name is Ankita and my CGPA is 7.600000
a = "My name is %s and my CGPA is %2f"%("Ankita", 7.6)
print(a)
My name is Ankita and my CGPA is 7.600000
a = "My name is %s and my CGPA is %1f"%("Ankita", 7.6)
print(a)
My name is Ankita and my CGPA is 7.600000


# .format method
a = "My name is {} and my age is {}".format("Ankita", 21)
print(a)
My name is Ankita and my age is 21
>>> a = "My name is {} and my age is {}".format(21, "Ankita")
>>> print(a)
My name is 21 and my age is Ankita
>>> a = "My name is {1} and my age is {0}".format("Ankita", 21)
>>> print(a)
My name is 21 and my age is Ankita
>>> 
>>> '''
... formatting with f-literals 
...      - In given statement we have to use curly ({}) braces and 
...      - inside the curly braces we have to pass the variable name and 
...      - before the quotes we have to mention either f/F
...     '''
'\nformatting with f-literals \n     - In given statement we have to use curly ({}) braces and \n     - inside the curly braces we have to pass the variable name and \n     - before the quotes we have to mention either f/F\n    '
>>> 
>>> name  = "Ankita"
>>> age = 21
>>> msg = f"My name is {name} and my age is {age}"
>>> print(msg)
My name is Ankita and my age is 21
>>> msg = F"My name is {name} and my age is {age}"
>>> print(msg)
My name is Ankita and my age is 21
>>> 
>>> 
>>> a= eval(input("Enter data"))
Enter dataxyz
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a= eval(input("Enter data"))
  File "<string>", line 1, in <module>
NameError: name 'xyz' is not defined
