# for i in range(1,5):
#     for j in range(1,5):
#         print("PYTHON",end = " ")
#     print()
# print("---------------------------")
# for i in range(6,0,-1):
#     for j in range(65,65 + i):
#         print(chr(j), end = " ")
#     print()

#                 #### LIST #####
# list = ['Sneha','Harshi','Sneha', 23 , "True"]
# list[0] = 'Rahul'
# print(list)
# print(list[-4])
# list = [10,20,30,40,50,60,70]
# print(list[0:])
# print(list[:2])
# print(list[::-1])
# print(list[::-3])
# print(list[:-1])
# print(list[-1:])
# print(list[-1:0])

# list[0:3] = [11,22,33]
# print(list)
# nums = [10, 20, 30, 40, 50]

# new_values = [11, 22, 33]

# for i in range(3):
#     nums[i] = new_values[i]

# print(nums)

# fruits = ['Apple','Banana','Orange']
# for i in range(len(fruits)):
#     fruits[i] = input("Enter a new fruit:")
# print(fruits)
# fruits.remove('apple')
# print(fruits)
# del fruits[0]
# print(fruits)
# fruits.append('Kiwi')
# print(fruits)

# name = ['S','N','E','H','A']
# name.sort(reverse=True)
# print(name)
# name.sort()
# print(name)

#                 ### TRAVERSING ####
# stu = ['Rahul','Sneha','Kamakshi']
# for name in stu:
#     print(name)
# i = 0
# while i < len(stu):
#     print(stu[i])
#     i += 1

# num = [1,2,3,4,5]
# for i in range(len(num)):
#     print(num[i])
# i = 0
# while i < len(num):
#     print(num[i])
#     i += 1

#                         ### SUM ####
# num = [1,2,3,4,5]
# i = 0
# sum = 0
# while i < len(num):
#     sum += num[i]
#     i += 1
# print(sum)

# num = [10,20,30,40,50]
# sum = 0
# for value in num:
#     sum += value
#     print(sum)
# print("----------------")
# print("Total Sum:",sum)

# list = [12,5,20,2]
# max = list[0]
# smax = list[0]
# for i in range(len(list)):
#     if list[i] > max:
#         smax = max
#         max = list[i]
#     elif list[i] > smax and list[i] != max:
#         smax = max
# avg = (max + smax)/2
# print("Max:",max,"SMAX:",smax)
# print("Avg:",avg)
# ##############################
# student = [
#     ["rahul",85,90],
#     ["Arun",75,80],
#     ["priya",95,92]
# ] 
# print(student[2])
# print(student[2][0])
# print(student[2][1])
# print(student[2][2])
####################################################

# s = "i like python"
# print(s.title())

s = input("Enter characters: ")
for ch in s:
    if ch.isalpha():
        if ch == 'z':
            print('a', end = " ")
        elif ch == 'Z':
            print('A', end = " ")
        else:
            print(chr(ord(ch) + 1), end = " ")