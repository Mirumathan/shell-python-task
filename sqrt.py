def integer_sqrt(n):
    i = 0
    while i * i <= n:
        i += 1
    return i - 1

num = int(input("Enter number: "))
print("Integer square root:", integer_sqrt(num))
 
