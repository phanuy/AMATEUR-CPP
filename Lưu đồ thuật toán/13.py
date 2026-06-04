nn=int(input('n='))
x=int(input('x='))
s=0
p=1
for i in range(1,n+1):
    s+=x**(2*i)
print(s)

