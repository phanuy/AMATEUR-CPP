fi=open('spec.inp')
n=int(fi.readline())
a=list(map(int,fi.readline().split()))
d=d1=0
b=[]
c=[]
for i in range(0,n):
    if a[i]>0:
        if a[i+1]>0:
            print(a[i])
