# # Nested if
# '''
# A if statement inside another if statement is known as nested if statement

# syntax :

# if condition1:
#     if condition2:
#         if condition3:
#          .
#          .
#         else:
#             false statement block 3
#     else:
#          F.S.B 2
# else:
#      F.S.B 1
# '''
# # wap to check whether the middle value in a list is str or not
# '''
# ls = eval(input("Enter the list: "))
# if len(ls) % 2 == 1:
#     if type(ls[len(ls)//2]) == str:
#         print("The middle element is string.")
#     else:
#         print("The middle element is not string.")
# else:
#     print("The length is even, no middle element")
# '''
# # wap to check whether the character is vowel or not
# '''
# a = input("Enter the character: ")
# if a.isalpha:
#     if a in 'aeiouAEIOU':
#         print("Character is vowel")
#     else:
#         print("Not vowel")
# else:
#     print("Not character")
# '''
# # wap to check whether the last value in a list is palindrome or not and start with vowel or not
# '''
# ls = eval(input("Enter the list: "))
# if ls[-1] == ls[-1][::-1]:
#     if ls[-1][0] in ('aeiouAEIOU'):
#         print("is palindrome and startswith vowel")
#     else:
#         print("is palindrome and not startswith vowel")
# else:
#     print("Not a palindrome")
# '''
# #wap to check whether the string is palindrome and starts with vowel if not palindrome check whether the string ends with consonant
# '''
# a = input("Enter the string")
# if a == a[::-1]:
#     if a[0] in ('aeiouAEIOU'):
#         print("Palindrome, vowel")
#     else:
#         print("Palindrome, not vowel")
# else:
#     if a[-1] not in ('aeiouAEIOU'):
#         print("Not palindrome, consonant")
#     else:
#         print("Not palindrome, not consonant")
# '''
# #wap to login into instagram account
# '''
# u_n = 'ankita'
# ps_wd = 'ankita@123'
# user_name = input("Enter the username: ")
# password = input("Enter the password: ")
# if user_name == u_n:
#     if password  == ps_wd:
#         print("Login successful")
#     else:
#         print("Wrong password")
# else:
#     print("User not found")
# '''
# #wap to check the greatest number of four
# '''
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# num3 = int(input("Enter third number: "))
# num4 = int(input("Enter fourth number: "))
# if num1 > num2:
#     if num1 > num3:
#         if num1 > num4:
#             print(f"{num1}")
#         else:
#             print(f"{num4}")
#     else:
#         if num3 > num4:
#             print(f"{num3}")
#         else:
#             print(f"{num4}")
# else:
#     if num2 > num3:
#         if num2 > num4:
#             print(f"{num2}")
#         else:
#             print(f"{num4}")
#     else:
#         if num3 > num4:
#             print(f"{num3}")
#         else:
#             print(f"{num4}")
# '''
# # list
# # 1 -> pop()
# # 2 -> append()
# # 3 -> clear()
# '''
# ls = eval(input("Enter data: "))
# if type(ls) == list:
#     print("1--> pop()")
#     print("2--> append()")
#     print("3--> clear()")

#     choice = int(input("Enter the choice between 1-3: "))
#     if choice == 1:
#         ls.pop()
#         print(ls)
#     elif choice == 2:
#         data = eval(input("Enter the data: "))
#         ls.append(data)
#         print(ls)
#     elif choice == 3:
#         ls.clear()
#         print(ls)
#     else:
#         print("Invalid choice")
# else:
#     print("Entered data is not list")
# '''

# #1.wap to check whether the given number is even and greater than 5
# # num = int(input("Enter the number: "))
# # if num % 2 == 0:
# #     if num > 5:
# #         print(f"Number {num} is even and greater than 5")
# #     else:
# #         print(f"Number {num} is even but not greater than 5")
# # else:
# #     print(f"Number {num} is not even")

