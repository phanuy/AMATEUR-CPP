n=int(input())
a=[[0 for i in range(n)]for i in range(n)]
print(a)
s=0
for i in range(n):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
d=0
for i in range(n):
    if a[i][j]==a[j][i]:
        print('ma tran dx')
        break
    else:
        print('Ma tran k dx')
        break
