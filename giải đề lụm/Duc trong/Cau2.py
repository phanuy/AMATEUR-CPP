def bacthang(n):
    m=str(n)
    for i in range(1,len(m)):
        if int(m[i])<int(m[i-1]):
            return False
    return True
n=int(input())
A=list(map(int,input().split()))
b=[]
for i in A:
    if bacthang(i):
        print(i,end=' ')
        b.append(i)
if len(b)==0:
    print('ko')
        
