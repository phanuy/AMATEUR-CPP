m=int(input('m='))
n=int(input('n='))
s=0
d=0
if m<n<10**4:
    for i in range(m,n):
        if i%2!=0:
            s+=i
    print(s)
    import math
    s1=math.gcd(m,n)
    print(round(m/s1),'/',round(n/s1))
    for i in range(1,m+1):
        for j in range(i+1,m+1):
            if i+j==m and i*j==n:
                print(i,j)
            else:
                d=0
    if d==0:
        print('0')
                
