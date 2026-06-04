n=int(input())
a=[[0 for i in range(n)]for i in range(n)]
print(a)
for i in range(n):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
d=0
for i in range(n):
    s=0
    s1=0
    s2=0
    s3=0
    for j in range(n):
        s+=a[i][j]
        s1+=a[j][i]
        s2+=a[i][i]
        if j+i==n-1:
            s3+=a[i][j]
    if s==s1==s2==s3:
        d=1
    else:
        d=0
if d==1:
    print('Ma tran ma phuong')
else:
    print('Khong phai ma tran ma phuong')
