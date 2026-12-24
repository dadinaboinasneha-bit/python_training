
                # BUTTERFLY PATTERN
# n = 5
# for k in [1, 2, 3, 4, 5, 4, 3, 2, 1]:
#     for j in range(1, k+1):
#         print(f"{2*j:3}", end='')
#     for j in range(10 - 2*k):
#         print('   ', end='')
#     for j in range(k, 0, -1):
#         print(f"{2*j-1:3}", end='')
#     print()

                # STAR PATTERN
# for r in range(9):
#     line = ""
#     for c in range(13):
#         up = (r <= 6 and (c == 6-r or c == 6+r or r == 6))
#         down = (r >= 2 and (c == r-2 or c == 12-(r-2) or r == 2))
#         line += "* " if (up or down) else "  "
#     print(line)

                # SLIDING WINDOW
# arr = [2, 1, 5, 1, 3, 2]
# k = 3

# window_sum = sum(arr[:k])
# max_sum = window_sum

# for i in range(k, len(arr)):
#     window_sum = window_sum + arr[i] - arr[i-k]

#     max_sum = max(max_sum, window_sum)

# print(max_sum)


# class Hashmap:
#     def __init__(self):
#         self.size = 10
#         self.table = [[] for _ in range(self.size)]
#     def hash_function(self,key):
#         return hash(key) % self.size
#     # insert a key
#     def insert(self,key,value):
#         index = self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0] == key:
#                 pair[1] = value
#                 return
#         self.table[index].append([key, value])
#     # search a key
#     def search(self,key):
#         index = self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0] == key:
#                 return pair[1]
#             return "key is not found"
#     # delete a key
#     def delete(self,key):
#         index = self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0] == key:
#                 self.table[index].remove(pair)
#                 print("key deleted")
#                 return
#         print("key not found")
#     # display hash map
#     def display(self):
#         for bucket in self.table:
#             for pair in bucket:
#                 print(pair[0], ":", pair[1])

# h = Hashmap()
# # insert
# h.insert("name","rahul")
# h.insert("age",18)
# h.insert("city","banglore")
# #search
# print("Hash Map: ")
# h.display()
# print("search:", h.search("name"))
# #update
# h.insert("age",27)
# print("updated age:",h.search("age"))
# #delete
# h.delete("city")
# print("after deletion:")
# h.display()

            # SECOND LARGEST USING LAMDA
# nums = [10,20,30,50,20]
# sec_lar = lambda num :sorted(set(num))[-2]
# print(sec_lar(nums))


                # FIBONACCI SERIES
# n = int(input("Enter the number of terms: "))
# a = 0
# b = 1
# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b

# n = int(input("Enter the number of terms: "))
# a = 0
# b = 1
# i = 0
# while i < n:
#     print(a, end=" ")
#     a, b = b, a + b
#     i += 1


# arr = [0, 1, 0, 3, 12]

# j = 0

# for i in range(len(arr)):
#     if arr[i] != 0:
#         arr[j], arr[i] = arr[i], arr[j]
#         j += 1

# print(arr)

# number = [0,1,0,3,12]
# pos = 0
# for i in range(len(number)):
#     if number[i] != 0:
#         number[pos] = number[i]
#         pos += 1
# while pos < len(number):
#     number[pos] = 0
#     pos += 1
# print(number)


# lst = [2, 2, 1, 1, 1, 2, 2]
# freq = {}
# for i in lst:
#     if i in freq:
#         freq[i] += 1
#     else:
#         freq[i] = 1
# max_item = 0
# max_count = 0
# for i in freq:
#     if freq[i] > max_count:
#         max_count = freq[i]
#         max_item = i
# print("Most frequent item:", max_item)
# print("Count:", max_count)

# l1 = {1,2,2,1}
# l2 = {2,2}
# inter = l1.intersection(l2)
# print(l1 & l2)
# print(inter)

# l1 = [1,2,2,1]
# l2 = [2,2]
# com = []
# for i in l1:
#     if i in l2:
#         com.append(i)
# print(list(set(com)))


# s = "abcabcbcc"
# res = []
# for i in range(len(s) - 2):
#     sub = s[i:i+3]
#     if sub not in res:
#         res.append(sub)

# print(res)

s = input("Enter a string: ")

left = 0
max_len = 0
seen = {}

for right in range(len(s)):

    if s[right] in seen and seen[s[right]] >= left:
        left = seen[s[right]] + 1

    seen[s[right]] = right

    length = right - left + 1

    if length > max_len:
        max_len = length

print(max_len)