n,k=map(int,input().split())
s=[]
for i in range(n):
    d=list(map(int,input().split()))
    for i in d:
        s.append(i)
a=[1]*len(s)
vt=0
ma=0
for i in range(1,len(s)):
    if s[i]>s[i-1]:
        a[i]=a[i-1]+1
for i in range(1,len(a)):
    if a[i]>ma:
        ma=a[i]
        vt=i
for i in range(vt-ma+1,vt+1):
    if s[i]%k==0:
        print(s[i],end=' ')
