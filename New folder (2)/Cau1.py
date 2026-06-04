n,k=map(int,input().split())
s=''
s+=str(n)
if 10000<n and k<10**30:
    if len(s)>k:
        print(s[k-1])
    elif len(s)<k:
        print('-1')
