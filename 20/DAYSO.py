n=int(input())
a=list(map(int,input().split()))
b=dict.fromkeys(a)
c=list(b)
print(len(c))
for i in c:
    print(i,end=' ')
