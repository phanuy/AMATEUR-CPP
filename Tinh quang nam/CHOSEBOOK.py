fi=open('CHOSEBOOK.inp')
n,m=map(int,fi.readline().split())
a=list(map(int,fi.readline().split()))
fi.close()
arr=[1]*n
arr.append(-1)
a.append(0)
kq=[]
for i in range(n):
    if a[i+1]>a[i]:
        arr[i+1]=arr[i]+1
for i in range(len(arr)):
    if arr[i]==1:
        kq.append(a[i])
kq.sort()
kq.reverse()
kq1=[]
d=0
for i in kq:
    kq1.append(i)
    d+=1
    if d==m:
        break
fo=open('CHOSEBOOK.out','w')
print(max(kq1)-min(kq1),file=fo)
fo.close()
