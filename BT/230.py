n=int(input('nhap n:'))
a=list(map(int,input().split()))
d=0
for i in range(0,n):
    for j in range(0,n):
        if a[i]==a[j]:
            if i<=j:
                d+=1
            else:
                break
    if d!=0:
        print(a[i],d)
