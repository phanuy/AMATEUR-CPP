n=int(input('n='))
d=0
s=0
while n!=0:
    i=n%10
    n=n//10
    if i>s:
        s=i
print(s)
