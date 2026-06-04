def ktnt(m):
    s=0
    for i in range(1,m):
        if m%i==0:
            s+=1
    if s==1:
        return 1
    else:
        return 0
n=int(input('n='))
d=0
if ktnt(n):
    print('true')
else:
    print('false')
for i in range(1,n+1):
    if ktnt(i):
        print(i, end=' ')
        d+=1
print()
print(d)
