a=list(map(int,input().split()))
n=len(a)
temp=0
for i in range(0,n):
    if a[i]%2!=0:
        for j in range(i+1,n):
            if a[j]%2!=0 and a[i]>a[j]:
                a[i],a[j]=a[j],a[i]
                temp=a[i]
                a[i]=a[j]
                a[i]=temp
print(a)

