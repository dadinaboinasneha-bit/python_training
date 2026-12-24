                             ######### Spiral Traversal #########

# start = int(input("Enter the starting number: "))
# end = int(input("Enter the ending number: "))

# primes = []

# for num in range(start, end + 1):
#     count = 0

#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1

#     if count == 2:
#         primes.append(num)

# # Create a 9 x 9 matrix
# matrix = [[0 for j in range(9)] for i in range(9)]

# top = 0
# bottom = 8
# left = 0
# right = 8

# index = 0

# while top <= bottom and left <= right:

    
#     for j in range(left, right + 1):
#         if index < len(primes):
#             matrix[top][j] = primes[index]
#             index += 1
#     top += 1

    
#     for i in range(top, bottom + 1):
#         if index < len(primes):
#             matrix[i][right] = primes[index]
#             index += 1
#     right -= 1

    
#     for j in range(right, left - 1, -1):
#         if index < len(primes):
#             matrix[bottom][j] = primes[index]
#             index += 1
#     bottom -= 1

    
#     for i in range(bottom, top - 1, -1):
#         if index < len(primes):
#             matrix[i][left] = primes[index]
#             index += 1
#     left += 1


# for row in matrix:
#     for value in row:
#         print(value, end="\t")
#     print()

# for i in range(5):
#     for j in range(i, 5):
#         print(" ", end = " ")
#     for j in range(i):
#         print("*", end = " ")
#     for j in range(i + 1):
#         print("*", end = " ")
#     print()
# for i in range(9,10):
#     for k in range(2,11):
#         print("","*", end = " ")

# n = 5
# for i in range(1, n + 1):
#     print("  " * (n - i), end="")
#     print("A " * (2 * i - 1))

# for i in range(3):
#     print("    A       A")

# print("  A " * 0 + "A " * 9)

                ################### FUNCTIONS ####################
# def welcome():
#     print("Welcome to Python class!..")
# welcome()
# welcome()

# def math():
#     a = int(input())
#     b = int(input())
#     add = a + b
#     sub = a - b
#     mul = a * b
#     div = a / b
#     mod = a % b
#     print("Addition:", add)
#     print("Subtraction:", sub)
#     print("Multiplication:", mul)
#     print("Division:", div)
#     print("Modular Division:", mod)
# math()

# def check_number():
#     num = int(input("Enter a number: "))
#     print("Even" if num % 2 == 0 else "Odd")

# check_number()

                ################# With Parameters ###################
# def greet(name):
#     print("Good Morning!!..", name) 
# greet("Rahul")
# greet("Upma")

# def math(a,b):
#     add = a + b
#     sub = a - b
#     mul = a * b
#     div = a / b
#     mod = a % b
#     print("Addition:", add)
#     print("Subtraction:", sub)
#     print("Multiplication:", mul)
#     print("Division:", div)
#     print("Modular Division:", mod)
# math(2,4)


# def student(name, marks):
#     print("Student Name:",name)
#     print("Marks:", marks)
# student("Sneha", 90)
# student("Harshi", 95)
                ################ RETURN TYPE ################
# def add(a,b):
#     return a + b
# res = add(10,20)
# print("Result:",res)
 
# def square(num):
#     return num * num
# res = square(5)
# print("Result:", res)
# print(res + 10)

                ########## DEFAULT ARGUMENT ###############
# def greet(name = "Student"):
#     print("Hello", name)
# greet()
# greet("Rahul")

# def hello(name = "Santa"):
#     print("Happy Christamas!..", name)
# hello()
# hello("Aradhya")

# def msg(message = "Hello"):
#     print(message,"how are you!")
# msg()
# msg("Hii")

                ############## KEYWORD ARGUMENT ################
# def student(name, age, marks):
#     print("Name:",name)
#     print("Age:",age)
#     print("Marks:",marks)
# student("Sneha", 20, 90)

# def add(*nums):
#     # print(nums)
#     print(nums[0])
#     print(nums[2])
# add(10,12,34)

# def average(*nums):
#     tot = 0
#     for n in nums:
#         tot += n
#     avg = tot / len(nums)
#     return avg
# res = average(10,30,70,80)
# print("Average: ", res)

                    ################ **kwargs ###############
# def student(**data):
#     for k, v in data.items():
#         print(k,":", v)

# student(
#     name="Sneha", 
#     age=20, 
#     branch="CSE"
# )

# n = 7

# for i in range(n):

#     # S
#     for j in range(n):
#         if i == 0 or i == 3 or i == 6 or (j == 0 and i < 3) or (j == 6 and i > 3):
#             print("s", end=" ")
#         else:
#             print(" ", end=" ")

#     print("  ", end=" ")

#     for j in range(n):
#         if j == 0 or j == n-1 or i == j:
#             print("s", end=" ")
#         else:
#             print(" ", end=" ")

#     print("  ", end=" ")

#     for j in range(n):
#         if j == 0 or i == 0 or i == 3 or i == 6:
#             print("s", end=" ")
#         else:
#             print(" ", end=" ")

#     print("  ", end=" ")

#     for j in range(n):
#         if j == 0 or j == n-1 or i == 3:
#             print("s", end=" ")
#         else:
#             print(" ", end=" ")

#     print("  ", end=" ")


#     for j in range(n):
#         if (i == 0 and 1 <= j <= 5) or j == 0 or j == n-1 or i == 3:
#             print("s", end=" ")
#         else:
#             print(" ", end=" ")

#     print()

# square = lambda num: num * num
# print(square(10))

# largest = lambda a, b: a if a > b else b
# print(largest(10, 25))

# add = lambda a, b: a + b
# print(add(10,20))


# num = [10,20,30,40,50]
# res = list(map(lambda x: x + 5, num))
# print(res)

# name =["SNEHA", "LILLY", "JAYA"]
# def uppercase(name):
#     return name.lower()
# res = map(uppercase, name)
# print(list(res))

# num = [10,20,30,40,50]
# res = []
# for n in num:
#     if n > 25:
#         res.append(n)
# print(res)

                    ############### FILTER #############
# num = [10,23,20,30,40,27,50,56]
# def even(n):
#     return n % 2 == 0
# res = filter(even,num)
# print(list(res))

# num = [10,23,20,30,40,27,50,56]
# def odd(n):
#     return n % 2 != 0
# res = filter(odd,num)
# print(list(res))

                    ############## ZIP ############
names = ["rahul","arun","priya"]
marks = [70,90,80]
ages = [20,21,23]
for name, age, mark in zip(names, ages, marks):
    print(name, age, mark)