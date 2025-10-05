# list = [-10,20,-30,40,-50,-60]

# for i in list:
#     if i > 0:
#         print(i)
# for i in list:
#     if i < 0:
#         print(i)


# list = [1,2,3,4,5]
# sum = 0

# for i in list:
#     sum += i
# print(sum//len(list))

# list = [10,12,3,54,45]

# largest = list[0]
# index = 0

# for i in range(len(list)):
#     if list[i] > largest:
#         largest = list[i]
#         index = i
# print(largest, index)



# list = [10,12,3,54,45]

# largest = list[0]
# sec = list[0]
# for i in list:
#     if i > largest:
#         sec = largest
#         largest = i
#     elif i > sec:
#         sec = i

# print(largest, sec)

# list = [10,12,5,45,6,4]
# list = [12,13,14,15,16]


# for i in range(len(list)-1):
#     if list[i] < list[i+1]:
#         continue
#     else:
#         print("YOur list is not sorted")
#         break
# else:
#     print("Your list is sorted")



# list = [10,12,5,45,6,4]
# list = [12,13,14,15,16]

# try:
#     for i in range(len(list)-1):
#         if list[i] < list[i+1]:
#             continue
#         else:
#             print("YOur list is not sorted")
#             break
#     else:
#         print("Your list is sorted")
# except Exception as err:
#     print(err)