def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
a=list(map(int,input().split()))
n=len(a)
b=[]
for i in range(0,n):
    if ktnt(a[i])==1:
         for j in range(i+1,n):
            if ktnt(a[j]) and a[i]>a[j]:
                a[i],a[j]=a[j],a[i]
print(a)
