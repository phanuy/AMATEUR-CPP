n=input()
s=len(n)
b=[]
a=[]
l=0
for i in range(s):
    a.append(i)
a.reverse()
for i in n:
    b.append(int(i))
for i in range(s):
    l+=b[i]*(2**a[i])
print(l)
