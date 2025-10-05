# Problem 01

# n = int(input("Enter a number: "))
# if n%2 ==0:
#     print("It is even number")
# else:
#     print("It is odd number")

# Problem 02: Check if a number is positive, negative or zero

# n = int(input("Enter a number: "))
# if n>0:
#     print("It is positive number")
# elif n<0:
#     print("It is negative number")
# else:
#     print("It is zero number")

# Problem 03: Check divisibility of a number by 3 and 5

# n = int(input("Enter the number: "))
# if (n%3 == 0) and (n%5 == 0):
#     print("It can be divided by 3 and 5")
# else:
#     print("It can't")


# Problem 04: Find the largest among three numbers.

# n1 = int(input("Enter the first number: "))
# n2 = int(input("Enter the second number: "))
# n3 = int(input("Enter the third number: "))

# if n1>n2 and n1>n3:
#     print(f"{n1} is greatest")

# if n2>n3 and n2>n1:
#     print(f"{n2} is greatest")

# else:
#     print(f"{n3} is greatest")


# Problem 05: Check if a year is a leap year.
# n = int(input("Enter the year in eg... 2000: "))
# if (n%4 == 0 and n%100 != 0) or n%400 == 0:
#     print("It is leap year")
# else:
#     print("It is not")

# Problem 06: Assign a grade (A, B, C, D, F) based on a score.
# score = int(input("Enter your score of percentage value bt 1 to 100: "))
# if (score >= 90 and score <=100):
#     print("Grade is A")
# elif (score >= 80 and score <=90):
#     print("Grade is B")
# elif (score >= 70 and score <=80):
#     print("Grade is C")
# elif (score >= 50 and score <=70):
#     print("Grade is D")
# elif (score >=33 and score <=50):
#     print("Grade is E")
# elif (score < 33 and score >=0):
#     print("You are Fail...")
# else:
#     print("You entered wrong value")


# Problem 07: Check if a character is a vowel or consonant.
# char = input("Enter a character: ").lower()

# if (char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u'):
#     print("It is vowel")
# else:
#     print("It is consonent")


# Problem 08: Check if a password is strong (length ≥ 8, has digit and letter).
# password = input("Enter you password: ")
# if len(password) >= 8 and any(ch.isdigit() for ch in password) and any(ch.isalpha() for ch in password):
#     print("It is strong")
# else:
#     print("It is weak")


# Problem 09: Categorize temperature as freezing, cold, warm, or hot.
# temp = int(input("Enter temprature in celcuis: "))
# if (temp <=0):
#     print("It is Freezing")
# elif(temp > 0 and temp <= 15):
#     print("It is cold")
# elif(temp >= 16 and temp <= 30):
#     print("It is warm")
# else:
#     print("It is hot")


# Problem 10: Build a simple calculator (+ - * / %).
# oper = input("In which operator want to use (+ - * / %): ")


# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))

# if oper == '+':
#     print(f"{num1} + {num2} is : {num1+num2}")
# elif oper == '-':
#     print(f"{num1} - {num2} is : {num1-num2}")
# elif oper == '*':
#     print(f"{num1} * {num2} is : {num1*num2}")
# elif oper == '/':
#     print(f"{num1} / {num2} is : {num1/num2}")
# else:
#     print("You entered wrong things")


# Problem 11: Find which of two numbers is closer to 100.
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# # print(100-a)

# diff_a = (100 - a)
# diff_b = (100 - b)

# if diff_a < diff_b:
#     print("First")
# elif diff_b < diff_a:
#     print("Second")
# else:
#     print("Equal")


# Problem 12: Apply discount based on purchase amount.
# n = int(input("Enter the amount: "))
# if n >= 10000:
#     print("You got 20% discount")
#     print(f"Only you have to pay this {(n*80)/100}")
# elif n >= 5000 and n < 10000:
#     print("You got 10% discount")
#     print(f"Only you have to pay this {(n*80)/100}")
# elif n < 5000 and n >= 0:
#     print("You don't have any discount")
#     print(f"You have to pay full amount {n}")
# else:
#     print("You entered invalid amount")

# Problem 12: Decide pass/fail with reattempt bonus marks.
# score = int(input("Enter your score: "))
# reexam = input("Have you got re-exam chance (Y-N): ")

# if (score >= 40):
#     print("You just pass")

# if reexam == 'y':
#     if (score < 40):
#         final = score + 10
#         if (final >= 40):
#              print("Pass after reexam")
#         else:
#               print("You are still fail")
# else:
#     print("You entered wrong input")

