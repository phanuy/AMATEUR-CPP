n=int(input('nhap n:'))
a=list(map(int,input().split()))
d=0
for i in a:
    if i%2==0:
        d=i
print(d)
