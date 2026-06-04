m, n = map(int, input().split())
a = []
for i in range(m):
    k = list(map(int, input().split()))
    a.append(k)

max_col = [max(a[k][j] for k in range(m)) for j in range(n)]  # Tìm giá trị lớn nhất trên mỗi cột
min_row = [min(a[i]) for i in range(m)]  # Tìm giá trị nhỏ nhất trên mỗi hàng

saddle_points = []

for i in range(m):
    for j in range(n):
        if a[i][j] == min_row and a[i][j] == max_col:
            saddle_points.append(a[i][j])

if saddle_points:
    min_saddle = min(saddle_points)
    print("Phần tử yên ngựa nhỏ nhất trên hàng lớn nhất trên cột:", min_saddle)
else:
    print("Không tìm thấy phần tử yên ngựa.")
