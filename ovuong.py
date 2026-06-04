N = int(input("Nhập cấp của ma trận vuông: "))

# Nhập ma trận từ người dùng
matrix = []
for i in range(N):
    row = list(map(int, input(f"Nhập hàng {i+1} (gồm {N} số nguyên, cách nhau bởi dấu cách): ").split()))
    matrix.append(row)

# Tính tổng các phần tử của lưới ô vuông
grid_sum = sum(sum(row) for row in matrix)

# Tính tổng các phần tử của 2 đường chéo chính
diagonal1_sum = sum(matrix[i][i] for i in range(N))
diagonal2_sum = sum(matrix[i][N - i - 1] for i in range(N))

# Tính tổng các phần tử nằm phía trên đường chéo thứ hai
above_diagonal2_sum = sum(matrix[i][j] for i in range(N) for j in range(N) if i < N - j - 1)

# In kết quả
print("Tổng các phần tử của ma trận:", grid_sum)
print("Tổng các phần tử của 2 đường chéo chính:", diagonal1_sum + diagonal2_sum)
print("Tổng các phần tử nằm phía trên đường chéo thứ hai:", above_diagonal2_sum)
