def cat(N,K):
    N_str=str(N)
    a=list(N_str)
    b=[]

    for i in a:
        while b and K>0 and int(i) b[-1]:
            b.pop()
            K-=1
        b.append(int(i))

    while K > 0:
        b.pop()
        K-=1
    kq= ''.join(map(str,b))
    return int(kq)
N = int(input("Nhập số N: "))
K = int(input("Nhập số K: "))
print(cat(N,K))
