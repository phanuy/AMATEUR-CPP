def ktngang(x, y):
    if y < 0 or y >= n:
        return 0
    if a[x][y] != 9:
        return 0
    c = 1
    a[x][y] = 0
    c += ktngang(x, y + 1)
    return c

def ktdoc(x, y, z):
    if x < 0 or x >= m:
        return 0
    if a[x][y] != 9:
        return 0
    d = 1
    if ktngang(x, y) == z:
        a[x][y]=0
        d += ktdoc(x + 1, y, z)
    return d

m, n = map(int, input().split())
a = []
b = []
cnt = 0

for i in range(m):
    k = list(map(int, input().split()))
    a.append(k)

for i in range(m):
    for j in range(n):
        if a[i][j] == 9:
            g = ktngang(i, j)
            h = ktdoc(i+1, j, g)
            print(h)
