n=int(input('n='))
d=0
while n!=0:
    i=n%10
    n=n//10
    if i%2==0:
        d+=i
print(d)
