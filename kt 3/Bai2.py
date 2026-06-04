n=int(input('n='))
a=list(map(int,input().split()))
s=0
for i in a:
    s+=i
print(s)
a.sort()
print(a)
ma=0
for i in a:
    if abs(i)>ma:
        ma=abs(i)
print(ma-ma*2)
