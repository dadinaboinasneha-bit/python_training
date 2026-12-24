#                         IF statement
age = int(input())
if age >= 18:
    print("You are eligible to vote.")


climate = input()
if climate == "rainy":
    print("Bring an umbrella.")


marks = int(input())
if marks > 35:
   print("Pass")


#                         IF-ELSE Statements
# Vote eligibility

age = int(input())
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote!")

# #Checking climate

climate = input()
if climate == "rainy":
    print("Bring an umbrella.")
else:
    print("No need to bring an umbrella.")

# #Checking whether student is pass

marks = int(input())
if marks > 35:
   print("Pass")
else:
  print("Fail")

# Number is even or odd
num = int(input())
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

a = int(input())
b = int(input())
if a > b:
    print("a is greater.")
else:
    print("b is greater.")

pwd = input()
if len(pwd) > 8:
    print("Strong Password.")
else:
    print("Weak Password!")

#                         ELIF Statements
age = int(input())
if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
elif age < 40:
    print("Adult")
else:
    print("Senior")

marks = int(input("Enter marks obtained: "))
if marks < 100:
    if marks >= 90:
        print("A")
    elif marks >= 80:
        print("B")
    elif marks >= 70:
        print("C")
    elif marks >= 60:
        print("D")
    elif marks >= 50:
        print("E")
    else:
        print("F")
else:
    print("Invalid Marks!..")

a = int(input())
b = int(input())
operator = input()
if operator == '+':
    print("Addition:",a+b)
elif operator == '-':
    print("Subtraction:",a-b)
elif operator == '*':
    print("Multiplication:",a*b)
elif operator == '/':
    print("Division:",a/b)
elif operator == '%':
    print("Modular:",a%b)
else:
    print("Invalid Operation!..")


choice = int(input("Enter your choice: "))
match choice:
    case 1:
        print("Check balance")
    case 2:
        print("Withdraw money")
    case 3:
        print("Deposit")
    case 4:
        print("Exit")
    case _:
        print("Invalid Choice!..")


print("1.Gongura Chicken")
print("2.Shawarma")
print("3.Bilal Biryani")
print("4.Gulab Jamun")
print("-----------------------")
choice = int(input("Enter your choice: "))
match choice:
    case 1:
        print("You ordered Gongura Chicken..")
    case 2:
        print("You ordered Shawarma..")
    case 3:
        print("You ordered Bilal Biryani..")
    case 4:
        print("You ordered Gulab Jamun..")
    case _:
        print("Invalid Choice!..")


#                             Control Statements
for i in range(5):
    print("Good Afternoon!...")
for i in range(2,7):
    print(i)
num = int(input())
print("-------------------")
for i in range(1,11):
    print(num,"*",i,"=",num*i)
for i in range(1,6,):
    print("*" * i)
for i in range(5,0,-1):
    print("*" * i)

n = 5
for i in range(5, 0, -1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

name = "ARADHYA"
for i in range(len(name),0, -1):
    for j in range(i):
        print(name[j], end=" ")
    print()

for i in range(1,6):
    print(" " * (5-i) + "*" * i)

for i in range(1,5):
    if i == 1 or i == 4:
        print("1 2 3 4")
    else:
        print("1     4")

for i in range(1,5):
    if i == 1 or i == 4:
        print("* * * *")
    else:
        print("*     *")
                ### PYRAMID ####
n = 5
for i in range(n):
    for j in range(i,n):
            print(" ", end = " ")
    for j in range(i):
        print("*", end = " ")
    for j in range(i+1):
        print("*", end = " ")
    print()
                ## DIAMOND ###
n = 5
for i in range(n-1):
    for j in range(i,n):
            print(" ", end = " ")
    for j in range(i):
        print("*", end = " ")
    for j in range(i+1):
        print("*", end = " ")
    print()

for i in range(n):
    for j in range(i+1):
            print(" ", end = " ")
    for j in range(i,n-1):
            print("*", end = " ")
    for j in range(i,n):
        print("*", end = " ")
    
    print()

num = list(range(1,16))
print(" ", end = " ")
for i in range(1,6):
    print(i, end = " ")
print()
for i in range(15,10,-1):
    print(i, end = " ")
    print(" " * 10, end = " ")
    print(16-i)
print(" ", end = " ")
for i in range(11,16):
    print(i, end = " ")

n = 5
for i in range(1,n+1):
    print("  "*(n-i), end = " ")
    for j in range(1,i+1):
        print(j, end = " ")
    for j in range(i-1,0,-1):
        print(j, end = " ")
    print()