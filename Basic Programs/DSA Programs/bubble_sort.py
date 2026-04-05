# #it sort from lower to higher values
#
# my_array = [7, 3, 9, 12, 11]
#
# n = len(my_array)
# print(n)
# for i in range(n-1):
#     swapped = False
#     print('i is :',i)
#     print(n-i-1)
#     for j in range(n-i-1):
#         print('j value',my_array[j])
#         print('j+1 value', my_array[j+1])
#         if my_array[j] > my_array[j+1]:
#             my_array[j],my_array[j+1] =my_array[j+1], my_array[j]
#             swapped = True
#         if not swapped:
#             break
#
# print('sorted array', my_array)

#swap the list of element with each other
l1 = [111, 2, 0, 17, 9999, 1]
n = len(l1)
for i in range(n):
    print(f"{l1[i]}")
    for j in range(0, n - i - 1):
        if l1[j] > l1[j + 1]:
            # Swap elements
            print(f"before {l1[j]}  and {l1[j+1]}")
            l1[j], l1[j + 1] = l1[j + 1], l1[j]
            print(f"After {l1[j]}  and {l1[j + 1]}")
    print(f"new l1 : {l1}")
print('new sorted list', l1)
