n=int(input('n='))
d=0
mi=n%10
while n!=0:
    i=n%10
    n=n//10
    if i<mi:
        mi=i
print(mi)
