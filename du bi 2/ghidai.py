n=int(input())
a=list(map(int,input().split()))
b=sorted(a)
s=0
d=0
s1=0
for i in b:
    s+=i
    if s<=n:
        d+=1
        s1=s
    else:
        break
print(d,s1)
