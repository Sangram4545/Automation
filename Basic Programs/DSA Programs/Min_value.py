my_array = [7, 12, 9, 4, 11]

min_val= my_array[0]

for i in my_array:
    if i < min_val:
        min_val = i

print('minimum value : ', min_val)

max_val = my_array[0]

for n in my_array:
    if n > max_val:
        max_val = n

print('maximum value : ', max_val)
