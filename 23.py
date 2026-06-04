n,d=map(int,input().split())
s=1
for i in range(1,n+1):
    s=s*i
n=str(s)
n=n[::-1]
a=[]
for i in range(1,d):
    print(n[i])
a.reverse()
for i in a:
    print(i,end='')
