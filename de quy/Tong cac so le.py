def gt(n):
    if n==1: return 1
    if n%2==0:
        return gt(n-1)
    else:
        return n+gt(n-2)
n=int(input())
print(gt(n))
