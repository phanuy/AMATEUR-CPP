n=int(input('n='))
d=1
ma=0
while n!=0:
    i=n%10
    n=n//10
    if i==ma:
        d+=1
    if i>ma:
        ma=i
print(d)
