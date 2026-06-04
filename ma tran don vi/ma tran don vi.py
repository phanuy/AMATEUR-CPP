A=[]; d=0
n=int(input('Nhap pham vi ma tran:'))
for i in range(n):
    B=[]
    for j in range(n):
        x=int(input('A['+str(i+1)+','+str(j+1)+']='))
        B.append(x)
    A.append(B)
print('Ma tran da nhap la')
for i in range(n):
    for j in range(n):
        if i==j:
            if not A[i][j]==1:
                d+=1
        else:
            if not A[i][j]==0:
                d+=1
        print(A[i][j],end=' ')
    print()
if d==0:
    print('La ma tran don vi')
else:
    print('Khong la ma tran don vi')
