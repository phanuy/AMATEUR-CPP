n=int(input('n= '))
s=0
for i in range(1,n+1):
    if n%i==0 and i<n:
        s+=i
print(s)
