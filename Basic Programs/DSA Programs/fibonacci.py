#this is using loop:
#
# prev1=0
# prev2=1
# print(prev1)
# print(prev2)
# for i in range(10):
#     newfib = prev1+prev2
#     print(newfib)
#     prev1=prev2
#     prev2=newfib



#now using recursion
# print(0)
# print(1)
# count=2
# def fibinnaci(prev1, prev2):
#     global count
#     if count <=10:
#         newfib = prev1 +prev2
#         print(newfib)
#         prev1 = prev2
#         prev2 =newfib
#         count +=1
#         fibinnaci(prev1,prev2)
#     else:
#         return
#
# fibinnaci(0,1)


# using formula
# f(n-1) + f(n-2)

def fib(n):
    if n <=1:
        return n
    else:
        return fib(n-1) + fib(n-2)

n = int(input("Enter the number : "))
print(fib(n))