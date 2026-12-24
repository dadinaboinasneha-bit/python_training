                #################### LISTS, OPERATIONS, AND METHODS ######################

# marks = [85, 92, 45, 76, 92, 34, 88, 67, 45]
# print(marks)
# marks.append(95)
# print(marks)
# marks.insert(2, 80)
# print(marks)
# marks.remove(45)
# print(marks)
# print(len(marks))
# print(max(marks))
# print(min(marks))
# marks.sort()
# print(marks)
# marks.sort(reverse=True)
# print(marks)
# print(marks.count(92))
# uni_marks = list(set(marks))
# print(uni_marks)
# c_marks = marks.copy()
# print(c_marks)
# print("Sum:",sum(marks))
# avg = sum(marks) / len(marks)
# print("Average:",avg)
# print( 100 in marks)
# for mark in marks:
#     print(mark)

                ############## LIST COMPREHENSION ##############
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(numbers.index(10))
# even_nums = [ n for n in numbers if n % 2 == 0]
# print(even_nums)
# sq_nums = [n**2 for n in numbers]
# print(sq_nums)
# num = [n for n in numbers if n > 5]
# print(num)
# odd_cubes = [n**3 for n in numbers if n % 2 != 0]
# print(odd_cubes) 

                    ################### TUPLES #####################
t = (10,20,30,40,20)
# a = (10,)
# b = (10)
# print(type(a))
# print(type(b))
# print(t[1:4])
# print(t.count(20))
# print(t.index(20))
                    #################### OPERATIONS #####################
# a = (1,2,3)
# b = (4,5)
# print( a + b)
# print(a * 3)
# print(1 in a)
# print(4 not in b)

                    ################### PACKING, UNPACKING ##########################
# student = ("Sneha", 20, "CSE")
# name, age, branch = student
# print(name, age, branch)
data = (10, 20, 30)
a, *b = data
print(a, b)
