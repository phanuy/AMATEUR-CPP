def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
n=int(input())
a=list(map(int,input().split()))
b=[]
for i in a:
    if ktnt(i):
        b.append(i)
if len(b)>0:
    for i in b:
        print(i,end=' ')
else:
    print('khong co')
