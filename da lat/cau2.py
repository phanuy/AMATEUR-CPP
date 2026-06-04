n=int(input())
a=list(map(int,input().split()))
b=[]
k=int(input())
for i in range(1,n+1):
    if i not in a:
        b.append(i)
for i in b:
    print(b[k-1])
    break
