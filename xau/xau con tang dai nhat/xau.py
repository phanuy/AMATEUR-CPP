def ktdx(m,n):
    for i in range(m,n):
        if s[i]<s[i+1]:
            return True
        else:
            return False
fi=open('xau.inp')
s=fi.readline()
fi.close()
ma=0
for i in range(len(s)):
    for j in range(len(s)-1,1,-1):
        if ktdx(i,j):
            if j-i+1>ma:
                ma=j-i+1
                d=i
                c=j
for k in range(d,c+1):
    print(s[k])
