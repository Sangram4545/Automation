print('Left Triangle Star Pattern')
for i in range(1,5):
    for j in range(0,i):
        print("*", end="")
    print()


print("square shape pattern")
# Create a list of rows
for i in range(1,5):
    # Create a list of columns
    for j in range(1,5):
        print("*", end="")
    print()

print("hollow sqaure pattern")
size =5
for i in range(size):
    for j in range(size):
        if i == 0 or i == size-1 or j == 0 or j == size-1:
            print("*",end="")
        else:
            print(" ", end="")
    print()

print("Left Downward Triangle Pattern")
# *****
# ****
# ***
# **
# *

for i in range(0,5):
    for j in range(5-i):
        print("*", end="")
    print()

print("Right Downward Triangle Pattern")
# *****
#  ****
#   ***
#    **
#     *
for i in range(0,5):
    for j in range(i):
        print(" ", end="")
    for k in range(5,i,-1):
        print("*", end="")
    print()

print('Pyramid Pattern in python')
size = 5
for i in range(1, size+1):
    for j in range(size-i):
        print(" ",end="")
    for k in range(2 * i - 1):
        print('*', end='')
    print()