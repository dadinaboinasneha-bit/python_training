name = input("Enter your name: ")
age = int(input("Enter your age: "))
m1 = int(input("Enter marks for Sub1: "))
m2 = int(input("Enter marks for Sub2: "))
m3 = int(input("Enter marks for Sub3: "))
total = m1 + m2 + m3
avg = total / 3
print("-----------------------------------")
print("Student Name: ", name)
print("Age: ", age)
print("Total Marks: ", total)
print("Average: ", avg)
if avg >= 35:
     print("Result: Pass")
else:
     print("Result: Fail")

a,b = 5,10
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
