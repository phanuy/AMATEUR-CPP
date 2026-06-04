def gt(x,n):
    if n==0:
        return 0
    else:
        return x**n+gt(x,n-1)
x=int(input())
n=int(input())
print(gt(x,n))
