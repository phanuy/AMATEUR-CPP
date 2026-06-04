n=int(input())
s=1
d=1
k=2*n-2
for i in range(1,k+1):
    s=s*i
t=n-1
for i in range(1,t+1):
    d=d*i
f=d**2
print(s/f)
