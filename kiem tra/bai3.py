n=int(input('nhap n:'))
a=list(map(int,input().split()))
phong=0
for i in a:
    if a[i]/4!=1:
        phong+=1
print(phong-1)
