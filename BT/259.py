def kthh(a):
    sa=0
    for i in range(1,a):
        if a%i==0:
            sa+=i
    if sa==a:
        return True
    else:
        return False
a=list(map(int,input().split()))
n=len(a)
b=[]
for i in range(0,n):
    if kthh(a[i]):
         for j in range(i+1,n):
            if kthh(a[j]) and a[i]<a[j]:
                a[i],a[j]=a[j],a[i]
print(a)
