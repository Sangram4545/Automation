my_array = [64, 34, 25, 5, 22, 11, 90, 12]

n = len(my_array)
for i in range(n-1):
    min_index = i
    for j in range(i+1, n):
        print(f'value of j : {my_array[j]},min index : {my_array[min_index]} ')
        if my_array[j] < my_array[min_index]:
            min_index = j
    min_value = my_array.pop(min_index)
    my_array.insert(i, min_value)

print("Sorted array:", my_array)





#
# l1 = [111, 2, 0, 17, 9999, 1]
# n = len(l1)
# for i in range(n-1):
#     min_index=i  #0 -> 111 #1
#     for j in range(i+1,n): #1 #2
#         print(f'min index value :{min_index} j of i value :{l1[j]}')
#         if l1[j] < l1[min_index]:  #2<111 #0<2
#             min_index = j      #1
#     min_value =l1.pop(min_index)
#     l1.insert(i,min_value)
#
# print('sorted list : ', l1)
