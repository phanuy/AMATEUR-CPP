m=int(input())
n=int(input())
matrix=[[0 for i in range(n)]for i in range(m)]
A=[]
s=0
for i in range(m):
    for j in range(n):
        matrix[i][j]=int(input())
value = 1
row_start = 0
row_end = n - 1
col_start = 0
col_end = n - 1

while value <= n * n:
    # Di chuyển từ trái qua phải
    for i in range(col_start, col_end + 1):
        matrix[row_start][i] = value
        value += 1
    row_start += 1

    # Di chuyển từ trên xuống dưới
    for i in range(row_start, row_end + 1):
        matrix[i][col_end] = value
        value += 1
    col_end -= 1

    # Di chuyển từ phải qua trái
    for i in range(col_end, col_start - 1, -1):
        matrix[row_end][i] = value
        value += 1
    row_end -= 1

    # Di chuyển từ dưới lên trên
    for i in range(row_end, row_start - 1, -1):
        matrix[i][col_start] = value
        value += 1
    col_start += 1

# Hiển thị ma trận xoắn ốc
for row in matrix:
    print(row)
