#                                                             ###### FILE HANDLING ########
#                     CREATE AND WRITE
# file = open("stdent.txt", "w")
# file.write("Name: Sneha\n")
# file.write("Age: 20\n")
# file.write("Course: Python\n")
# file.close()
# print("Data Saved Successfully.")
                    
#                     READ
# file = open("stdent.txt", "r")
# data = file.read()
# print(data)
# file.close()

#                                 APPENDING
# file = open("stdent.txt", "a")
# file.write("I like python programming..")
# file.close()

# file = open("stdent.txt", "r")
# data = file.read()
# print(data)
# file.close()

#                                 CSV FILE 
# import csv
# student = [
#     ["Name", "Age", "Marks"],
#     ["Rahul", 27, 90],
#     ["Mohan G", 26, 80],
#     ["Shristi", 24, 89]
# ]
# with open("student.csv", "w", newline="") as file:
#     write = csv.writer(file)
#     write.writerows(student)
# print("CSV file created.")

# import csv
# with open("student.csv", "r") as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)


#                         EXCEPTION HANDLING
# a = 10
# b = 0

# print(a / b)

#                         TRY - EXCEPT
# try:
#     a = 10
#     b = 0
#     print(a / b)

# except:
#     print("Something went wrong")
                    
#                         FINALLY 

# try:
#     a = 10
#     b = 0
#     print(a / b)

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# finally:
#     print("Program completed")

#                     MULTIPLE EXCEPT BLOCKS
# try:
#     a = int(input("Enter a: "))
#     b = int(input("Enter b: "))

#     print(a / b)

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# except ValueError:
#     print("Please enter numbers only")
                    
#                     ELSE
# try:
#     a = 10
#     b = 2
#     print(a / b)

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# else:
#     print("Division successful")


#                 #USER-DEFINED EXCEPTION
# try:
#     age = int(input("Enter your age: "))
#     if age < 18:
#         raise ValueError("Age must be 18 or above")
#     print("Eligible")
# except ValueError as e:
#     print(e)


# import json
# data = {"name": "rahul", "age": 21, "course": "python"}
# student = json.dumps(data)
# print(student)

# import random
# num = random.randint(1, 100)
# print("random number:", num)

# import random

# for i in range(2):
#     print(random.randint(1, 100))


# import random

# names = ["Rahul", "Sneha", "Priya", "Arjun", "Kiran", "Ravi"]
# name1 = random.choice(names)
# name2 = random.choice(names)
# print("First name:", name1)
# print("Second name:", name2)

                    # GAME - 1
# import random
# a = int(input("Enter number: "))
# num = random.randint(1, 10)
# print("random number:", num)
# if num == a:
#     print("You won!..")
# else:
#     print("Good luck!.next time")

                    # GAME - 2
# import random
# options = ["rock", "paper", "scissor"]
# computer = random.choice(options)
# user = input("Choose rock, paper or scissor: ").lower()
# print("You chose:", user)
# print("Computer:", computer)
# if user not in options:
#     print("Invalid choice!")
# elif user == computer:
#     print("It's a tie!..")
# elif user == "rock" and computer == "scissor":
#     print("You Won!..")
# elif user == "paper" and computer == "rock":
#     print("You Won!..")
# elif user == "scissor" and computer == "paper":
#     print("You Won!..")
# else:
#     print("Computer Won!..")

# import datetime
# today = datetime.date.today()
# now = datetime.datetime.now()
# print(now)
# print(today)

# import datetime
# today = datetime.date.today()
# print(today.strftime("%d-%m-%Y"))