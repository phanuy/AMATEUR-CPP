n=int(input('n='))
d=1
while n!=0:
    i=n%10
    n=n//10
    d*=i
print(d)
