n=int(input('n='))
a=list(map(int,input().split()))
for i in range(0,n):
    khoangcachgannhat=abs(a[0]-a[1])
    for j in range(i,n):
        if abs(a[i]-a[j])==khoangcachgannhat:
            print(a[i])
