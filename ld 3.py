n,q=map(int,input().split())
s=list(map(int,input().split()))
a=[]
for i in range(q):
    k=list(map(int,input().split()))
    if k[0]==1:
        d=k[1]-1
        d1=k[2]
        s1=k[3]
        c=[]
        l=[]
        c=s[d:d1]
        for i in c:
            l.append(i+s1)
        s[d:d1]=l
    elif k[0]==2:
        d=k[1]-1
        d1=k[2]
        k=0
        c=s[d:d1]
        for i in c:
            k+=i
        print(k)
