n=int(input('n= '))
d=0
for i in range(1,n+1):
    if n%i==0 and i%2==0:
        d=d+1
print(d)
