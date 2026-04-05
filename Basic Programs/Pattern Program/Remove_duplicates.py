original_list = [1, 2, 2, 3, 4, 4, 5, 1]
# unique_list = []
#
# for item in original_list:
#     if item not in unique_list:
#         unique_list.append(item)
#
# print("List without duplicates:", unique_list)

# list_of_duplicates = []
# for i in range(0, len(original_list) + 1):
#     for j in range(0, len(original_list)):
#         if i in list_of_duplicates:
#             continue
#         elif i == j:
#             list_of_duplicates.append(i)
#         else:
#             continue
#
# print(list_of_duplicates)

list_of_duplicates=[]
for number in original_list:
    if number not in list_of_duplicates:
        list_of_duplicates.append(number)

print(list_of_duplicates)

