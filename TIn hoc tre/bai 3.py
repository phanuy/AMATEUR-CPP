#def s(a,b):
    #shh=b-a+1
    #s=(a+b)*(shh/2)
    #return s
n=int(input('n='))
k=int(input('k='))
t1=0
t2=0
if n%2==0:
    for i in range(1,k+1):
        t1+=k
else:
    if n%2!=0:
        for i in range(1,k+1):
            t1+=k+1
for i in range(1,n+1):
    t2+=n-k+1
print(t1)

