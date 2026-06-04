n=int(input('n='))
s=0
p=0
for i in range(1,n+1):
    s+=i
    p=p+1/s
print(p)
