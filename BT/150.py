n=int(input('nhap n:'))
a=list(map(int,input().split()))
vt=0
d=0
for i in a:
    if i<0:
        d+=1
        print(max(a))
        break
if d==0: 
    print('-1')
