def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

n=int(input())
so_fibonacci = fibonacci(n)
print(so_fibonacci)
