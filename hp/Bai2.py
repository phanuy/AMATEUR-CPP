def ktnt(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def check(n1):
    if not ktnt(n1):
        return False
    s = str(n1)
    for i in range(10):
        if ktnt(int(s + str(i))):
            return True
    return False

n = int(input())
arr = list(map(int, input().split()))
t = int(input())
for _ in range(t):
    u, v = map(int, input().split())
    d = 0
    for j in arr[u - 1:v]:
        if check(j):
            d += 1
    print(d)
