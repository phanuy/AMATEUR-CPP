def c(m,n):
    for i in range(m+1):
        j=m-i
        if (2*i+4*j)==n:
            return i,j
    return None
m,n=map(int,input().split())
d=c(m,n)
if d is None:
    print('-1')
else:
    e,f=d
    print(e,f,end=' ')
