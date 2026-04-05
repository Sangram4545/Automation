#find the number is prime or not

# num = int(input("Enter the number: ")) #5
#
def is_prime(n):
    flag = False
    if n > 0:
        if n > 2:
            for i in range(2, n):
                if n%i == 0:
                    flag = True

            if flag:
                print('number is not prime')
            else:
                print('number is prime')

# is_prime(num)


print('1 to 100 prime number')
prime_list = []
for i in range(2, 101):
    for j in range(2, 101):
        if i%j==0:
            break
    if i == j:
        prime_list.append(i)
        # print(i, end=',')

print(f"Prime List : {prime_list}")
num = 0
for number in prime_list:
    num = num + number

print(num )
# def check_prime_or_not(n):
#     flag = False
#     if n > 0:
#         if n > 2:
#             for i in range(2, n):
#                 if n%i == 0:
#                     flag = True
#
#             if flag:
#                 print('number is not prime')
#             else:
#                 print('number is prime')
#
# check_prime_or_not(5)
# is_prime(5)
#

# l1 = [1,2,3,5,7,8,9,11,12,13]
#
# for i in l1:
#     print(l1[i])
#     print(is_prime(i))