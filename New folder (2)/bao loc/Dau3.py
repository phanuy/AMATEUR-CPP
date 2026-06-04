n=int(input())
A=[]
B=[]
C=[]
D=[]
s='0123456789'
for i in range(n):
    a=str(input())
    for i in a:
        if i.isdigit():
            C.append(int(i)-1)
            A.append(a[int(i)-1])
for i in range(0,len(A)):
    D.insert(C[i],A[i])
for i in D:
    print(i,end='')
