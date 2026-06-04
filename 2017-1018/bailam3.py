n=int(input())
T=list(map(int,input().split()))
C=list(map(int,input().split()))
mi=T[0]
mi1=C[0]
vt=0
s=0
for i in range(0,n):
    if T[i]<mi:
        mi=T[i]
        vt=i
for i in range(0,n):
    if C[i]<mi1:
        mi1=C[i]
if C[vt]==mi1:
    print(vt+1)
elif C[vt]<=mi1+(mi1*0.1):
    print(vt+1)
elif C[vt]>mi+(mi*0.1):
    print(0)
