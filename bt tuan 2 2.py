n=int(input())
if n==1 or n==2:
    print('NO SOLUTION')
else:
    b=[]
    for i in range(2,n+1,2):
        b.append(i)
    for i in range(1,n+1,2):
        b.append(i)
    for i in b:
        print(i,end=' ')
