n=int(input('n='))
A=list(map(int,input().split()))
B=[]
d=0
for i in A:
    if i%2==0:
        d+=1
        B.append(i)
if d==0:
    print('-1')
else:
    print(min(B))
