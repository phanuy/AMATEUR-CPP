def ktdx(m,n):
    while s[m]==s[n] and m<n:
        m+=1
        n-=1
    if m>=n:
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
