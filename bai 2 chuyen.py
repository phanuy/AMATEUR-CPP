n=int(input('n='))
giatri=n*(n+1)*(n+2)//6
s=0
s2=0
for i in range(1,n+1):
    s+=i*i
print(s,giatri)
