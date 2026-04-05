# s = ('sangram')
# x = ''
#
# for i in s:
#     x = i + x
# print(x)


#check occurance

# s1 = 'qwertgfvmodsfmnefnsonscnjsfois'
# x = {}
# for char in s1:
#     if char in x:
#         x[char] += 1
#     else:
#         x[char] = 1
#
# print(x)


# def is_prime(n):
#     flag = False
#     if n > 1:
#         for i in range(2, n):
#             if n%i == 0:
#                 flag = True
#
#     if flag:
#         print('not prime')
#     else:
#         print('prime')
#
# is_prime(11)


# str1 = 'I LOVE INDIA'
# #INDIA LOVE I
#
# new_str = str1.split(' ')
# print(new_str)
# str = ''
# for char in new_str:
#     str = char + ' ' + str
#
# print(str)
# print(' ' .join(new_str[::-1]))
#
# n = [1,2,3,4,5]
# #reverse the list
# n2 = []
# for num in n:
#     print([num])
#     n2 = [num] + n2
#     print(n2)
#
# print(n2)


String1 = "I am an automation tester"
x = {}

for char in String1:
    if char.isspace():
        continue
    elif char in x:
        x[char] += 1
    else:
        x[char] = 1

print(x)

max_char = ''
max_count = 0
for char in x:
    if x[char] > max_count:
        max_char = char
        max_count = x[char]

print(max_char)
