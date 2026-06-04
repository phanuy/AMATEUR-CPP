def kthh(a):
    s=0
    for i in range(1,a):
        if a%i==0:
            s+=i
    if s==a:
        return True
    else:
        return False
for i in range(3):
    n=int(input())
    if kthh(n):
        print('Yes')
    else:
        print('No')
