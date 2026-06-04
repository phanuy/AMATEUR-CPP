n=int(input('n='))
a=list(map(float,input().split()))
for i in range(0,n-1):
    if abs(a[i])<abs(a[i+1]) and abs(a[i])>abs(a[i-1]):
        print(a[i])
