# s = input("Enter the string: ")

# for i in range(0, len(s), 2):
#     ch = s[i]
#     num = int(s[i + 1])

#     for j in range(num):
#         if j % 2 == 0:
#             print(ch, end="")
#         else:
#             print(ch.lower(), end="")


# s = input("Enter the string: ")

# i = 0

# while i < len(s):
#     ch = s[i]
#     i += 1

#     num = ""

#     while i < len(s) and s[i].isdigit():
#         num += s[i]
#         i += 1

#     num = int(num)

#     for j in range(num):
#         if j % 2 == 0:
#             print(ch, end="")
#         else:
#             print(ch.lower(), end="")

                                ################## TWO POINTERS ##################


                    # REVERSE A STRING
# s = input("Enter a string: ")

# s = list(s)

# left = 0
# right = len(s) - 1

# while left < right:
#     s[left], s[right] = s[right], s[left]

#     left += 1
#     right -= 1
# print("Reversed string:", "".join(s))


                    # PALINDROME
# s = input("Enter a string: ")

# left = 0
# right = len(s) - 1

# is_palindrome = True

# while left < right:
#     if s[left] != s[right]:
#         is_palindrome = False
#         break

#     left += 1
#     right -= 1

# if is_palindrome:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")

# s = input("Enter a string: ")
# words = s.split()
# for word in words:
#     print(word[::-1], end=" ")

# price = [7,1,5,3,6,4]
# max_profit = 0
# for i in range(len(price)):
#     for j in range(i + 1, len(price)):
#         profit = price[j] - price[i]
#         if profit > max_profit:
#             max_profit = profit
# print("Maximum Profit:", max_profit)

                    # SORTING
# num1 = [1,2,3,0,0,0]
# m = 3
# num2 = [4,5,6]
# n = 3
# num1 = num1[:m] + num2
# num1.sort()
# print(num1)

                    #  USING TWO POINTERS
# num1 


# i = 0

# for j in range(1, len(num1)):
#     if num1[i] != num1[j]:
#         i += 1
#         num1[i] = num1[j]

# num1 = num1[:i+1]

# print(num1)

# unique = set(num1)
# print(list(unique))

# num = [1, 1, 2, 2, 3, 4, 4]

# res = []

# for i in num:
#     if i not in res:
#         res.append(i)

# print(res)
nums = [1,1,2,2,3,4,4]
i = 0
for j in range(1, len(nums)):
    if nums[i] != nums[j]:
        i += 1
        nums[i] = nums[j]
k = i + 1
print("Unique Elements:", nums[:k])