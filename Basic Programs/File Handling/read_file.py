# # Create and write to a file
with open("example.txt", "w") as file:
    file.write("Hello, this is a new file!\n")

# Read Content in File
# with open("example.txt", 'r') as file:
#     content = file.read()
# print(content)

with open('example.txt', 'a') as file:
    file.write('adding this line through code\n')
    file.write('this is my learning')

