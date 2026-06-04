n=int(input())
a=list(map(int,input().split()))
def cut(a):
    d=0
    for i in range(1,a//2+1):
        for j in range(1,a//2+1):
            s=(a-(i+j))
            if (i+j)>(a-(i+j)) and (i+j)+(a-(i+j))==a:
                if i<=s and j<=s and i<=j:
                    d+=1
    return d
rs=[]
for i in a:
    rs.append(cut(i))
print(max(rs))
