n=int(input('n='))
A=list(map(int,input().split()))
d=0
for i in A:
    if i>0:
        print(i)
        d+=1
        break
if d==0:
    print('-1')
