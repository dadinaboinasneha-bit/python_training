                    #### WHILE LOOP ####
# num = int(input())
# cnt = 0
# i = 2
# while i < (num):
#     if num % i == 0:
#         cnt += 1
#     else:
#         print(i)
#     i += 1
# if cnt == 0:
#     print("Prime")
# else:
#     print("Not a Prime")


# i = 2
# while i <= 10:
#     print(i)
#     i += 2;
# num = int(input())
# cnt = 0
# for i in range(2, num):
#     is_prime =  True
#     k = 2
#     while k < i:
#         if i % k == 0:
#             is_prime = False
#             break
#         k += 1
#     if is_prime:
#         cnt += 1
# return cnt

                    ##### BREAK STATEMENT #####
# av = 5
# x = int(input("How many candy you want: "))
# i = 1
# while i <= x:
#     if i > av:
#         break
#     print("Candy!..")
#     i += 1
# print("Bye")

                    ##### CONTINUE STATEMENT #####
# for i in range(1,100):
#     if i % 3 == 0 or i % 5 == 0:
#         continue
#     print(i)

                    ##### PASS STATEMENT ####
# for i in range(1,6):
#     if i == 3:
#         pass
#     print(i)

                    ##### STRING #####
# name = 'Rahul'
# college = "TEC college"
# city = """Narasaraopet"""
# print(name)
# print(college)
# print(city)
#                     #### INDEXING ####
# print(name[0])
# print(name[1])
# print(name[2])
# print(name[3])
# print(name[4])
# print(name[-1])
# print(name[-2])
# print(name[-3])
# print(name[-4])
# print(name[-5])
# print(college[-8])
                    #### SLICING ####
# print(college[0:3])
# print(college[0:])
# print(college[-9:])
# print(name[-4:])
# name[0] = 'S'
# print(name)
# new_name = "S" + name[1:]
# print(new_name)

                                #### STRING METHODS ####

                # lower()
# name = "SNEHA"
# print(name.lower())

                # upper()
# name = "rahul"
# print(name.upper())

                # strip()
# str = "    Python is e asy   !!..     "
# print(str.strip())
# print(str.lstrip())
# print(str.rstrip())

                # replace()
# msg = "I love Python"
# new_msg = msg.replace("Python","Java")
# print(new_msg)

                # split()
# msg = "I love Python"
# result = msg.split()
# print(result)

                #join()
# words = ['I', 'love', 'python']
# result = " ".join(words)
# print(result)

                #character traversing
# world = "Sneha"
# for i in range(len(world)):
#     print(i,world[i])

                #vowel count
# world = "education"
# cnt = 0
# for ch in world:
#     if ch in "aeiou":
#         cnt += 1
# print("Vowel Count:", cnt)

                #consonent count
# world = "education"
# cnt = 0
# for ch in world:
#     if ch not in "aeiou":
#         cnt += 1
# print("Consonent Count:", cnt)

                # reverse a string
# world = "sheru bhai"
# rev = ""
# for ch in world:
#     rev = ch + rev
# print(rev)
    
                # palindrome number
# world = input()
# rev = ""
# for ch in world:
#     rev = ch + rev
# if rev == world:
#     print("Palindrome.")
# else:
#     print("Not a palindrome.")

# world = input()
# rev = world[::-1]
# if rev == world:
#     print("Palindrome.")
# else:
#     print("Not a palindrome.")

# s = input("Enter a string: ")

# for ch in s:
#     if s.count(ch) == 1:
#         print("First non repeating char:",ch)
#         break

# s = input("Enter a string: ")

# for ch in s:
#     # print(ch,":",s.count(ch))
#     if s.count(ch) == 1:
#         print(ch)

    


# s = "Sneha"
# for i in range(len(s),0,-1):
#     print(s[:i])

# for i in range(5):
#     for j in range(4):
#         if i == 0 or i == 4:
#             print("*", end = " ")
#     print()

s1 = "Snehaa"
s2 = "Harshi"
i = 0
while (len(s1) != "" and len(s2) != "" and i < len(s1)):
    print(s1[i], s2[i])
    i += 1

