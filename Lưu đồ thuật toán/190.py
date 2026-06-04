A=list(map(int,input().split()))
def kt(n):
    while n!=0:
        i=n%10
        if i%2==0:
            return 0
        n=n//10
    return 1
for i in A:
    if kt(i):
        print(i)
