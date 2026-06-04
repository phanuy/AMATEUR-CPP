n=int(input())
if n<1000:
    for i in range(n):
        a=list(map(float,input().split()))
        print(round(sum(a),1))
