n=int(input('n= '))
ma=0
for i in range(1,n+1):
    if n%i==0 and i%2!=0:
        if i>ma:
            ma=i
print(ma)
