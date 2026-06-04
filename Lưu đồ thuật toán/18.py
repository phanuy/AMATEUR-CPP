n=int(input('n='))
x=int(input('x='))
s=1
t=1
m=1
for i in range(1,n+1):
    t=x**(i*2)
    m=m*(2*i)
    s=s+t/m
print(s)
