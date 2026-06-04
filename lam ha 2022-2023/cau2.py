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
a=list(map(int,input().split()))
s=0
for i in a:
    if kthh(i):
        s+=i
print(s)
