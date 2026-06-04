n=int(input('n='))
A=list(map(int,input().split()))
d=0
b=[]
for i in A:
    if i<0:
        d+=1
        b.append(i)
if d==0:
    print('0')
else:
    print(max(b))
