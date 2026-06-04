A=[];d=0
n=int(input('n='))
A=list(map(int,input().split()))
b=[]
for i in range(0,n):
    b.append(A[i])
for i in range(0,n):
    d=1
    if b[i]!=0:
        for j in range(i+1,n):
            if A[j]==A[i]:
                d+=1
                b[j]=0
        print(A[i],':',d)
