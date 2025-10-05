#Problem 01: Print numbers from 1 to N.
# n = int(input("Enter a number: "))

# for i in range(1,n+1):
#     print(i)
    
#Problem 02: Compute the sum of the first N natural numbers.
# n = int(input("Enter the number: "))
# sum = 0
# for i in range(1,n+1):
#     sum = sum + i
# print(sum)

#Problem 03: Calculate the factorial of N.
# n = int(input("Enter the number: "))

# for i in range(1, n+1):
#     fact = n%i == 0
#     if fact == True:
#         print(i)
        

#Problem 03: Print the multiplication table of a given number N (1 to 10).
# n = int(input("Enter the number: "))

# for i in range(n,(n*10)+1,n):
#     # print(i)
#     print(f"{n} * {i//n} = {i}")

#Problem 03: Count the digits of an integer using a for-loop over its string form.
# n = int(input("Enter the digit: "))

# Count = 0
# for ch in str(n):
#     Count += ch.isdigit()
# print(Count)



# Prime number or not
# n = int(input("Enter you number: "))
# count = 0

# for i in range(1,n+1):
#     if n%i == 0:
#         count += 1
# if count == 2:
#     print("It is a prime number")
# else:
#     print("It is not")



# str = "Danish"
# print(str[::-1])

# str = "DANISH"
# cpy = ""

# for i in range(len(str)-1,-1,-1):
#     cpy += str[i]
# print(cpy)


# str = "naman"
# cpy = ""

# for i in range(len(str)-1,-1,-1):
#     cpy += str[i]
# if cpy == str:
#     print("It is a palindrome number")
# else:
#     print("It is not")

# a = input("Enter a password: ")

# char = 0
# digit = 0
# spt = 0

# for i in a:
#     if i.isdigit():
#         digit += 1
#     elif i.isalpha():
#         char += 1
#     else:
#         spt += 1
# print(f"The digits are {digit}")
# print(f"The Characters are {char}")
# print(f"The Special are {spt}")

# print(dir(str))

# n = int(input("Enter the number: "))


