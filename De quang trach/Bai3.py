fi=open('TSGN.inp')
n=int(fi.readline())
A=list(map(int,fi.readline().split()))
fi.close()
s=0
ma=0
B=[]
print(A)
for i in A:
    s=i//10
    if s>ma:
        ma=s
for i in A:
    if i//10==s:
        B.append(i)
print(len(B))
