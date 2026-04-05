s = 'RANVEER'
dict = {}

for char in s:
    print(char)
    if char in dict:
        dict[char] += 1
    else:
        dict[char] = 1

print(dict)

