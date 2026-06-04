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
b=[]
for i in range(1,n):
    if ktnt(i):
        b.append(i)
print(len(b))
for i in b:
    print(i,end=' ')
