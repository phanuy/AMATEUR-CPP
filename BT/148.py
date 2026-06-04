def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
n=int(input('nhap n:'))
a=list(map(int,input().split()))
d=0
for i in range(n-1,-1,-1):
    if ktnt(a[i]):
        print(a[i])
        d+=1
        break
if d!=1:
    print('-1')
