n=int(input())
def nt(n):
    f=[True]*(n+1)
    f[0]=False
    f[1]=False
    p=2
    while p*p<=n:
            for i in range(p*p,n+1,p):
                f[i]=False
            p+=1
    a=[]
    for i in range(2,n+1):
        if f[i]==True:
            a.append(i)
    return a
s=str(n)
s1=0
n1=100
for i in s:
    s1+=int(i)
if n in nt(n1) and s1 in nt(n1):
    print('1')
else:
    print('0')
