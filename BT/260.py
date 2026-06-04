a=list(map(int,input().split()))
b=list(map(int,input().split()))
d=0
for i in a:
    if i not in b:
        d+=1
if d==0:
    print('True')
else:
    print('False')
