def dx(a):
    s=str(a)
    d=s[::-1]
    return d
n=9
def kt(m,n):
    a=[]
    for i in range(m,n+1):
        if i==int(dx(i)):
            a.append(i)
    for i in a:
        if i==1:
            a.remove(1)
    return a
m,n=map(int,input().split())
print(len(kt(m,n)))
