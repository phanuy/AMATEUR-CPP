def uoc(n):
    s=0
    for i in range(1,n):
        if n%i==0:
            s+=i
    if s>n:
        return True
    else:
        return False
l,r=map(int,input().split())
a=[]
for i in range(l,r+1):
    if uoc(i):
       a.append(i)
print(len(a))
