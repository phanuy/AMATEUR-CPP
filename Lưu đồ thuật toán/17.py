n=int(input('n='))
x=int(input('x='))
s=0
t=0
m=1
for i in range(1,n+1):
    t=x**i
    m=m*i
    s=s+t/m
print(s)
