n=int(input('n='))
d=0
A=list(map(int,input().split()))
for i in A:
    if i%2==0:
        d+=1
        print(i)
        break
if d==0:
    print('-1')
