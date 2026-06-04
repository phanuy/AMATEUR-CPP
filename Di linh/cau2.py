n=int(input())
a=list(map(int,input().split()))
def kthh(a):
    sa=0
    for i in range(1,a):
        if a%i==0:
            sa+=i
    if sa==a:
        return True
    else:
        return False
s=0
for i in a:
    if kthh(i):
        s+=i
print(s)
