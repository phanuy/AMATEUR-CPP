fi=open('DEM.inp')
n=int(fi.readline())
D=list(map(int,fi.readline().split()))
fi.close()
A=[]
d=0
for i in D:
    n1=n
    n=i%10
    j=i//10
    A.append(n)
    A.append(j)
b=[]
n1=len(A)
ma=0
e=[]
for i in range(0,n1):
    b.append(A[i])
for i in range(0,n1):
    d=1
    if b[i]!=0:
        for j in range(i+1,n1):
            if A[j]==A[i]:
                d+=1
                b[j]=0
                ma=0
        if d>ma:
            ma=d
            ma1=0
            e.append(A[i])
fo=open('DEM.out','w')
print(max(e),file=fo)
fo.close()
