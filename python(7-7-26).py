Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> # Boolean methods list
>>>  # 1. .isalpha() ---> var_name.isalpha()
...  
>>> # 2. isalnum() ---> var_name.isalnum()
>>> # 3. isdigit() ---> var_name.isdigit()
>>> # 4. isspace() ---> var_name.isdigit()
>>> # 5. istitle()
>>> # 6. isupper()
>>> # 7. islower()
>>> # 8. .startswith
>>> # 9. .endswith()
>>> # 10. .isidentifier() ---> "identifier_part".isidentifier()
>>> # 11. .iskeyword() ---> keyword.iskeyword("keyword")
>>> 
>>> # .startswith() ---> var_name.startswith("substring",si)
>>> # .endswith() ---> var_name.endswith("substring", si, ei+1)
>>> 
>>> # 1. count() ---> var_name.count("substring",si, ei+1)
>>> 
>>> # 2. replace() ----> var_name.replace("old_char", "new_char", count)
>>> z = "hello"
>>> z.replace("h", "y")
'yello'
>>> z
'hello'
>>> 
>>> z.replace("l","*")
'he**o'
>>> 
>>> z.replace("l", "*", 2)
'he**o'
>>> 
>>> z.replace("l" , "*", 1)
'he*lo'
>>> 
