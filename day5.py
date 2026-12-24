# s = "PYTHON"
# for i in range(len(s)+1):
#     for j in range(i):
#         print(s[j], end = " ")
#     print()


                    ##############################################

# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))
# sum = 0
# primes = []

# for num in range(start, end + 1):
#     if num > 1:
#         prime = True

#         for i in range(2, num):
#             if num % i == 0:
#                 prime = False
#                 break

#         if prime:
#             sum += num
#             primes.append(num)

# index = 0

# for i in range(1, 6):
#     print(" " * (5-i) * 3, end="")

#     for j in range(i):
#         if index < len(primes):
#             print(" ",primes[index], end="  ")
#             index += 1

#     print()
# print("Sum: ",sum)
# if sum % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

                    ####################################
# start = int(input("Enter the starting number: "))
# end = int(input("Enter the ending number: "))
# sum = 0
# primes = []
# for num in range(start, end + 1):
#     count = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1
#     if count == 2:
#         primes.append(num)
#         sum += num
# index = 0
# for row in range(1, 6):
#     print(" " * (2 * (3 - row)), end=" ")
#     for col in range(2 * row - 1):
#         if index < len(primes):
#             print(primes[index], end=" ")
#             index += 1
#     print()
# print("Sum:", sum)
# if sum % 2 == 0:
#     print("Even")
# else:
#   print("Odd")

                    ########### TUPLE ##########

# stu = ("Sneha","Harshi","Jaya","Lilly")
# search = "Laila"
# print(search in stu)
# print(stu)
# roll_no = ("te15","te16","te80")
# print(roll_no)
# print(stu + roll_no)

# marks = (68,90,85,99)
# marks[0] = 80
# print(marks)

# a = (10,)
# b = (10)
# print(type(a))
# print(type(b))

# x = ("Sneha","Harshi")
# print(x * 3)

                        ###################### SET #####################
# a = {}
# b = set()
# print(type(a))
# print(type(b))
                        ############# UNION ############
# x = {10,20,30,40}
# y = {30,40,50,60}
# res = x.union(y)
# print(res)
# print(x | y)

                        ############ INTERSECTION ##############
# x = {10,20,30,40}
# y = {30,40,50,60}
# res = x.intersection(y)
# print(res)
# print(x & y)

                        ############ DIFFERENCE ################
# x = {10,20,30,40}
# y = {30,40,50,60}
# res = x.difference(y)
# print(res)
# print(x - y)
# print(y - x)


# stu = {
#     'name' : 'Rahul',
#     'age' : 22,
#     'course' : 'python',
#     'marks' : 90
# }
# print(stu)
# print(stu.get('name'))
# print(stu.keys())
# print(stu.values())
# print(stu.items())

                        ############### PRIME PATTERN ################## 
# start = int(input("Enter the starting number: "))
# end = int(input("Enter the ending number: "))
# sum = 0
# primes = []
# for num in range(start, end + 1):
#     count = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1
#     if count == 2:
#         primes.append(num)
#         sum += num
# print(primes)
# print("--------------------------------------")
# print("         ",primes[0])
# print("     ",primes[1:4])
# print("",primes[4:])
# print("Sum:",sum)
# if sum % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

                    ################### PRIME MATRIX ###################
# start = int(input("Enter the starting number: "))
# end = int(input("Enter the ending number: "))
# sum = 0
# primes = []
# for num in range(start, end + 1):
#     count = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1
#     if count == 2:
#         primes.append(num)
#         sum += num
# # print(primes)
# for i in range(9):
#     for j in range(9):
#         index = i * 9 + j
#         if index < len(primes):
#             print(primes[index], end="\t")
#         else:
#             print(0, end="\t")
#     print()


                        ################### DICTIONARY ####################
# stu = {
#     'name' : 'Rahul',
#     'age' : 22,
#     'marks' : 90
# }
# for key in stu.keys():
#     print(key)
# for value in stu.values():
#     print(value)
# for key,value in stu.items():
#     print(key,":",value)

# stu = {
#     'name': 'Rahul',
#     'age': 22,
#     'marks': 90
# }
# stu['course'] = 'Python'
# print(stu)
# stu.pop('age')
# del stu['age']
# print(stu)
# stu.clear()
# print(stu)

# num = [1,2,3,4,5]
# sqs = {}
# for n in num:
#     sqs[n] = n * n
# print(sqs)
# sqs = {n: n*n for n in num}
# print(sqs)

                    ############# NESTED DICTIONARY ##############
stu = {
        "stu1":{
            'name':'Sneha',
            'age':19,
            'marks':80
        },
        "stu2":{
                'name':'Aswini',
                'age':24,
                'marks':90
        },
        "stu3":{
                'name':'Sravani',
                'age':22,
                'marks':80
        },
        "stu4":{
                'name':'Punarvi',
                'age':18,
                'marks':110
        }
}
# print(stu["stu1"])
# print(stu["stu1"]["marks"])
stu['stu1']['marks'] = 70
print(stu["stu1"]["marks"])
stu['stu5'] = {
            'name':'Sneha',
            'age':19,
            'marks':80
            }
print(stu)