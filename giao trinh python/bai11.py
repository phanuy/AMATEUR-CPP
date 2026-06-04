def kthh(a):
    s=0
    for i in range(1,a):
        if a%i==0:
            s+=i
    if s==a:
        return True
    else:
        return False
n=int(input())
for i in range(1,n+1):
    if kthh(i):
        print(i,end=' ')