# # 2.wap to check the number is odd and check if the number is divisible by 7
# # num = int(input("Enter the number: "))
# # if num % 2 == 1:
# #     if num % 7 == 0:
# #         print(f"Number {num} is odd and divisible by 7")
# #     else:
# #         print(f"Number {num} is odd but not divisible by 7")
# # else:
# #     print(f"Number {num} is not odd number")


# #3 wap to validate facebook username and password
# #condition is:---> username-->"python"  and password="python masters"
# # user_name = input("Enter the username: ")
# # password = input("Enter the password: ")
# # if user_name == "python":
# #     if password == "python masters":
# #         print("Login successful")
# #     else:
# #         print("Wrong password")
# # else:   
# #     print("User not found")


# #4 wap to Book ticket in Book my show
# #condition:---> first it should ask theaters name then it should display the movie available #
# # then it has to display ticket price and in the end ticket should be booked
# # Theater = ["PVR", "INOX", "Cinepolis"]
# # T_name = input("Enter the theater name: ")
# # if T_name in Theater:
# #     print(f"Welcome to {T_name} theater")
# #     print("Available movies: 1. Avatar 2. Luci 3. Interstellar")
# #     movie = input("Enter the movie name: ")
# #     if movie in ["Avatar", "Luci", "Interstellar"]:
# #         print(f"Ticket price for {movie} is $10")
# #         book = input("Do you want to book the ticket? (yes/no): ")
# #         if book.lower() == "yes":
# #             print(f"Ticket for {movie} booked successfully!")
# #         else:
# #             print("Booking cancelled.")
# #     else:
# #         print("Movie not available.")
# # else:
# #     print("Theater not found.")

# #5 wap to perform list operations user should enter only list data type,
# # if options 1 pop().options 2 sort() options 3 clear() invalid options,invalid data type
# # ls = eval(input("Enter data: "))
# # if type(ls) == list:
# #     print("1--> pop()")
# #     print("2--> sort()")
# #     print("3--> clear()")

# #     choice = int(input("Enter the choice between 1-3: "))
# #     if choice == 1:
# #         ls.pop()
# #         print(ls)
# #     elif choice == 2:
# #         ls.sort()
# #         print(ls)
# #     elif choice == 3:
# #         ls.clear()
# #         print(ls)
# #     else:
# #         print("Invalid choice")
# # else:
# #     print("Entered data is not list")

# #6 check the given data is string or not if string then perform the following operations
# # 1.upper() 2.lower() 3.swapcase() 4.capitalize() invalid
# # a = input("Enter the string: ")
# # if isinstance(a, str):
# #     print("The input is a string.")

# #     choice = int(input("Enter the choice between 1-4: "))
# #     if choice == 1:
# #         print(a.upper())
# #     elif choice == 2:
# #         print(a.lower())
# #     elif choice == 3:
# #         print(a.swapcase())
# #     elif choice == 4:
# #         print(a.capitalize())
# #     else:
# #         print("Invalid choice")
# # else:
# #     print("The input is not a string.")


# #wap to give 10% off only who is purchasing in credit card and min 3 product 
# # should purchase and each product price should be more than 500
# amount = eval(input("Enter the total amount: "))
# payment_method = input("Enter the payment method (credit card/cash): ")
# if payment_method == "credit card":
#     num_products = int(input("Enter the number of products purchased: "))
#     if num_products >= 3:
#         if amount > 500:
#             discount = (amount * 10) / 100
#             final_amount = amount - discount
#             print(f"Final amount: {final_amount}")
#         else:
#             print("Each product price should be more than 500.")
#     else:
#         print("You need to purchase at least 3 products to get a discount.")
# else:
#     print("Discount is only available for credit card payments.")


# #wap to purchase a phone from the shopping app
# #apps=[“flipkart”,”amazon”]
# #categories=[“electronics”,”mobile”,”fashion”,”furnitures”]
# apps = ["flipkart", "amazon"]
# app_name = input("Enter the app name")
# if app_name in apps:
#     print(f"Welcome to {app_name} app")
#     categories = ["electronics", "mobile", "fashion", "furnitures"]
