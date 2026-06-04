n=int(input('nhap n:'))
a=list(map(int,input().split()))
mi=n%10
d=0
for i in a:
    if i>0:
        if i<mi:
            mi=i
            d+=1
            print(mi)
            break
if d==0:
    print('-1') 
