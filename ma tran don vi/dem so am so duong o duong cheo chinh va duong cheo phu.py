m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
print(a)
s=0
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
d=0
d1=0
d2=0
d3=0
for i in range(n):
    for j in range(m):
        if i==j:
            if a[i][j]>0:
                d+=1
            if a[i][j]<0:
                d1+=1
for i in range(n):
    for j in range(m):
        if i+j==n-1:
            if a[i][j]>0:
                d2+=1
            if a[i][j]<0:
                d3+=1
print(d)
print(d1)
print(d2)
print(d3)
