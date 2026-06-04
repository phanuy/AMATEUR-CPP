a=list(map(int,input().split()))
x=int(input())
vt=0
b=[]
if x in a:
    print(a.index(x)+1)
    for i in range(0,len(a)):
        if a[i]<=x:
            b.append(a[i])
    for i in b:
        print(i,end=' ')
            
else:
    print(x,'khong thuoc day')
