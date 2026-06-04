n=int(input('n='))
s=0
d=0
A=list(map(int,input().split()))
for i in range(1,n):
    if 3**i in A:
        s=3**i
        print(s)
        d+=1
if d==0:
    print('0')
