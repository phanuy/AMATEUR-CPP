fi=open('tongchan.inp')
fo=open('tongchan.out','w')
n=int(fi.readline())
s=0
for i in range(1,n+1):
    if i%2==0:
        s+=i
print(s,file=fo)
fi.close()
fo.close()
