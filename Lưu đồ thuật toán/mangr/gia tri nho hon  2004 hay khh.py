n=int(input('nhap n:'))
a=list(map(int,input().split()))
for i in range(0,n):
    if a[i]%2==0:
        if a[i]<2004:
            print('true')
        else:
            print('false')
