# nested for loop

# for i in range(4):
#     print(i)
#     for j in range(4):
#         print(j)
# print("--------------------------------------")

# s = [[1,2,3], [4,5,6],[7,8,9]]
# for i in s:
#     for j in i:
#         if j%2 == 0:
#             print(j)
# print("--------------------------------------")

# e = [["good", "bad", "mad"], ["sql"], ["lovely", "done", "deal"]]
# for i in e:
#     for j in i:
#         if len(j) % 2 == 0:
#             print(j)


# s = [[1,2,3], [4,5,6],[7,8,9]]
# for i in s:
#     print(i)
#     for j in i:
#         if j%2 == 0:
#             print(j)





# e = [["good", "bad", "mad"], ["sql"], ["lovely", "done", "deal"]]
# for i in e:
#     print(i)
#     for j in i:
#         if len(j)%2==0:
#            print(j)


s = "good afternoon"
# for i in enumerate(s):
#     print(i)
for i in s:
    # print(enumerate(s))
    print(list(enumerate(s)))
    