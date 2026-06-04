fi=open('xau.inp')
fo=open('xau.out','w')
s=input()
a=[1]*len(s)
for i in range(1,len(s)):
    if s[i]>s[i-1]:
        a[i]=a[i-1]+1
ma=0
vt=0
for i in range(1,len(a)):
    if a[i]>ma:
        ma=a[i]
        vt=i
for k in range(vt-ma+1,vt+1):
    print(s[k])
