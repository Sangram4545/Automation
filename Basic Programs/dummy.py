inputStr = 'qwertytrs13r24wrwq'
numbers = ''
alpha = ''
for num in inputStr:
    if num.isdigit():
        numbers = numbers + num
    else:
        alpha = alpha + num

print(numbers)
print(alpha)
#
str1 = 'hello world'
str2 = str1.replace('world', 'sangram')
print(str2)

reverse = ''
for char in str1:
    reverse = char + reverse

print(reverse)
#
#using len function:
for i in range(len(str1)-1, -1, -1):
    print(str1[i], end='')
#
# #check occurance of count
# dict = {}
# for char in str1:
#     if char in dict:
#         dict[char] += 1
#     else:
#         dict[char] = 1
#
# print(dict)
#
#check anagram of two string:
s1 = 'cabadsbca'
s2 = 'abc'
print(list(s2))
print(sorted(list(s2)))
#
# # def check_anagram(str1, str2):
# #     if sorted(list(str1))== sorted(list(str2)):
# #         print(f"{str2} is anagrams of {str2} .")
# #     else:
# #         print(f"{str1} is not anagrams of {str2} .")
# #
# # check_anagram(s1,s2)
#
# # substring1 = s1[0:3]
# # print(substring1)
# # substring2 = s1[6:]
# # print(substring2)
# #
# # anagram_list = []
# # anagram_list.append(substring1)
# # anagram_list.append(substring2)
# # print(anagram_list)
# #
# # print(sorted(s2))
# # for char in anagram_list:
# #     print(char)
# #     if sorted(char) == sorted(s2):
# #         print(f'{char} is anagram of {s2}')
# #     else:
# #         print(f'{char} is not anagram of {s2}')
#
# def two_sum(nums, target):
#     num_to_index = {}
#     for i, num in enumerate(nums):
#         t = target - num
#         if t in num_to_index:
#             return [num_to_index[t], i]
#         num_to_index[num] = i
#     raise ValueError("No solution found.")
#
# # Example usage:
# nums = [2, 7, 11, 15]
# target = 9
# result = two_sum(nums, target)
# print(result)  # Output: [0, 1]

s = 'abcdefgh'
s2 = ['b','d','f']

for char in s:
    for char2 in s2:
        if char2 == char:
            print(f'{char} is present in s')
        else:
            continue

# for i in range(4,-1,-1):
#     print(i)


s = 'I LOVE INDIA'
#INDIA LOVE I

# str1 = s.split(' ')
# str2 = ''
# for word in str1:
#     str2 = word + ' ' + str2
# print(str2)
#
# print(str1[::-1])

# def my_decorator(func):
#     def wrapper():
#         print("Something before the function runs.")
#         func()
#         print("Something after the function runs.")
#         func()
#
#     return wrapper
#
#
# @my_decorator
# def say_hello():
#     print("Hello!")
#
#
# say_hello()


str1 = "a2b3c4"
str2 = ""
for char in range(0, len(str1), 2):
    s = str1[char]
    num = int(str1[char + 1])
    str2 += s*num

print(str2)

seq = 'abc/defgh$ij'
# op= 'jih/gfedc$ba'

# sp_char = []
# rev_char = ""
# position = []

# for char in seq:
#     if char.isalpha():
#         rev_char=char+rev_char
#     else:
#         position.append(seq[char])
#         sp_char.append(char)


# print(position)
# print(sp_char)
# print(rev_char)

letters = [char for char in seq if char.isalpha()]
print(letters)
reversed_letters = letters[::-1]
print(reversed_letters)
result = ''
letter_index = 0

for char in seq:
    if char.isalpha():
        print('in if')
        result += reversed_letters[letter_index]
        print(result)
        letter_index += 1
        print(letter_index)
    else:
        print('in else')
        result += char
        print(result)

print(result)