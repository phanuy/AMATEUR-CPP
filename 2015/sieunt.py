def ktnt(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
def snt(n):
    n1 = str(n)
    for i in range(len(n1)):
        c = int(n1[:i+1])
        if not ktnt(c):
            return False
    return True
n=int(input())
a=[]
d=10**(n-1)
c=10**n - 1
for i in range(d,c+1):
    if snt(i):
        a.append(i)
print(len(a))
for i in a:
    print(i)
