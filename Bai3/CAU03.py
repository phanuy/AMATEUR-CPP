fi=open('CAU03.inp')
fo=open('CAU03.out','w')
n,k=map(int,fi.readline().split())
A=list(map(int,fi.readline().split()))
for i in range(1,n+1):
    if A[i]<=A[i+1] and A[i]%k==0:
        print(A[i])
        fo.write(str(A[i])+' ')
fi.close()
fo.close()
