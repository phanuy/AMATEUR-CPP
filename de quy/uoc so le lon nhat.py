def gt(n):
    if n==1:
        return 1
    elif n%2==0:
        return gt(n//2)
    else:
        return n
n=int(input())
print(gt(n))
