def dx(n):
    s=str(n)
    if s[::-1]==s:
        return True
    else:
        return False
a=list(map(str,input().split()))
b=[]
ma=0
for i in a:
    if dx(i):
        b.append(i)
        if len(i)>ma:
            ma=len(i)
print(ma-1)
for i in b:
    if len(i)==ma:
        print(i)

