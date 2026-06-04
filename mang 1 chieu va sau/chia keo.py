n=int(input())
c=list(map(int,input().split()))
a,b=map(int,input().split())
l=c[a:b+1]
print(sum(l))
