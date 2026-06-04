n=int(input('nhap n:'))
a=list(map(int,input().split()))
d=0
for i in range(0,n):
    if a[i]%2==0:
        d+=1

print(d)
        
