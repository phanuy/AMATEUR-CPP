a=list(map(int,input().split()))
n=len(a)
for i in range(0,n):
    for j in range(i+1,n):
        if a[i]%2==0 and a[j]%2==0 and a[i]>a[j]:
            a[i],a[j]=a[j],a[i]
        elif a[i]%2!=0 and a[j]%2!=0 and a[i]>a[j]:
            a[i],a[j]=a[j],a[i]
        if a[i]<0 and a[j]<0:
            if a[i]%2==0 and a[j]%2==0 and a[i]>a[j]:
                a[i],a[j]=a[j],a[i]
            elif a[i]%2!=0 and a[j]%2!=0 and a[i]>a[j]:
                a[i],a[j]=a[j],a[i]
print(a)

