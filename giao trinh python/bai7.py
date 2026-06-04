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
a=[]
for i in range(1,n):
    if ktnt(i):
        a.append(i)
print(a)
for i in range(1,n):
    for j in a:
        if i%j==0 and i%(j**2)==0:
            print(i)
