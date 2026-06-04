n=int(input('n='))
A=list(map(int,input().split()))
B=[]
s=0
for i in A:
    B.append(i)
B.sort()
if A==B:
    print('True')
else:
    print('False')
