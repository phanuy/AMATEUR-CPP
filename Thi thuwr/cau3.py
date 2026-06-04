t=int(input())
c=[]
def vitri(a,b):
    i=a
    j=b
    while True:
        s=abs(i-j)
        if s==0:
            return (i)%3
        i=j
        j=s
for i in range(t):
    a,b=map(int,input().split())
    c.append((a,b))
for i in c:
    a,b=i
    print(vitri(a,b))
