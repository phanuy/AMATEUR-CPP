def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=i
    if d==1:
        return True
    else:
        return False
n=int(input())
s=0
while n!=0:
    i=n%10
    n=n//10
    s+=i**2
print(s)
if ktnt(s):
    print('YES')
else:
    print('NO')
