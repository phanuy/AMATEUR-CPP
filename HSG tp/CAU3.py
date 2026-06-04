def yeuemly(a):
    n=len(a)
    d=0
    for i in range(n):
        s=0
        for j in range(i,n):
            s+=a[j]
            if s%2==0:
                d+=1
    return d
b=[]
t=int(input())
for i in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    b.append(a)
for i in b:
    print(yeuemly(i))
