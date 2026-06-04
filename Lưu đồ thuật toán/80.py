a=[]
n=int(input('n='))
a=list(map(int,input().split()))
m=int(input('m='))
b=list(map(int,input().split()))
vt=0
d=0
for i in b:
    if i in a:
        vt=i+1
print('A[',vt*-1,']')
a.reverse()
for i in a:
    if i<0:
        print(i)
        break
