n = int(input())
s = list(map(int, input().split()))
a=[1]*n
ma=0
vt=[0]
for i in range(1,n):
    for j in range(i):
        if s[i]<=s[j] and  a[j]+1>a[i]:
            a[i]=a[j]+1
            if ma<a[i]:
                ma=a[i]
                vt=[i]
            elif a[i]==ma:
                vt.append(i)
if ma<2:
    print('-1')
else:
    for i in vt:
        kq=i-ma+1
        for i in range(kq,i+1):
            print(s[i],end=' ')
        print()
