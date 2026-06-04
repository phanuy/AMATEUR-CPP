n=int(input('nhap n:'))
a=list(map(int,input().split()))
b=list(map(int,input().split()))
d=0
flag=True
for i in range(0,n):
    for j in range(0,n):    
        if a[i]==b[j] :
            flag=False
            break
    if flag==True:
        d+=1
flag=True
for i in range(0,n):
    for j in range(0,n):    
        if b[j]==a[i] :
            flag=False
            break
    if flag==True:
        d+=1
print(d)
