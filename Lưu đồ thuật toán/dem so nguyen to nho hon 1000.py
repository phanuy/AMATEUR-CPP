d=0
for n in range(2,10000):
    i=2
    while n%i!=0:
        i+=1
    if i==n:
        d+=1
print(d)
